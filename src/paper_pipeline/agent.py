"""Experiment-first 1+n+r pipeline; bounded local tools and no final synthesis call."""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
from threading import Lock
import time

import pymupdf
import requests

from .pipeline import API, extract, dump, sha, key_from_file, post_completion
from .recheck import apply_focused_edits, choose_target, editable_fields, table_layout
from .report import analysis_progress, write_report

VERSION = 'experiment-agent-v3'
PROMPTS = Path(__file__).resolve().parents[2] / 'prompts'
MODEL = 'nvidia/nemotron-3.5-super-vl:free'
SECTION_HEADING = re.compile(r'(?:[1-9]\d*|[A-Z])(?:\.[1-9]\d*)*[ \t]*\n[ \t]*[A-Z][^\n]{1,120}')


def obj(properties):
    return {'type': 'object', 'properties': properties, 'required': list(properties), 'additionalProperties': False}


def arr(item):
    return {'type': 'array', 'items': item}


STR = {'type': 'string'}
REFS = arr(STR)
PAGES = arr({'type': 'integer'})
INVENTORY_SCHEMA = obj({'paper_summary': STR, 'experiments': arr(obj({
    'question': STR, 'comparison': STR, 'evidence_ids': REFS,
    'design': obj({'anchor_id': STR, 'separate_comparison': STR,
                   'varied_conditions': REFS, 'evaluation_units': REFS, 'protocol': STR}),
    'result_evidence': arr(obj({'label': STR, 'role': {'type': 'string', 'enum': ['outcome', 'supporting_view']},
                                'pages': PAGES})),
    'setup_pages': PAGES, 'visual_pages': PAGES})), 'limitations': REFS})
ANALYSIS_SCHEMA = obj({'experiment_id': STR, 'summary': STR,
    'conditions': STR, 'metrics': REFS, 'key_results': STR, 'evidence_ids': REFS,
    'metric_results': arr(obj({'metric': STR, 'result': STR, 'evidence_ids': REFS})),
    'settings': arr(obj({'name': STR, 'value': STR, 'unit': STR,
                         'applies_to': STR, 'evidence_ids': REFS})),
    'claim_links': arr(obj({'claim': STR, 'result': STR, 'interpretation': STR, 'evidence_ids': REFS})),
    'findings': arr(obj({'category': {'type': 'string', 'enum': ['reporting_gap', 'scope_limitation', 'unknown']},
                        'observation': STR, 'interpretation': STR, 'evidence_ids': REFS})),
    'unresolved': REFS, 'next_action': obj({'tool': {'type': 'string', 'enum': [
        'finish', 'search_paper', 'read_pages', 'zoom']}, 'query': STR, 'pages': PAGES,
        'bbox': arr({'type': 'number'}), 'reason': STR})})


def schema_check(value, schema):
    """Validate the deliberately small JSON-schema subset used by this runner."""
    kind = schema['type']
    if kind == 'object':
        if not isinstance(value, dict) or set(value) != set(schema['required']):
            raise ValueError('Object fields do not match schema')
        for k, spec in schema['properties'].items():
            schema_check(value[k], spec)
    elif kind == 'array':
        if not isinstance(value, list):
            raise ValueError('Expected list')
        for item in value:
            schema_check(item, schema['items'])
    elif kind == 'string' and not isinstance(value, str):
        raise ValueError('Expected string')
    elif kind == 'integer' and (not isinstance(value, int) or isinstance(value, bool)):
        raise ValueError('Expected integer')
    elif kind == 'number' and (not isinstance(value, (int, float)) or isinstance(value, bool)):
        raise ValueError('Expected number')
    if 'enum' in schema and value not in schema['enum']:
        raise ValueError('Value outside enum')


def response_truncated(record):
    choices = record.get('response', {}).get('choices') or []
    return (record.get('status') == 'invalid_output' and bool(choices)
            and choices[0].get('finish_reason') == 'length')


