"""Grade saved PDF-agent output with a paper-specific scorecard."""
import argparse
import base64
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import os
import re
import time
from pathlib import Path
from statistics import mean

import requests

from .agent import PROMPTS, obj as object_schema, schema_check
from .pipeline import API, dump, key_from_file, post_completion, sha
from .score_inventory import file_hash, score_files

from .score_settings import USABLE
REF_ID = re.compile(r'^(?:p\d{3,}_b\d{3,}|image:[A-Za-z0-9_-]+)$')

VERSION = 'scorecard-judge-v1.1'
KINDS = ('analysis', 'settings', 'claim_link')
LABELS = ('pass', 'missing', 'contradicted', 'unsupported', 'review')
STRING = {'type': 'string'}
STRINGS = {'type': 'array', 'items': STRING}
GUARD = object_schema({'verdict': {'type': 'string', 'enum': ['triggered', 'clear', 'review']},
                       'reason': STRING, 'excerpt_ids': STRINGS, 'reference_source_ids': STRINGS})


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


def decision_schema(payload):
    criteria = payload['rubric']
    cited = sorted(set(payload['candidate_citations']) & (
        set(payload['pdf_text_by_source_id']) | set(payload['visual_source_ids_attached'])))
    agent_source = {'type': 'string', 'enum': cited} if cited else STRING
    verdict = object_schema({'verdict': {'type': 'string', 'enum': list(LABELS)},
                             'reason': STRING, 'excerpt_ids': STRINGS,
                             'agent_source_ids': {'type': 'array', 'items': agent_source},
                             'reference_source_ids': STRINGS})
    return object_schema({
        'guards': object_schema({c['id']: GUARD for c in criteria if 'automatic_zero_if_judge_confirms' in c}),
        'criteria': object_schema({c['id']: verdict for c in criteria}),
        'role_core': verdict,
    })


REPORT_FIELDS = ('conditions', 'key_results', 'metric_results', 'claim_links', 'findings', 'evidence_ids',
                 'settings', 'summary', 'metrics', 'unresolved')


def report_excerpts(candidate):
    def visit(value, field, source_ids):
        if isinstance(value, str) and value.strip():
            yield {'field': field, 'text': value, 'source_ids': sorted(source_ids)}
        elif isinstance(value, list):
            for i, item in enumerate(value):
                yield from visit(item, f'{field}[{i}]', source_ids)
        elif isinstance(value, dict):
            local = set(value.get('evidence_ids', ())) | source_ids
            for key, item in value.items():
                if key != 'evidence_ids':
                    yield from visit(item, f'{field}.{key}' if field else key, local)

    return {f'A{i:03d}': excerpt for i, excerpt in enumerate(visit(candidate, '', set()), 1)}


def grade(decision, payload):
    schema_check(decision, decision_schema(payload))
    criteria = {c['id']: c for c in payload['rubric']}
    cited = set(payload['candidate_citations'])
    available = set(payload['pdf_text_by_source_id']) | set(payload['visual_source_ids_attached'])
    excerpts = payload['candidate_report']

    def validate(cid, row, contradiction, excerpt_required, pass_with_evidence=False):
        agent_refs = set(row.get('agent_source_ids', ()))
        refs = set(row['reference_source_ids']) | agent_refs
        if not row['reason'].strip() or not refs <= available:
            raise ValueError(f'{cid}: invalid source IDs or empty reason')
        ids = set(row['excerpt_ids'])
        if not ids <= excerpts.keys() or (excerpt_required and not ids):
            raise ValueError(f'{cid}: missing or unknown agent excerpt ID')
        linked = {source for eid in ids for source in excerpts[eid]['source_ids']}
        if (contradiction and not refs) or (pass_with_evidence and not agent_refs) or not agent_refs <= cited & linked:
            raise ValueError(f'{cid}: required evidence is missing or was not cited by the agent')

    points, errors = {}, {}
    for cid, row in {**decision['criteria'], 'role_core': decision['role_core']}.items():
        verdict = row['verdict']
        pass_with_evidence = verdict == 'pass' and criteria.get(cid, {}).get('requires_evidence', True)
        try:
            validate(cid, row, verdict == 'contradicted',
                     verdict in {'pass', 'contradicted'}, pass_with_evidence)
        except ValueError as error:
            errors[cid] = str(error)
            points[cid] = None
        else:
            points[cid] = None if verdict == 'review' else int(verdict == 'pass')
    for cid, row in decision['guards'].items():
        triggered = row['verdict'] == 'triggered'
        try:
            validate(cid, row, triggered, triggered)
        except ValueError as error:
            errors['guard:' + cid] = str(error)
            if points[cid] != 0:
                points[cid] = None
        else:
            if triggered:
                points[cid] = 0
            elif row['verdict'] == 'review' and points[cid] != 0:
                points[cid] = None
    core = points.pop('role_core')
    details = [points[cid] for cid, criterion in criteria.items() if criterion['kind'] == 'claim_link']
    role = None
    if core == 0:
        role = 0
    elif core == 1:
        if 0 in details:
            role = 1
        elif None not in details:
            role = 2
    return points, role, errors


