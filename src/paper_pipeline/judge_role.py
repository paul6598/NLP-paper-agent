"""Blind, evidence-based grading of a paper output's experiment-to-claim links."""

import argparse
import base64
import json
import os
import re
from pathlib import Path

import requests

from .agent import PROMPTS, schema_check
from .pipeline import API, dump, key_from_file, post_completion, sha
from .score_inventory import file_hash, score_files


VERSION = 'role-judge-v1'
AXES = ('target', 'link', 'evidence', 'scope')
USABLE = {'finished', 'recheck_budget_exhausted', 'invalid_tool_request'}
REF_ID = re.compile(r'^(?:p\d{3,}_b\d{3,}|image:[A-Za-z0-9_-]+)$')


def object_schema(properties):
    return {'type': 'object', 'properties': properties, 'required': list(properties), 'additionalProperties': False}


AXIS_SCHEMA = object_schema({'pass': {'type': 'integer', 'enum': [0, 1]},
                             'reason': {'type': 'string'},
                             'source_ids': {'type': 'array', 'items': {'type': 'string'}}})
JUDGE_SCHEMA = object_schema({'checks': object_schema({axis: AXIS_SCHEMA for axis in AXES}),
                              'needs_review': {'type': 'boolean'}, 'review_reason': {'type': 'string'}})


def read_json(path):
    return json.loads(Path(path).read_text())