class Client:
    def __init__(self, out, model, key, pdf_hash):
        self.out, self.model, self.key, self.pdf_hash = out, model, key, pdf_hash
        self.requests = self.cache_hits = 0
        self.counter_lock = Lock()

    def complete(self, stage, system, user, images, schema, *, max_tokens=10000, strict_schema=True):
        content = [{'type': 'text', 'text': user}]
        image_meta = []
        for entry in images:
            data = Path(entry['path']).read_bytes()
            image_meta.append({**entry, 'sha256': sha(data)})
            content += [{'type': 'text', 'text': f'Image evidence ID: {entry["id"]}; PDF page {entry["page"]}'},
                        {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + base64.b64encode(data).decode()}}]
        body = {'model': self.model, 'temperature': 0, 'max_tokens': max_tokens,
                'reasoning': {'enabled': True, 'max_tokens': 1024},
                'response_format': {'type': 'json_schema', 'json_schema': {'name': 'experiment_agent',
                                     'strict': True, 'schema': schema}},
                'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': content}]}
        if not strict_schema:
            body['response_format'] = {'type': 'json_object'}
        cache_key = sha(json.dumps([VERSION, self.pdf_hash, body], sort_keys=True).encode())
        cache_path = self.out / 'calls' / (cache_key + '.json')
        if cache_path.exists():
            record = json.loads(cache_path.read_text())
            if record.get('status') == 'ok':
                with self.counter_lock:
                    self.cache_hits += 1
                schema_check(record['parsed'], schema)
                dump(self.out / 'stages' / (stage + '.json'), record)
                return record
            if max_tokens < 16000 and response_truncated(record):
                dump(self.out / 'stages' / (stage + '.truncated.json'), record)
                return self.complete(stage, system, user, images, schema,
                                     max_tokens=16000, strict_schema=strict_schema)
        record = {'stage': stage, 'version': VERSION, 'cache_key': cache_key, 'model': self.model,
                  'pdf_sha256': self.pdf_hash, 'created_utc': datetime.now(timezone.utc).isoformat(),
                  'prompt': {'system': system, 'user': user}, 'images': image_meta, 'schema': schema,
                  'generation': {'temperature': 0, 'max_tokens': max_tokens, 'reasoning_max_tokens': 1024}}
        if not strict_schema:
            record['generation']['response_format'] = 'json_object'
        start = time.monotonic()
        with self.counter_lock:
            self.requests += 1
        try:
            status, payload = post_completion({'Authorization': 'Bearer ' + self.key,
                                               'Content-Type': 'application/json'}, body)
            record['http_status'] = status
            if status != 200:
                record['status'] = 'api_error'
            else:
                record['response'] = payload
                parsed = json.loads(payload['choices'][0]['message']['content'])
                schema_check(parsed, schema)
                record.update(status='ok', parsed=parsed)
        except TimeoutError:
            record['status'] = 'transport_error'
        except (ValueError, KeyError, TypeError):
            record['status'] = 'invalid_output'
        record['seconds'] = round(time.monotonic() - start, 3)
        dump(cache_path, record)
        dump(self.out / 'stages' / (stage + '.json'), record)
        if max_tokens < 16000 and response_truncated(record):
            dump(self.out / 'stages' / (stage + '.truncated.json'), record)
            return self.complete(stage, system, user, images, schema,
                                 max_tokens=16000, strict_schema=strict_schema)
        return record


def text_for(manifest, pages):
    return '\n\n'.join(f'=== PDF page {p["page"]} ===\n' + '\n'.join(
        f'[{b["source_id"]}] {b["text"]}' for b in p['blocks'])
        for p in manifest['pages'] if p['page'] in set(pages))


def source_ids(manifest, pages):
    return {b['source_id'] for p in manifest['pages'] if p['page'] in set(pages) for b in p['blocks']}


def validate_refs(refs, allowed, required=True):
    if (required and not refs) or any(x not in allowed for x in refs):
        raise ValueError('Empty or unknown evidence IDs')


def comparison_scope(exp):
    design = exp['design']
    return tuple(frozenset(' '.join(value.casefold().split()) for value in design[field] if value.strip())
                 for field in ('varied_conditions', 'evaluation_units'))


def protocol(exp):
    return ' '.join(exp['design']['protocol'].casefold().split())


def section_by_block(manifest):
    section = None
    sections = {}
    for page in manifest['pages']:
        for block in page['blocks']:
            if SECTION_HEADING.fullmatch(block['text']):
                section = block['source_id']
            sections[block['source_id']] = section
    return sections