def prepare(exp, item, manifest, run, supports_images):
    fields = REPORT_FIELDS if any(c['kind'] == 'settings' for c in exp['criteria']) else (
        field for field in REPORT_FIELDS if field != 'settings')
    candidate = {k: item['analysis'][k] for k in fields if k in item['analysis']}
    cited = set(citations(candidate))
    pages = {ref['pdf_page'] for criterion in exp['criteria'] for ref in criterion['reference_locations']}
    source = {}
    images = {}
    for page in manifest['pages']:
        page_id = f"image:page_{page['page']:03d}"
        for block in page['blocks']:
            if page['page'] in pages or block['source_id'] in cited:
                source[block['source_id']] = block['text']
        if supports_images and page_id in cited:
            path = run / page['image_path']
            if path.is_file():
                images[page_id] = path
    if supports_images:
        for image_id in cited & set(item['image_ids']):
            if image_id.endswith('_tool'):
                path = run / 'images' / (image_id.removeprefix('image:') + '.png')
                if path.is_file():
                    images[image_id] = path
    return {'matched_design': {k: exp[k] for k in ('question', 'varied_conditions',
                                                  'evaluation_units', 'protocol')},
            'rubric': exp['criteria'], 'candidate_report': report_excerpts(candidate),
            'automatic_zero_checks': {c['id']: c['automatic_zero_if_judge_confirms']
                                      for c in exp['criteria'] if 'automatic_zero_if_judge_confirms' in c},
            'candidate_citations': sorted(cited), 'pdf_text_by_source_id': source,
            'visual_source_ids_attached': sorted(images),
            'candidate_citations_unavailable': sorted(cited - source.keys() - images.keys())}, images