def citations(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key == 'evidence_ids':
                yield from (item for item in child if REF_ID.fullmatch(item))
            else:
                yield from citations(child)
    elif isinstance(value, list):
        for child in value:
            yield from citations(child)


def rubric_score(verdict, source_ids, cited_ids):
    schema_check(verdict, JUDGE_SCHEMA)
    if not isinstance(verdict['needs_review'], bool):
        raise ValueError('needs_review must be a boolean')
    if verdict['needs_review'] and not verdict['review_reason'].strip():
        raise ValueError('Human review requires a reason')
    checks = verdict['checks']
    for axis, check in checks.items():
        ids = set(check['source_ids'])
        if not check['reason'].strip() or not ids <= source_ids:
            raise ValueError(f'{axis}: missing reason or invalid source IDs')
        if axis == 'evidence' and check['pass'] and (not ids or not ids <= cited_ids):
            raise ValueError('Evidence credit requires actual candidate citations')
    if verdict['needs_review']:
        return None
    if not checks['target']['pass'] or not checks['link']['pass']:
        return 0
    return 2 if checks['evidence']['pass'] and checks['scope']['pass'] else 1


def candidate_content(analysis):
    fields = ('summary', 'conditions', 'key_results', 'metric_results', 'findings', 'evidence_ids')
    return {name: analysis[name] for name in fields if name in analysis}


def case_inputs(experiment, checks, item, manifest, run, supports_image):
    candidate = candidate_content(item['analysis'])
    cited = set(citations(candidate))
    gold_evidence = [*experiment['evidence'], *(e for row in checks for e in row['evidence'])]
    pages = {e['pdf_page'] for e in gold_evidence}
    source = {b['source_id']: b['text'] for p in manifest['pages'] for b in p['blocks']
              if p['page'] in pages or b['source_id'] in cited}
    images = {}
    if supports_image:
        for page in manifest['pages']:
            image_id = f"image:page_{page['page']:03d}"
            if image_id in cited and image_id in item['image_ids']:
                images[image_id] = run / page['image_path']
        for entry in item.get('tool_history', []):
            result = entry.get('result', {})
            if result.get('tool') != 'zoom':
                continue
            for image_id in item['image_ids']:
                if image_id in cited and image_id.endswith('_tool'):
                    path = run / 'images' / (image_id.removeprefix('image:') + '.png')
                    if path.is_file():
                        images[image_id] = path
    payload = {
        'matched_design': {k: experiment[k] for k in ('question', 'varied_conditions', 'evaluation_units', 'protocol')},
        'reference_role_requirements': [criterion['required'] for row in checks for criterion in row['criteria']],
        'reference_locations': gold_evidence,
        'candidate_report': candidate,
        'pdf_text_by_source_id': source,
        'candidate_citations': sorted(cited),
        'visual_source_ids_attached': sorted(images),
        'candidate_citations_unavailable_to_judge': sorted(cited - set(source) - set(images)),
    }
    return payload, images, cited


def judge_case(payload, images, cited, model, key, structured, reasoning):
    system = (PROMPTS / 'role_judge_system.txt').read_text()
    content = [{'type': 'text', 'text': json.dumps(payload, ensure_ascii=False)}]
    for image_id, path in images.items():
        content.extend([{'type': 'text', 'text': f'PDF visual source {image_id}'},
                        {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' +
                         base64.b64encode(path.read_bytes()).decode()}}])
    fmt = ({'type': 'json_schema', 'json_schema': {'name': 'role_judgment', 'strict': True,
             'schema': JUDGE_SCHEMA}} if structured else {'type': 'json_object'})
    if not structured:
        system += '\nResponse schema: ' + json.dumps(JUDGE_SCHEMA)
    body = {'model': model, 'temperature': 0, 'max_tokens': 4096, 'response_format': fmt,
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': content}]}
    if reasoning:
        body['reasoning'] = reasoning
    record = {'version': VERSION, 'model': model, 'temperature': 0, 'max_tokens': 4096,
              'prompt_sha256': sha(system.encode()), 'system_prompt': system,
              'reasoning': reasoning, 'response_format': fmt['type'], 'input': payload,
              'image_sha256': {k: file_hash(p) for k, p in images.items()}, 'score': None}
    try:
        status, raw = post_completion({'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'}, body)
        record['http_status'] = status
        record['response'] = raw
        if status != 200:
            record['status'] = 'judge_api_error'
            return record
        decision = json.loads(raw['choices'][0]['message']['content'])
        record['decision'] = decision
        record['score'] = rubric_score(decision, set(payload['pdf_text_by_source_id']) | set(images), cited)
        record['status'] = 'scored' if record['score'] is not None else 'needs_human_review'
    except TimeoutError:
        record['status'] = 'judge_transport_error'
    except (KeyError, IndexError, TypeError, ValueError) as error:
        record.update(status='judge_invalid_output', error=str(error))
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('run', 'reference', 'checks', 'alignment', 'out'):
        parser.add_argument('--' + field, type=Path, required=True)
    parser.add_argument('--model', required=True)
    parser.add_argument('--prediction', type=Path, help='Aligned prediction file, including an explicit empty prediction after inventory failure')
    parser.add_argument('--experiment-id', action='append', help='Optional subset of gold IDs')
    parser.add_argument('--repeats', type=int, default=1)
    parser.add_argument('--key-file', type=Path, default=Path('api.key'))
    parser.add_argument('--allow-draft', action='store_true')
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error('repeats must be positive')
    if args.out.exists():
        parser.error('Choose a new output directory to preserve prior judgments')
    manifest_path = args.run / 'document/manifest.json'
    prediction_path = args.prediction or args.run / 'inventory.json'
    aligned = score_files(args.reference, prediction_path, args.alignment, manifest_path, allow_draft=args.allow_draft)
    reference = read_json(args.reference)
    manifest = read_json(manifest_path)
    gold_ids = set(args.experiment_id or [x['id'] for x in reference['experiments']])
    if not gold_ids <= {x['id'] for x in reference['experiments']}:
        parser.error('Unknown gold experiment ID')
    checks = [json.loads(s) for s in args.checks.read_text().splitlines() if s.strip()]
    if any(x['paper_id'] != reference['paper_id'] for x in checks):
        parser.error('Check file belongs to another paper')
    gen_model = read_json(args.run / 'stages/inventory.json')['model']
    if gen_model == args.model:
        parser.error('Use a judge model distinct from the generator')
    response = requests.get(API + '/models', timeout=20)
    response.raise_for_status()
    models = response.json()['data']
    judge = next((m for m in models if m['id'] == args.model), None)
    if not judge or not args.model.endswith(':free') or any(float(judge['pricing'].get(k) or 0) != 0
            for k in ('prompt', 'completion', 'request', 'image')):
        parser.error('Choose an available zero-price :free judge')
    supports_image = 'image' in judge['architecture']['input_modalities']
    structured = 'structured_outputs' in judge.get('supported_parameters', [])
    efforts = (judge.get('reasoning') or {}).get('supported_efforts') or []
    reasoning = {'effort': 'low'} if 'low' in efforts else None
    key = os.environ.get('OPENROUTER_API_KEY') or key_from_file(args.key_file)
    matches = {m['gold_id']: m['prediction_id'] for m in aligned['matches']}
    rows = []
    for index, exp in enumerate((e for e in reference['experiments'] if e['id'] in gold_ids), 1):
        gold_id = exp['id']
        pred = matches.get(gold_id)
        path = args.run / 'experiments' / f'{pred}.json'
        item = read_json(path) if pred and path.exists() else None
        analysis = item.get('analysis') if item else None
        if not (item and item['status'] in USABLE and isinstance(analysis, dict)
                and analysis.get('experiment_id') == pred):
            rows.append({'gold_id': gold_id, 'prediction_id': pred, 'repeat': None,
                         'score': 0, 'status': 'missing_or_invalid_analysis' if pred else 'missed_experiment'})
            continue
        role_checks = [r for r in checks if r['kind'] == 'claim_link' and gold_id in r['experiment_ids']]
        if not role_checks:
            parser.error(f'No role reference for {gold_id}')
        payload, imgs, cited = case_inputs(exp, role_checks, item, manifest, args.run, supports_image)
        for repeat in range(1, args.repeats + 1):
            record = judge_case(payload, imgs, cited, args.model, key, structured, reasoning)
            name = f'case_{index:03d}_repeat_{repeat:02d}.json'
            dump(args.out / name, record)
            rows.append({'gold_id': gold_id, 'prediction_id': pred, 'repeat': repeat,
                         'score': record['score'], 'status': record['status'], 'record': name,
                         'analysis_sha256': file_hash(path)})
            print(gold_id, repeat, record['status'], record['score'], flush=True)
    first = [r for r in rows if r['repeat'] in (None, 1)]
    valid = [r for r in first if r['score'] is not None]
    comparable = [r for r in valid if r['status'] == 'scored']
    dump(args.out / 'summary.json', {'version': VERSION, 'paper_id': reference['paper_id'], 'judge_model': args.model,
            'generator_model': gen_model, 'checks_sha256': file_hash(args.checks),
            'reference_sha256': aligned['reference_sha256'], 'alignment_sha256': aligned['alignment_sha256'],
            'pdf_sha256': aligned['pdf_sha256'], 'requested_gold_experiments': len(first),
            'all_requested_max': 2 * len(first),
            'pending_or_failed_judge_cases': len(first) - len(valid),
            'resolved_end_to_end': {'points': sum(r['score'] for r in valid), 'max': 2 * len(valid)},
            'valid_analysis_only': {'points': sum(r['score'] for r in comparable), 'max': 2 * len(comparable)},
            'rows': rows})


if __name__ == '__main__':
    main()