def merge_result_evidence(first, other):
    for field in ('evidence_ids', 'setup_pages', 'visual_pages'):
        first[field] = list(dict.fromkeys(first[field] + other[field]))
    for evidence in other['result_evidence']:
        if evidence not in first['result_evidence']:
            first['result_evidence'].append(evidence)


def merge_design_candidates(first, other):
    merge_result_evidence(first, other)
    for field in ('varied_conditions', 'evaluation_units'):
        first['design'][field] = list(dict.fromkeys(first['design'][field] + other['design'][field]))
    first['source_questions'].extend(other['source_questions'])
    first['comparison'] = '\n'.join(dict.fromkeys(first['comparison'].splitlines() + other['comparison'].splitlines()))
    first['design']['protocol'] = '\n'.join(dict.fromkeys(
        first['design']['protocol'].splitlines() + other['design']['protocol'].splitlines()))


def validate_inventory(inventory, manifest):
    schema_check(inventory, INVENTORY_SCHEMA)
    allowed = source_ids(manifest, range(1, manifest['page_count']+1))
    grouped = {}
    for exp in inventory['experiments']:
        design = exp['design']
        validate_refs([design['anchor_id']], allowed)
        validate_refs(exp['evidence_ids'], allowed)
        exp['evidence_ids'] = list(dict.fromkeys([design['anchor_id']] + exp['evidence_ids']))
        result_pages = [page for evidence in exp['result_evidence'] for page in evidence['pages']]
        for page in result_pages + exp['setup_pages'] + exp['visual_pages']:
            if not 1 <= page <= manifest['page_count']:
                raise ValueError('Inventory page outside PDF')
        exp['source_questions'] = [exp['question']]
        key = (design['anchor_id'], ' '.join(design['separate_comparison'].casefold().split()))
        if key in grouped:
            merge_design_candidates(grouped[key], exp)
        else:
            grouped[key] = exp

    sections = section_by_block(manifest)
    by_section_scope = {}
    experiments = []
    supporting = []
    for exp in grouped.values():
        if exp['result_evidence'] and all(e['role'] == 'supporting_view' for e in exp['result_evidence']):
            supporting.append(exp)
            continue
        section = sections[exp['design']['anchor_id']]
        scope = comparison_scope(exp)
        key = (section, scope, protocol(exp))
        if section and all(scope) and protocol(exp) and not exp['design']['separate_comparison'].strip():
            if key in by_section_scope:
                merge_design_candidates(by_section_scope[key], exp)
                continue
            by_section_scope[key] = exp
        experiments.append(exp)

    unmatched = []
    for view in supporting:
        scope = comparison_scope(view)
        parents = [exp for exp in experiments if all(scope) and comparison_scope(exp) == scope]
        if len(parents) == 1:
            merge_result_evidence(parents[0], view)
        else:
            unmatched.append(view)
    inventory['unattached_supporting_evidence'] = unmatched
    inventory['experiments'] = experiments
    for index, exp in enumerate(experiments, 1):
        exp['result_pages'] = sorted({page for evidence in exp['result_evidence'] for page in evidence['pages']})
        outcome_pages = {page for evidence in exp['result_evidence'] if evidence['role'] == 'outcome'
                         for page in evidence['pages']}
        exp['visual_pages'] = sorted(dict.fromkeys(exp['visual_pages']), key=lambda page: page not in outcome_pages)
        exp['question'] = ' / '.join(dict.fromkeys(exp['source_questions']))
        exp['experiment_id'] = f'E{index:03d}'
    return inventory


def validate_analysis(result, experiment_id, allowed):
    schema_check(result, ANALYSIS_SCHEMA)
    if result['experiment_id'] != experiment_id:
        raise ValueError('Analysis returned another experiment ID')
    validate_refs(result['evidence_ids'], allowed)
    for metric_result in result['metric_results']:
        validate_refs(metric_result['evidence_ids'], allowed)
    for setting in result['settings']:
        if not all(setting[key].strip() for key in ('name', 'value', 'applies_to')):
            raise ValueError('A setting requires one named value and its condition')
        validate_refs(setting['evidence_ids'], allowed)
    for link in result['claim_links']:
        validate_refs(link['evidence_ids'], allowed)
    for finding in result['findings']:
        validate_refs(finding['evidence_ids'], allowed)