def call_judge(payload, images, model, key):
    system = (PROMPTS / 'scorecard_judge_system.txt').read_text()
    schema = decision_schema(payload)
    params = model.get('supported_parameters', [])
    if 'structured_outputs' in params:
        fmt = {'type': 'json_schema', 'json_schema': {'name': 'scorecard_verdict',
                                                     'strict': True, 'schema': schema}}
    else:
        fmt = {'type': 'json_object'}
        system += '\nResponse schema: ' + json.dumps(schema)
    content = [{'type': 'text', 'text': json.dumps(payload, ensure_ascii=False)}]
    for image_id, path in images.items():
        data = base64.b64encode(path.read_bytes()).decode()
        content.extend([{'type': 'text', 'text': f'PDF image {image_id}'},
                        {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + data}}])
    body = {'model': model['id'], 'temperature': 0, 'max_tokens': 6250, 'response_format': fmt,
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': content}]}
    efforts = (model.get('reasoning') or {}).get('supported_efforts') or []
    if 'none' in efforts:
        body['reasoning'] = {'effort': 'none'}
    elif 'low' in efforts:
        body['reasoning'] = {'effort': 'low'}
    record = {'version': VERSION, 'request': {k: v for k, v in body.items() if k != 'messages'},
              'prompt_sha256': sha(system.encode()), 'input': payload, 'system_prompt': system,
              'image_sha256': {k: file_hash(p) for k, p in images.items()}}
    try:
        status, raw = post_completion({'Authorization': 'Bearer ' + key,
                                       'Content-Type': 'application/json'}, body, deadline=150)
        record.update(http_status=status, response=raw)
        if status != 200:
            record['status'] = 'judge_api_error'
            return record
        content_text = raw['choices'][0]['message']['content']
        decision = json.loads(content_text)
        record['decision'] = decision
        points, score, errors = grade(decision, payload)
        record.update(status='scored' if None not in points.values() and score is not None else 'review',
                      criterion_points=points, role_points=score, validation_errors=errors)
    except TimeoutError as error:
        record.update(status='judge_transport_error', error=str(error))
    except (KeyError, IndexError, TypeError, ValueError) as error:
        record.update(status='judge_invalid_output', error=str(error))
    return record


def totals(rows, cases):
    def aggregate(values, max_per_value):
        known = [v for v in values if v is not None]
        return {'earned': sum(known), 'resolved_max': max_per_value * len(known),
                'eligible_max': max_per_value * len(values), 'unresolved': len(values) - len(known)}

    result = {kind: aggregate([row['criterion_points'].get(c['id'])
                              for row in rows for c in cases[row['gold_id']]['criteria']
                              if c['kind'] == kind], 1) for kind in KINDS}
    for component in ('reading', 'interpretation'):
        values = [row['criterion_points'].get(c['id']) for row in rows
                  for c in cases[row['gold_id']]['criteria'] if c.get('analysis_component') == component]
        if values:
            result[f'analysis_{component}'] = aggregate(values, 1)
    result['role_0_to_2'] = aggregate([row['role_points'] for row in rows], 2)
    return result


def experiment_macro(rows, cases):
    """Weight experiments equally and expose the range left by unresolved grades."""
    bounds = {kind: [] for kind in ('analysis', 'settings', 'role_0_to_2')}
    for row in rows:
        criteria = cases[row['gold_id']]['criteria']
        points = row['criterion_points']
        for kind in ('analysis', 'settings'):
            values = [points.get(c['id']) for c in criteria if c['kind'] == kind]
            if values:
                pending = values.count(None)
                earned = sum(v for v in values if v is not None)
                bounds[kind].append((earned / len(values), (earned + pending) / len(values), pending))
        role = row['role_points']
        bounds['role_0_to_2'].append((0, 2, 1) if role is None else (role, role, 0))

    result = {}
    for kind, scores in bounds.items():
        pending_count = sum(pending > 0 for _, _, pending in scores)
        lower = mean(low for low, _, _ in scores) if scores else None
        upper = mean(high for _, high, _ in scores) if scores else None
        result[kind] = {'score': lower if not pending_count else None,
                        'lower': lower, 'upper': upper, 'experiments': len(scores),
                        'unresolved_experiments': pending_count}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('run', 'reference', 'scorecard', 'alignment', 'out'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--prediction', type=Path)
    parser.add_argument('--model', required=True)
    parser.add_argument('--key-file', type=Path, default=Path('api.key'))
    parser.add_argument('--experiment-id', action='append')
    parser.add_argument('--allow-draft', action='store_true')
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    if args.workers < 1:
        parser.error('--workers must be positive')

    manifest_path = args.run / 'document/manifest.json'
    aligned = score_files(args.reference, args.prediction or args.run / 'inventory.json',
                          args.alignment, manifest_path, allow_draft=args.allow_draft)
    card = read_json(args.scorecard)
    if (card['schema_version'] != 'paper-scorecard-v1'
            or card['paper_id'] != aligned['paper_id']
            or card['pdf_sha256'] != aligned['pdf_sha256']
            or card['inventory_sha256'] != aligned['reference_sha256']):
        parser.error('Scorecard belongs to another paper or reference version')
    if card['annotation_status'] != 'human_reviewed' and not args.allow_draft:
        parser.error('Use --allow-draft to grade with an unreviewed scorecard')
    manifest = read_json(manifest_path)
    cases = {e['id']: e for e in card['experiments']}
    ids = args.experiment_id or list(cases)
    if not set(ids) <= cases.keys() or len(set(ids)) != len(ids):
        parser.error('Unknown or duplicate gold experiment ID')
    generator = read_json(args.run / 'stages/inventory.json')['model']
    if generator == args.model:
        parser.error('Use a Judge distinct from the generator')
    response = requests.get(API + '/models', timeout=20)
    response.raise_for_status()
    model = next((m for m in response.json()['data'] if m['id'] == args.model), None)
    if not model or not args.model.endswith(':free') or any(
            float(model['pricing'].get(k) or 0) for k in ('request', 'prompt', 'completion', 'image')):
        parser.error('Choose an available zero-price :free judge')
    key = os.environ.get('OPENROUTER_API_KEY') or key_from_file(args.key_file)
    try:
        args.out.mkdir(parents=True, exist_ok=args.resume)
    except FileExistsError:
        parser.error('Choose a new output directory to preserve earlier judgments')
    visual = 'image' in model['architecture']['input_modalities']
    matches = {m['gold_id']: m['prediction_id'] for m in aligned['matches']}
    def judge_case(gid):
        exp = cases[gid]
        pid = matches.get(gid)
        path = args.run / 'experiments' / f'{pid}.json'
        item = read_json(path) if pid and path.is_file() else None
        analysis = item.get('analysis') if item else None
        row = {'gold_id': gid, 'prediction_id': pid}
        if not (item and item['status'] in USABLE and isinstance(analysis, dict)
                and analysis.get('experiment_id') == pid):
            row.update(criterion_points={c['id']: 0 for c in exp['criteria']}, role_points=0,
                       status='missing_or_invalid_analysis' if pid else 'missed_experiment')
        else:
            payload, images = prepare(exp, item, manifest, args.run, visual)
            name = f'{gid}.json'
            target = args.out / name
            record = read_json(target) if args.resume and target.is_file() else {}
            system = (PROMPTS / 'scorecard_judge_system.txt').read_text()
            if 'structured_outputs' not in model.get('supported_parameters', []):
                system += '\nResponse schema: ' + json.dumps(decision_schema(payload))
            cache_ok = (record.get('version') == VERSION and record.get('status') in {'scored', 'review'}
                        and record.get('input') == payload and record.get('request', {}).get('model') == args.model
                        and record.get('prompt_sha256') == sha(system.encode())
                        and record.get('image_sha256') == {k: file_hash(p) for k, p in images.items()})
            if not cache_ok:
                record = call_judge(payload, images, model, key)
                retryable = {'judge_transport_error', 'judge_invalid_output'}
                if record.get('http_status') in {429, 502, 503, 504} or record['status'] in retryable:
                    dump(args.out / f'{gid}.first_attempt.json', record)
                    time.sleep(5)
                    record = call_judge(payload, images, model, key)
                dump(target, record)
            row.update(criterion_points=record.get('criterion_points', {}),
                       role_points=record.get('role_points'), status=record['status'],
                       judgment=name, analysis_sha256=file_hash(path))
        print(gid, row['status'], row['role_points'], flush=True)
        return row

    if args.workers == 1:
        rows = [judge_case(gid) for gid in ids]
    else:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            rows = list(pool.map(judge_case, ids))

    summary = {'version': VERSION, 'judge_model': args.model, 'generator': generator,
               'paper_id': card['paper_id'], 'run': str(args.run.resolve()),
               'scorecard_sha256': file_hash(args.scorecard), 'discovery': aligned,
               'rubric_revision': card.get('rubric_revision'),
               'not_scored': {gid: cases[gid]['not_scored'] for gid in ids if cases[gid].get('not_scored')},
               'scope': 'subset' if args.experiment_id else 'whole_paper',
               'case_status_counts': dict(Counter(row['status'] for row in rows)),
               'end_to_end': totals(rows, cases),
               'experiment_macro': experiment_macro(rows, cases),
               'available_agent_reports': totals([r for r in rows if 'judgment' in r], cases),
               'rows': rows}
    dump(args.out / 'summary.json', summary)


if __name__ == '__main__':
    main()
