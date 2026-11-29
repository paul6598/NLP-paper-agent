"""Generate a paper-independent inspection from local PDF text and optional visual results."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import time

import requests

from .pipeline import API, dump, key_from_file, sha, post_completion

VERSION = 'inspection-synthesis-v5-general'
PROMPTS = Path(__file__).resolve().parents[2] / 'prompts'


def build_prompt(manifest, text, visuals):
    system = (PROMPTS / 'synthesis_system.txt').read_text()
    # Avoid propagating unrequested numerical estimates from narrative answers.
    context = [{'visual_id': r['task']['visual_id'], 'page': r['page'],
                'image_evidence_id': r['image_evidence_id'],
                'axes': r['parsed']['axes'], 'legend': r['parsed']['legend'],
                'conditions': r['parsed']['conditions'],
                'readable_values': r['parsed']['readable_values']} for r in visuals]
    user = (PROMPTS / 'synthesis_user.txt').read_text().format(
        paper_id=manifest['paper_id'], paper_text=text, visual_count=len(context),
        visual_context=json.dumps(context, ensure_ascii=False))
    return system, user


def output_schema():
    def obj(properties):
        return {'type': 'object', 'properties': properties,
                'required': list(properties), 'additionalProperties': False}
    refs = {'type': 'array', 'items': {'type': 'string'}, 'minItems': 1}
    description = obj({'description': {'type': 'string'}, 'evidence_ids': refs})
    finding = obj({'category': {'type': 'string', 'enum': ['reporting_gap', 'scope_limitation', 'unknown']},
                   **{k: {'type': 'string'} for k in ['observation', 'interpretation',
                                                     'requested_information', 'must_not_conclude']},
                   'evidence_ids': refs})
    return obj({'paper_summary': {'type': 'string'},
                'experiments': {'type': 'array', 'items': description},
                'confirmed_settings': {'type': 'array', 'items': description},
                'findings': {'type': 'array', 'items': finding},
                'limitations': {'type': 'array', 'items': {'type': 'string'}}})


def validate_inspection(parsed, allowed):
    if not isinstance(parsed, dict) or set(parsed) != set(output_schema()['required']):
        raise ValueError('Missing or unexpected top-level fields')
    if not isinstance(parsed['paper_summary'], str):
        raise ValueError('Summary must be text')
    if not isinstance(parsed['limitations'], list) or not all(isinstance(x, str) for x in parsed['limitations']):
        raise ValueError('Limitations must be a text list')
    for section in ['experiments', 'confirmed_settings', 'findings']:
        if not isinstance(parsed[section], list):
            raise ValueError('Section must be a list: ' + section)
        for item in parsed[section]:
            if not isinstance(item, dict):
                raise ValueError('Section items must be objects')
            refs = item.get('evidence_ids')
            if not isinstance(refs, list) or not refs or any(not isinstance(x, str) or x not in allowed for x in refs):
                raise ValueError('Missing/invalid source ID in synthesis')
            if section == 'findings':
                fields = ['observation', 'interpretation', 'requested_information', 'must_not_conclude']
                if item.get('category') not in ('reporting_gap', 'scope_limitation', 'unknown'):
                    raise ValueError('Unsupported finding category')
            else:
                fields = ['description']
            if any(not isinstance(item.get(k), str) for k in fields):
                raise ValueError('Missing text field in ' + section)


def write_report(out, run, manifest, model, record, visual_count):
    dump(out / 'inspection.json', record['parsed'])
    text_link = os.path.relpath(run / 'document/text.txt', out)
    manifest_link = os.path.relpath(run / 'document/manifest.json', out)
    lines = [f'# {manifest["paper_id"]} — 실험 점검 보고서', '',
             '모델 생성 개발용 결과. 독립 judge·사람 교차 검토·코드 재현 결과가 아니다.', '',
             f'Model: `{model}`; prompt: `{VERSION}`; visual observations: {visual_count}.', '',
             f'원문: [source ID별 텍스트]({text_link}), [페이지·좌표 manifest]({manifest_link}).', '',
             '실험 목록은 종합 호출에서 생성한 잠정 목록이다. 인용 ID 검사는 의미적 타당성·완전성을 보증하지 않는다.', '']
    for label, key in [('논문 개요', 'paper_summary'), ('잠정 실험 목록', 'experiments'),
                       ('확인된 설정', 'confirmed_settings'), ('점검 결과', 'findings'), ('한계', 'limitations')]:
        lines += ['## ' + label, '', '```json', json.dumps(record['parsed'][key], ensure_ascii=False, indent=2), '```', '']
    (out / 'inspection.md').write_text('\n'.join(lines))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run', type=Path, required=True, help='Input directory containing document/manifest.json and text.txt')
    p.add_argument('--out', type=Path, help='Separate output directory; defaults to --run')
    p.add_argument('--model', default='nvidia/nemotron-3.5-super-vl:free')
    p.add_argument('--key-file', type=Path, default=Path('api.key'))
    p.add_argument('--prepare-only', action='store_true', help='Save assembled prompt/schema without API calls')
    a = p.parse_args()
    out = a.out or a.run
    out.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((a.run / 'document/manifest.json').read_text())
    text = (a.run / 'document/text.txt').read_text()
    results_path = a.run / 'results.json'
    results = json.loads(results_path.read_text())['results'] if results_path.exists() else []
    visuals = []
    for r in results:
        if r.get('status') == 'ok' and r.get('model_requested') == a.model:
            if r.get('pdf_sha256') != manifest['pdf_sha256']:
                raise SystemExit('Visual response belongs to a different PDF; refusing to mix evidence')
            visuals.append(r)
    system, user = build_prompt(manifest, text, visuals)
    schema = output_schema()
    body = {'model': a.model, 'temperature': 0, 'max_tokens': 8500,
            'reasoning': {'enabled': True, 'max_tokens': 1024},
            'response_format': {'type': 'json_schema', 'json_schema': {
                'name': 'paper_inspection', 'strict': True, 'schema': schema}},
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    cache = sha(json.dumps([VERSION, manifest['pdf_sha256'], body], ensure_ascii=False, sort_keys=True).encode())
    prepared = {'version': VERSION, 'paper_id': manifest['paper_id'], 'pdf_sha256': manifest['pdf_sha256'],
                'model': a.model, 'visual_count': len(visuals), 'cache_key': cache,
                'prompt': {'system': system, 'user': user}, 'schema': schema,
                'generation': {'temperature': 0, 'max_tokens': 8500, 'reasoning_max_tokens': 1024}}
    dump(out / 'synthesis_prompt.json', prepared)
    if a.prepare_only:
        print('Prepared prompt without API call:', out / 'synthesis_prompt.json')
        return
    path = out / 'synthesis_response.json'
    record = json.loads(path.read_text()) if path.exists() else {}
    allowed = {b['source_id'] for page in manifest['pages'] for b in page['blocks']}
    allowed.update(r['image_evidence_id'] for r in visuals)
    if record.get('cache_key') != cache or record.get('status') != 'ok':
        catalog = requests.get(API + '/models', timeout=30)
        catalog.raise_for_status()
        model = next((m for m in catalog.json()['data'] if m['id'] == a.model), None)
        if not model or not a.model.endswith(':free') or any(
                float(model['pricing'].get(k, '0')) != 0 for k in ['prompt', 'completion', 'image', 'request']):
            raise SystemExit('Only explicitly available zero-price :free models accepted')
        headers = {'Authorization': 'Bearer ' + (os.environ.get('OPENROUTER_API_KEY') or key_from_file(a.key_file)),
                   'Content-Type': 'application/json'}
        start = time.monotonic()
        record = {**prepared, 'created_utc': datetime.now(timezone.utc).isoformat()}
        try:
            status, payload = post_completion(headers, body)
        except TimeoutError:
            dump(path, {**record, 'status': 'transport_error', 'seconds': round(time.monotonic()-start, 3)})
            raise SystemExit('Synthesis transport deadline reached; secret not logged')
        record.update(http_status=status, seconds=round(time.monotonic()-start, 3))
        if status != 200:
            dump(path, {**record, 'status': 'api_error'})
            raise SystemExit(f'Synthesis failed (HTTP {status}); no successful report claimed')
        record['response'] = payload
        try:
            content = payload['choices'][0]['message']['content'].strip()
            if content.startswith('```'):
                content = content.split('\n', 1)[1].rsplit('```', 1)[0]
            parsed = json.loads(content)
            validate_inspection(parsed, allowed)
            record.update(parsed=parsed, status='ok')
        except (KeyError, ValueError, TypeError) as exc:
            record.update(status='invalid_output', validation_error=str(exc))
        dump(path, record)
    if record['status'] != 'ok':
        raise SystemExit('Synthesis output invalid; raw response retained')
    validate_inspection(record['parsed'], allowed)
    write_report(out, a.run, manifest, a.model, record, len(visuals))
    print('Synthesis saved:', out / 'inspection.md')
    print('Usage:', json.dumps(record.get('response', {}).get('usage', {})))


if __name__ == '__main__':
    main()