def search_paper(manifest, query, limit=3, exclude_pages=()):
    terms = set(re.findall(r'[\w-]+', query.lower()))
    ranked = []
    for p in manifest['pages']:
        if p['page'] in exclude_pages:
            continue
        for b in p['blocks']:
            words = set(re.findall(r'[\w-]+', b['text'].lower()))
            score = len(terms & words)
            if score:
                ranked.append((score, p['page'], b['source_id']))
    ranked.sort(key=lambda x: (-x[0], x[1], x[2]))
    pages = list(dict.fromkeys(x[1] for x in ranked))[:limit]
    return {'query': query, 'matched_pages': pages, 'matched_source_ids': [x[2] for x in ranked if x[1] in pages][:12],
            'searched_text_pages': list(range(1, manifest['page_count']+1)),
            'note': 'Local keyword search; no matches is not proof of absence.'}


def initial_context(exp, manifest, image_limit, *, full_text_analysis=False):
    if full_text_analysis:
        pages = [page['page'] for page in manifest['pages']]
    else:
        id_pages = {p['page'] for p in manifest['pages'] for b in p['blocks'] if b['source_id'] in exp['evidence_ids']}
        pages = sorted(id_pages | set(exp['result_pages']) | set(exp['setup_pages']))
    images = [{'id': f'image:page_{p:03d}', 'page': p, 'path': str(Path(manifest['_root']) / manifest['pages'][p-1]['image_path'])}
              for p in list(dict.fromkeys(exp['visual_pages']))[:image_limit]]
    return pages, images


def execute_tool(action, manifest, out, seen_pages, step, image_pages=()):
    tool = action['tool']
    if tool == 'search_paper':
        if not action['query'].strip():
            raise ValueError('Empty search query')
        found = search_paper(manifest, action['query'], exclude_pages=seen_pages)
        return found['matched_pages'], [], found
    if tool not in ['read_pages', 'zoom']:
        raise ValueError('Unknown tool')
    pages = list(dict.fromkeys(action['pages']))
    if not pages or len(pages)>3 or any(p<1 or p>manifest['page_count'] for p in pages):
        raise ValueError('Tool requires 1–3 valid pages')
    if tool == 'read_pages':
        pages = [p for p in pages if p not in seen_pages or p not in image_pages]
        images = [{'id': f'image:page_{p:03d}', 'page': p,
                   'path': str(Path(manifest['_root']) / manifest['pages'][p-1]['image_path'])} for p in pages]
        return pages, images, {'tool': tool, 'pages': pages}
    if len(pages)!=1 or len(action['bbox'])!=4:
        raise ValueError('Zoom requires one page and four coordinates')
    x0,y0,x1,y1 = action['bbox']
    if not (0<=x0<x1<=1000 and 0<=y0<y1<=1000):
        raise ValueError('Zoom bbox outside normalized page (0–1000)')
    path = out / 'images' / f'{step}.png'
    path.parent.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(manifest['pdf_path']) as doc:
        page = doc[pages[0]-1]
        width, height = page.rect.width, page.rect.height
        rect = pymupdf.Rect(x0 * width / 1000, y0 * height / 1000,
                            x1 * width / 1000, y1 * height / 1000)
        page.get_pixmap(dpi=220, clip=rect, alpha=False).save(path)
    image = {'id': f'image:{step}', 'page': pages[0], 'bbox': action['bbox'], 'path': str(path)}
    return pages, [image], {'tool': tool, 'page': pages[0], 'bbox': action['bbox'], 'image_id': image['id']}


def coverage_audit(inventory, manifest):
    linked = set(p for e in inventory['experiments'] for key in ['result_pages','setup_pages','visual_pages'] for p in e[key])
    cues = [{'page': p['page'], 'source_id': b['source_id'], 'text': b['text'][:220]}
            for p in manifest['pages'] for b in p['blocks']
            if re.match(r'^\s*(?:fig(?:ure)?\.?\s*\d|table\s+(?:\d|[IVX]+))', b['text'], re.I)]
    signatures = {}
    duplicates = []
    designs = {}
    shared_designs = []
    for e in inventory['experiments']:
        key = re.sub(r'\W+', '', (e['question']+' '+e['comparison']).lower())
        if key in signatures:
            duplicates.append([signatures[key], e['experiment_id']])
        signatures[key] = e['experiment_id']
        design = e['design']
        signature = (tuple(sorted({v.casefold().strip() for v in design['varied_conditions'] if v.strip()})),
                     tuple(sorted({v.casefold().strip() for v in design['evaluation_units'] if v.strip()})),
                     ' '.join(design['protocol'].casefold().split()))
        if all(signature):
            for other in designs.setdefault(signature, []):
                shared_designs.append([other, e['experiment_id']])
            designs[signature].append(e['experiment_id'])
    return {'unmapped_visual_cues': [x for x in cues if x['page'] not in linked],
            'exact_duplicate_question_pairs': duplicates,
            'same_reported_design_pairs': shared_designs,
            'consolidated_candidate_counts': {e['experiment_id']: len(e['source_questions'])
                                               for e in inventory['experiments'] if len(e['source_questions']) > 1},
            'unattached_supporting_evidence_count': len(inventory['unattached_supporting_evidence']),
            'note': 'Page and normalized text checks are heuristic. Unattached supporting evidence stays in the inventory.'}


def analyze_step(client, step, exp, overview, manifest, seen, images, previous, trace, remaining):
    allowed = source_ids(manifest, seen) | set(images)
    user = json.dumps({'experiment': exp, 'paper_overview': overview,
        'text_coverage_pages': sorted(seen), 'pdf_page_count': manifest['page_count'],
        'unread_visual_pages': [p for p in exp['visual_pages'] if f'image:page_{p:03d}' not in images],
        'available_image_ids': list(images), 'previous_analysis': previous,
        'tool_history': trace, 'remaining_rechecks': remaining}, ensure_ascii=False)
    user += '\nSUPPLIED TEXT:\n' + text_for(manifest, seen)
    schema = json.loads(json.dumps(ANALYSIS_SCHEMA))

    def restrict_refs(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key == 'evidence_ids':
                    value['items']['enum'] = sorted(allowed)
                else:
                    restrict_refs(value)
        elif isinstance(node, list):
            for item in node:
                restrict_refs(item)

    restrict_refs(schema)
    call = client.complete(step, (PROMPTS/'experiment_system.txt').read_text(), user, list(images.values()), schema)
    return call, allowed


def focused_step(client, step, item, target, manifest, pages, images, new_pages, new_images, tool_result):
    fresh = source_ids(manifest, set(new_pages) - pages) | {image['id'] for image in new_images}
    supplied = source_ids(manifest, new_pages) | {image['id'] for image in new_images}
    target_refs = supplied | {ref for ref, image in images.items() if image['page'] in new_pages}
    result = deepcopy(item['analysis'])
    labels = set(target['visual_labels'])
    fields = editable_fields(result, target['scope'], target_refs.__contains__, labels)
    additions_key = 'settings' if target['scope'] == 'settings' else 'metric_results'
    refs = arr({'type': 'string', 'enum': sorted(supplied)})
    addition = deepcopy(ANALYSIS_SCHEMA['properties'][additions_key]['items'])
    addition['properties']['evidence_ids'] = refs
    schema = obj({'assessment': STR,
                  'edits': arr(obj({'field': {'type': 'string', 'enum': sorted(fields)} if fields else STR,
                                   'after': STR, 'evidence_ids': refs})),
                  'additions': arr(addition), 'resolved': arr(obj({'index': {'type': 'integer'}, 'evidence_ids': refs}))})
    user = json.dumps({'experiment': item['experiment']['question'], 'scope': target['scope'],
                       'target': target['action'], 'tool_result': tool_result, 'new_evidence_ids': sorted(fresh),
                       'editable_fields': {path: row[key] for path, (row, key) in fields.items()},
                       'existing_rows': result[additions_key], 'unresolved': result['unresolved']}, ensure_ascii=False)
    table = any(kind == 'table' for kind, _ in labels)
    layout = (table_layout(manifest['pdf_path'], tool_result['page'], tool_result['bbox'])
              if table and target['action']['tool'] == 'zoom' else '')
    if layout:
        user += '\nTABLE TEXT IN VISUAL ORDER (columns align by horizontal position):\n' + layout
    else:
        user += '\nSUPPLIED TEXT FOR CONTEXT:\n' + text_for(manifest, new_pages)
    call = client.complete(step, (PROMPTS/'focused_recheck_system.txt').read_text(), user, new_images, schema)
    if call['status'] != 'ok':
        raise ValueError(f"{call['status']} ({call['http_status']})" if 'http_status' in call else call['status'])
    patch = call['parsed']
    schema_check(patch, schema)
    figure_text = ('\n'.join(b['text'] for p in new_pages for b in manifest['pages'][p - 1]['blocks'])
                   if labels and not table else None)
    changed = apply_focused_edits(result, fields, patch, supplied, fresh, additions_key, figure_text=figure_text)
    validate_analysis(result, item['experiment']['experiment_id'], source_ids(manifest, pages | set(new_pages))
                      | set(images) | {image['id'] for image in new_images})
    return result, {'assessment': patch['assessment'], 'edits': changed,
                    'additions': len(patch['additions']), 'resolved': len(patch['resolved'])}


def run_agent(manifest, out, client, max_rechecks=2, per_experiment_rechecks=1, image_limit=3,
              max_experiments=24, analysis_workers=1, *, full_text_analysis=False):
    inventory_schema = json.loads(json.dumps(INVENTORY_SCHEMA))
    page_numbers = list(range(1, manifest['page_count'] + 1))
    experiment_fields = inventory_schema['properties']['experiments']['items']['properties']
    experiment_fields['evidence_ids']['items']['enum'] = sorted(source_ids(manifest, page_numbers))
    result_pages = experiment_fields['result_evidence']['items']['properties']['pages']
    for page_field in (result_pages, experiment_fields['setup_pages'], experiment_fields['visual_pages']):
        page_field['items']['enum'] = page_numbers
    inventory_call = client.complete('inventory', (PROMPTS/'inventory_system.txt').read_text(),
        f'Use exact block IDs such as p004_b007. PDF page numbers range from 1 to {manifest["page_count"]}. '
        'Extract experiments from FULL PDF TEXT:\n' + text_for(manifest, page_numbers), [], inventory_schema)
    if inventory_call['status'] != 'ok':
        save_inspection(manifest, out, {}, [], {'status': 'inventory_failed', 'record_status': inventory_call['status']})
        raise ValueError('Inventory call failed; see stages/inventory.json')
    if max_rechecks is None:
        max_rechecks = len(inventory_call['parsed']['experiments'])
    try:
        inventory = validate_inventory(json.loads(json.dumps(inventory_call['parsed'])), manifest)
    except ValueError as exc:
        save_inspection(manifest, out, {}, [], {'status': 'invalid_inventory', 'error': str(exc)})
        raise
    dump(out/'inventory.json', inventory)
    dump(out/'coverage_audit.json', coverage_audit(inventory, manifest))
    if len(inventory['experiments'])>max_experiments:
        message = f"실험 {len(inventory['experiments'])}개를 찾았습니다. --max-experiments 현재 한도는 {max_experiments}개입니다."
        save_inspection(manifest, out, inventory, [], {'status': 'inventory_limit_exceeded', 'error': message})
        raise ValueError('Inventory exceeds --max-experiments; no experiments were silently dropped')
    overview = inventory['paper_summary']
    experiments = inventory['experiments']
    pool = ThreadPoolExecutor(max_workers=analysis_workers) if analysis_workers > 1 else None
    def first_analysis(exp):
        pages, images = initial_context(exp, manifest, image_limit, full_text_analysis=full_text_analysis)
        return analyze_step(client, exp['experiment_id'] + '_step_0', exp, overview, manifest,
                            set(pages), {img['id']: img for img in images}, None, [],
                            min(1, max_rechecks, per_experiment_rechecks))
    jobs = {exp['experiment_id']: pool.submit(first_analysis, exp) for exp in experiments} if pool else {}
    try:
        return finish_experiments(inventory, manifest, out, client, jobs,
                                  max_rechecks, per_experiment_rechecks, image_limit,
                                  full_text_analysis=full_text_analysis)
    finally:
        if pool:
            pool.shutdown()


def finish_experiments(inventory, manifest, out, client, jobs,
                       max_rechecks, per_experiment_rechecks, image_limit, *, full_text_analysis=False):
    final = []
    candidates = []
    experiments = inventory['experiments']
    budget = min(1, max_rechecks, per_experiment_rechecks)
    for exp in experiments:
        eid = exp['experiment_id']
        pages, initial_images = initial_context(exp, manifest, image_limit, full_text_analysis=full_text_analysis)
        seen = set(pages)
        images = {image['id']: image for image in initial_images}
        step = f'{eid}_step_0'
        if eid in jobs:
            call, allowed = jobs[eid].result()
        else:
            call, allowed = analyze_step(client, step, exp, inventory['paper_summary'], manifest,
                                         seen, images, None, [], budget)
        item = {'experiment': exp, 'status': call['status'], 'analysis': None,
                'text_coverage_pages': pages, 'image_ids': list(images), 'tool_history': []}
        final.append(item)
        if call['status'] != 'ok':
            continue
        result = call['parsed']
        findings = [finding for finding in result['findings'] if finding['evidence_ids']]
        excluded = len(result['findings']) - len(findings)
        if excluded:
            item['tool_history'].append({'step': step, 'excluded_unsourced_findings': excluded})
            result = {**result, 'findings': findings}
        try:
            validate_analysis(result, eid, allowed)
        except ValueError as exc:
            item.update(status='invalid_evidence', analysis=result)
            item['tool_history'].append({'validation_error': str(exc)})
            continue
        item.update(status='finished', analysis=result)
        action = result['next_action']
        missing_results = False
        if action['tool'] == 'finish':
            missing_results = not result['metric_results']
            unread = [p for p in exp['visual_pages'] if f'image:page_{p:03d}' not in images]
            related = [p for p in unread if missing_results and p in exp['result_pages']]
            if not related and not result['settings']:
                missing_results = False
                related = [p for p in unread if p in exp['setup_pages']]
            if not related:
                continue
            action = {'tool': 'read_pages', 'pages': related[:1], 'query': '', 'bbox': [],
                      'reason': 'Read the unread result image.' if missing_results else 'Read the unread setup for settings.'}
        if not budget:
            item['status'] = 'recheck_budget_exhausted'
            continue
        target = choose_target(exp, action, manifest, seen, images, missing_results=missing_results)
        if target is None:
            item['status'] = 'no_new_evidence'
            item['tool_history'].append({'requested_action': action, 'decision': 'no_specific_new_evidence'})
            continue
        candidates.append((target, item, seen, images))
    for item in final:
        dump(out/'experiments'/f"{item['experiment']['experiment_id']}.json", item)

    r_used = 0
    for target, item, seen, images in sorted(candidates, key=lambda entry: entry[0]['priority']):
        eid = item['experiment']['experiment_id']
        step = f'{eid}_step_1'
        trace = {'requested_action': item['analysis']['next_action'], 'selected_target': target}
        item['tool_history'].append(trace)
        if r_used >= max_rechecks:
            item['status'] = 'recheck_budget_exhausted'
            trace['decision'] = 'lower_priority_after_budget'
            continue
        try:
            image_pages = {image['page'] for image in images.values()}
            pages, found, tool_result = execute_tool(target['action'], manifest, out, seen, step+'_tool', image_pages)
            new_images = [image for image in found if image['id'] not in images]
        except ValueError as exc:
            item['status'] = 'invalid_tool_request'
            trace['error'] = str(exc)
            continue
        trace['result'] = tool_result
        if not set(pages) - seen and not new_images:
            item['status'] = 'no_new_evidence'
            continue
        r_used += 1
        try:
            result, patch_record = focused_step(client, step, item, target, manifest, seen, images,
                                                pages, new_images, tool_result)
        except ValueError as exc:
            item['status'] = 'recheck_failed'
            trace['recheck_error'] = str(exc)
            continue
        trace['focused_review'] = patch_record
        item.update(analysis=result, text_coverage_pages=sorted(seen | set(pages)),
                    image_ids=list(images) + [image['id'] for image in new_images])
    for item in final:
        eid = item['experiment']['experiment_id']
        dump(out/'experiments'/f'{eid}.json', item)
        print(eid, item['status'], 'rechecks used', r_used, flush=True)
    return save_report(manifest, out, inventory, final, r_used, client, len(experiments), max_rechecks,
                       full_text_analysis=full_text_analysis)


def save_report(manifest, out, inventory, results, rechecks, client, n, max_rechecks, *, full_text_analysis=False):
    summary = {'version': VERSION, **analysis_progress(results, n), 'pdf_sha256': manifest['pdf_sha256'],
        'inventory_provisional': True, 'recheck_policy': 'focused-evidence-v3', 'n': n, 'r': rechecks,
        'max_rechecks': max_rechecks,
        'logical_calls_executed': 1+len(results)+rechecks, 'planned_base_calls': 1+n,
        'provider_requests': client.requests, 'cache_hits': client.cache_hits,
        'note': 'One inventory + one initial call per experiment + bounded extra calls. Truncated JSON may receive one larger token budget.'}
    if full_text_analysis:
        summary['analysis_text_scope'] = 'full_pdf'
    save_inspection(manifest, out, inventory, results, summary)
    return summary


def save_inspection(manifest, out, inventory, results, summary):
    inspection = {'paper_id': manifest['paper_id'], 'inventory': inventory,
                  'experiments': results, 'run_status': summary}
    dump(out/'run_status.json', summary)
    dump(out/'inspection.json', inspection)
    write_report(out, inspection)


def recheck_budget(value):
    if value == 'inventory':
        return None
    return int(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--paper-id', help='Display identifier for PDFs with a generic filename')
    parser.add_argument('--model', default=MODEL)
    parser.add_argument('--key-file', type=Path, default=Path('api.key'))
    parser.add_argument('--max-rechecks', type=recheck_budget, default=2,
                        help='Per-paper limit, or inventory to use the number of items from the first model response')
    parser.add_argument('--per-experiment-rechecks', type=int, default=1,
                        help='Set to 0 to disable. The focused policy allows at most one check per experiment.')
    parser.add_argument('--max-images', type=int, default=3)
    parser.add_argument('--max-experiments', type=int, default=24)
    parser.add_argument('--analysis-workers', type=int, default=1)
    parser.add_argument('--full-text-analysis', action='store_true',
                        help='Supply every PDF text page to each experiment analysis; keep the original image selection')
    args = parser.parse_args()
    if (args.max_rechecks is not None and args.max_rechecks < 0
            or min(args.per_experiment_rechecks, args.max_images) < 0
            or min(args.max_experiments, args.analysis_workers) < 1):
        parser.error('Limits must be nonnegative; max-experiments must be positive')
    existing_manifest = args.out / 'document/manifest.json'
    if existing_manifest.exists() and json.loads(existing_manifest.read_text())['pdf_sha256'] != sha(args.pdf.read_bytes()):
        parser.error('Output directory belongs to a different PDF; choose a new --out directory')
    args.out.mkdir(parents=True, exist_ok=True)
    manifest = extract(args.pdf, args.out)
    if args.paper_id:
        manifest['paper_id'] = args.paper_id
        dump(existing_manifest, manifest)
    manifest['_root'] = str(args.out.resolve())
    response = requests.get(API+'/models', timeout=30)
    response.raise_for_status()
    model = next((m for m in response.json()['data'] if m['id']==args.model), None)
    if not model or not args.model.endswith(':free') or 'image' not in model['architecture']['input_modalities'] or any(
        float(model['pricing'].get(k, '0'))!=0 for k in ['prompt','completion','image','request']):
        raise SystemExit('Only currently available zero-price :free image models accepted')
    dump(args.out/'model_catalog.json', model)
    key = os.environ.get('OPENROUTER_API_KEY') or key_from_file(args.key_file)
    client = Client(args.out, args.model, key, manifest['pdf_sha256'])
    report_path = (args.out / 'inspection.md').resolve()
    try:
        result = run_agent(manifest, args.out, client, args.max_rechecks, args.per_experiment_rechecks,
                           args.max_images, args.max_experiments, args.analysis_workers,
                           full_text_analysis=args.full_text_analysis)
    except ValueError as exc:
        raise SystemExit(f'{exc}\n보고서: {report_path}') from exc
    print(f'보고서: {report_path}', flush=True)
    if result['status']!='finished':
        raise SystemExit(1)


if __name__=='__main__':
    main()
