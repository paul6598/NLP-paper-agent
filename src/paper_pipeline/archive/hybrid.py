"""Compare split vision and text analysis against a saved experiment inventory."""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor, as_completed
from decimal import Decimal
import json
import os
from pathlib import Path
import re
from threading import BoundedSemaphore
import time

import pymupdf

from ..agent import ANALYSIS_SCHEMA, MODEL, STR, arr, obj, schema_check, source_ids, text_for, validate_analysis
from ..pipeline import dump, key_from_file, post_completion, sha
from ..report import write_report


TEXT_MODEL = 'nvidia/nemotron-3-ultra-550b-a55b:free'
PROMPTS = Path(__file__).resolve().parent / 'prompts'
CELL_TAG = re.compile(r'\[\[(V\d{3,}-\d{3,})\]\]')
COMPARE_TAG = re.compile(r'\[\[compare:(V\d{3,}-\d{3,}),[ \t]*(V\d{3,}-\d{3,})\]\]')
SCALAR = re.compile(r'[+-]?\d+(?:\.\d+)?')
FIXED_SCALAR = re.compile(r'([+-]?\d+(?:\.\d+)?)\s*(?:\[fixed\]|\(fixed\))', re.I)
DUPLICATED_CELL = re.compile(r'(?<![\w.])([+-]?\d+(?:\.\d+)?)%?\s+' + CELL_TAG.pattern)
DUPLICATED_CELL_PAREN = re.compile(r'(?<![\w.])([+-]?\d+(?:\.\d+)?)%?\s*\(\s*' + CELL_TAG.pattern + r'\s*\)')
DUPLICATED_CELL_SUFFIX = re.compile(CELL_TAG.pattern + r'\s*=\s*([+-]?\d+(?:\.\d+)?)%?')
CAPTION = re.compile(r'^\s*(?:table|tab\.|figure|fig\.)\s+(?:\d+|[IVX]+)\b', re.I)
DECIMAL_RANGE = re.compile(r'\d+(?:\.\d+)?\s*%?\s*(?:[~∼–—]|\bto\b)\s*\d+\.\d+')
SETUP_HEADING = re.compile(
    r'^(?:appendix\s+)?(?:[A-Z0-9]+(?:\.[0-9]+)*\.?\s+)?(?:experiments|experimental setup|'
    r'implementation details|training details|training setup|hyperparameters|architecture details|'
    r'state and action space|materials and methods|study design)$', re.I)
ACTION_BOUNDS = {'tau max min', 'tau max tau min', 'τmax τmin', 'maximum minimum action duration'}
COUNT_IDENTIFIER = re.compile(r'(?:num|number_of)_([a-z][a-z0-9]*(?:_[a-z0-9]+)*)')
COMPACT_RETRY = (
    'For this transport retry, keep each prose field to one concise sentence. Use short field values '
    'and the fewest applicable evidence IDs. Prioritize complete, condition-specific reproduction '
    'settings over long prose. At most two claim links and two findings. Output compact JSON.'
)
VISION_SCHEMA = obj({
    'cells': arr(obj({'source': STR, 'condition': STR, 'metric': STR, 'value': STR, 'unit': STR})),
    'observations': arr(obj({'source': STR, 'observation': STR})),
})
RESULT_SCHEMA = obj({
    'analysis': ANALYSIS_SCHEMA, 'visual_result_ids': arr(STR),
    'display': obj({'question': STR, 'comparison': STR, 'protocol': STR}),
})
REPORT_SCHEMA = obj({
    **{field: ANALYSIS_SCHEMA['properties'][field] for field in ('summary', 'key_results', 'claim_links')},
    'visual_result_ids': arr(STR),
})


def load(path):
    return json.loads(path.read_text())


def parse_response(response, schema):
    stripped = re.sub(r'^\s*```(?:json)?\s*|\s*```\s*$', '', response)
    parsed = json.loads(stripped)
    if schema is RESULT_SCHEMA and isinstance(parsed, dict):
        analysis = parsed.get('analysis')
        if isinstance(analysis, dict) and isinstance(analysis.get('settings'), list):
            for setting in analysis['settings']:
                if isinstance(setting, dict) and 'metric' in setting and 'name' not in setting:
                    setting['name'] = setting.pop('metric')
    schema_check(parsed, schema)
    return parsed


class Requests:
    def __init__(self, key, workers):
        self.headers = {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'}
        self.slots = BoundedSemaphore(workers)

    def complete(self, stage, model, system, user, schema, image=None):
        content = user
        generation = {'max_tokens': 10000, 'temperature': 0}
        if image is not None:
            encoded = base64.b64encode(image.read_bytes()).decode('ascii')
            content = [{'type': 'text', 'text': user},
                       {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + encoded}}]
            generation['response_format'] = {'type': 'json_schema', 'json_schema': {
                'name': 'page_observations', 'strict': True, 'schema': schema}}
            generation['reasoning'] = {'enabled': True, 'max_tokens': 1024}
        else:
            generation['reasoning'] = {'effort': 'low'}
            system += '\n\nExact JSON schema:\n' + json.dumps(schema)
        body = dict(generation, model=model, messages=[
            {'role': 'system', 'content': system}, {'role': 'user', 'content': content}])
        fingerprint = sha(json.dumps(body, ensure_ascii=False, sort_keys=True).encode())
        if stage.exists():
            cached = load(stage)
            if cached.get('fingerprint') == fingerprint:
                if cached['status'] == 'ok':
                    return cached
                if cached.get('response'):
                    try:
                        cached['parsed'] = parse_response(cached['response'], schema)
                    except (TypeError, ValueError):
                        pass
                    else:
                        cached['status'] = 'ok'
                        dump(stage, cached)
                        return cached
        record = {'model': model, 'fingerprint': fingerprint, 'attempts': [],
                  'image': image.name if image else None, 'temperature': 0, 'prompt': {'system': system, 'user': user}}
        for retry in range(3):
            compact = image is None and schema is RESULT_SCHEMA and any(
                attempt['status'] == 0 for attempt in record['attempts'])
            request = body
            if compact:
                request = {**body, 'max_tokens': 4500, 'reasoning': {'effort': 'none'}, 'messages': [
                    {'role': 'system', 'content': system + '\n\n' + COMPACT_RETRY},
                    body['messages'][1],
                ]}
            try:
                with self.slots:
                    started = time.monotonic()
                    deadline = 180 if image else 240 if compact else 360
                    status, payload = post_completion(self.headers, request, deadline=deadline)
            except TimeoutError:
                status, payload = 0, {}
            record['attempts'].append({'status': status, 'seconds': round(time.monotonic() - started, 2),
                                       'error': payload.get('error')})
            if compact:
                record['attempts'][-1]['mode'] = 'compact'
            if status == 200:
                try:
                    response = payload['choices'][0]['message']['content']
                    record.update(response=response, usage=payload.get('usage'), provider=payload.get('provider'))
                    parsed = parse_response(response, schema)
                    record.update(status='ok', parsed=parsed)
                    break
                except (IndexError, KeyError, TypeError, ValueError) as exc:
                    record.update(status='invalid_output', error=str(exc))
            else:
                record['status'] = 'api_error' if status else 'transport_error'
                if status not in (0, 408, 429, 500, 502, 503, 504):
                    break
            if retry < 2:
                time.sleep(3 * (retry + 1))
        dump(stage, record)
        return record


def experiment_pages(exp, field):
    return set(exp.get(field) or [])


def setup_reference_pages(manifest):
    """Surface shared methods and appendix setup headings without using annotations."""
    return {page['page'] for page in manifest['pages']
            if any(SETUP_HEADING.fullmatch(' '.join(block['text'].split())) for block in page['blocks'])}


def page_groups(manifest, experiments):
    captions = {page['page'] for page in manifest['pages']
                if any(CAPTION.match(block['text']) for block in page['blocks'])}
    groups = {}
    for exp in experiments:
        source = experiment_pages(exp, 'result_pages') | experiment_pages(exp, 'setup_pages')
        selected = experiment_pages(exp, 'visual_pages') | (source & captions)
        for page in sorted(selected):
            groups.setdefault(page, []).append(exp)
    return groups


def table_crop(pdf_path, page_number, source, target):
    match = CAPTION.match(source)
    if not match:
        return False
    with pymupdf.open(pdf_path) as pdf:
        page = pdf[page_number - 1]
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                label = CAPTION.match(''.join(span['text'] for span in line['spans']))
                if not label or label[0].casefold().split() != match[0].casefold().split():
                    continue
                left, top, right, bottom = line['bbox']
                mid = page.rect.width / 2
                bounds = pymupdf.Rect(
                    mid if left > mid else 0, max(0, top - 215),
                    mid if right < mid else page.rect.width, min(page.rect.height, bottom + 72))
                page.get_pixmap(matrix=pymupdf.Matrix(3.5, 3.5), clip=bounds).save(target)
                return True
    return False


def conflicting_sources(cells):
    by_label = {}
    conflicts = set()
    for cell in cells:
        source, condition, metric = (cell[field].strip().casefold()
                                     for field in ('source', 'condition', 'metric'))
        identity = (source, condition, metric)
        value = (cell['value'], cell['unit'])
        if identity in by_label and value != by_label[identity]:
            conflicts.add(cell['source'])
        by_label[identity] = value
    return sorted(conflicts)


def read_page(client, out, baseline, manifest, page, experiments, model):
    page_data = manifest['pages'][page - 1]
    targets = [{'question': exp['question'], 'comparison': exp['comparison'],
                'result_evidence': exp.get('result_evidence', [])} for exp in experiments]
    user = f'PDF page {page}\nRelated experiment descriptions:\n{json.dumps(targets, ensure_ascii=False)}'
    response = client.complete(out / 'stages' / f'vision_p{page:03d}.json', model,
                               (PROMPTS / 'hybrid_vision.txt').read_text(), user,
                               VISION_SCHEMA, baseline / page_data['image_path'])
    result = {'page': page, 'status': response['status'], 'cells': [], 'observations': [], 'rechecks': []}
    if response['status'] == 'ok':
        cells = response['parsed']['cells']
        for index, source in enumerate(conflicting_sources(cells), 1):
            pdf = Path(manifest['pdf_path'])
            crop = out / 'stages' / f'vision_p{page:03d}_crop{index}.png'
            if not pdf.is_file() or not table_crop(pdf, page, source, crop):
                continue
            focused = client.complete(crop.with_suffix('.json'), model, (PROMPTS / 'hybrid_vision.txt').read_text(),
                                      f'{user}\nFocus only on {source}. Some observed cells had the same '
                                      'row and column labels but different values. Reconstruct the full hierarchical '
                                      'column labels and expanded rows from the crop. Match all pictograms to '
                                      'their meanings in the caption. Give each cell a unique condition and metric.',
                                      VISION_SCHEMA, crop)
            corrected = [cell for cell in focused.get('parsed', {}).get('cells', [])
                         if cell['source'].strip().casefold() == source.strip().casefold()]
            accepted = bool(corrected) and not conflicting_sources(corrected)
            result['rechecks'].append({'source': source, 'status': focused['status'], 'accepted': accepted})
            if accepted:
                cells = [cell for cell in cells if cell['source'].strip().casefold() != source.strip().casefold()]
                cells.extend(corrected)
        conflicts = {source.casefold() for source in conflicting_sources(cells)}
        unique = []
        for cell in cells:
            if cell['source'].casefold() in conflicts:
                continue
            if cell['unit'].strip().casefold() in ('none', 'n/a', 'unitless'):
                cell = dict(cell, unit='')
            if all(cell[k].strip() for k in ('source', 'condition', 'metric', 'value')) and cell not in unique:
                unique.append(cell)
        result['cells'] = [dict(cell, id=f'V{page:03d}-{index:03d}')
                           for index, cell in enumerate(unique, 1)]
        result['observations'] = response['parsed']['observations']
    print(f'{manifest["paper_id"]} vision p{page:03d}: {result["status"]}, {len(result["cells"])} cells', flush=True)
    return result


def visual_value(cell):
    return cell['value'] + (cell['unit'] if cell['unit'] == '%' else ' ' + cell['unit'] if cell['unit'] else '')


def visual_source(cell_id):
    return 'image:page_' + cell_id[1:].split('-', 1)[0]


def render_comparison(left, right):
    fields = ('source', 'metric', 'unit')
    # Transcriptions can put a table's parent column in the condition path.
    left_group = left['condition'].split(' | ')[1:2]
    right_group = right['condition'].split(' | ')[1:2]
    if (any(left[field] != right[field] for field in fields)
            or left_group != right_group
            or left['condition'] == right['condition']
            or not all(SCALAR.fullmatch(cell['value']) for cell in (left, right))):
        raise ValueError('Visual comparison needs distinct conditions and comparable scalar cells')
    a, b = (Decimal(cell['value']) for cell in (left, right))
    if a == b:
        return (f'{left["metric"]}에서 두 조건({left["condition"]}, {right["condition"]})의 값은 '
                f'{visual_value(left)}로 같았다')
    direction = '높았다' if a > b else '낮았다'
    return (f'{left["metric"]}에서 {left["condition"]}의 값({visual_value(left)})이 '
            f'{right["condition"]}의 값({visual_value(right)})보다 {direction}')


def normalize_settings(rows):
    """Normalize explicit count labels and bounds while retaining source values and scope."""
    settings = []
    for row in rows:
        if count := COUNT_IDENTIFIER.fullmatch(row['name']):
            row = {**row, 'name': count[1].replace('_', ' ')}
        name = ' '.join(re.findall(r'[^\W_]+', row['name'].casefold()))
        if name not in ACTION_BOUNDS:
            settings.append(row)
            continue
        fixed = FIXED_SCALAR.fullmatch(row['value'].strip())
        values = [part.strip() for part in row['value'].split(',')]
        if fixed:
            settings.append({**row, 'name': 'fixed action duration', 'value': fixed[1]})
        elif len(values) == 2 and all(SCALAR.fullmatch(part) for part in values):
            names = ('maximum action duration', 'minimum action duration')
            settings.extend({**row, 'name': knob, 'value': value} for knob, value in zip(names, values))
        else:
            settings.append(row)
    return settings


def scope_visual_cells(exp, selected):
    """Restrict a grouped table when the experiment names its outcome groups."""
    question = ' '.join((exp['question'], exp['comparison']))
    groups = {}
    for cell in selected:
        parts = cell['condition'].split(' | ')
        if len(parts) > 1:
            groups.setdefault((visual_source(cell['id']), cell['source']), set()).add(parts[1])
    named = {source: {group for group in labels
                      if re.search(r'(?<!\w)' + re.escape(group) + r'(?!\w)', question, re.I)}
             for source, labels in groups.items() if len(labels) > 1}
    scoped = []
    for cell in selected:
        permitted = named.get((visual_source(cell['id']), cell['source']))
        parts = cell['condition'].split(' | ')
        if not permitted or len(parts) == 1 or parts[1] in permitted:
            scoped.append(cell)
    return scoped


def check_visual_ranges(client, out, eid, exp, model, result, cells):
    analysis = result['analysis']
    prose = {field: analysis[field] for field in ('summary', 'key_results', 'claim_links')}
    merged = ' '.join([prose['summary'], prose['key_results']] +
                      [link['result'] + ' ' + link['interpretation'] for link in prose['claim_links']])
    if not result['visual_result_ids'] or not DECIMAL_RANGE.search(merged):
        return result, None
    selected = scope_visual_cells(exp, [cells[ref] for ref in result['visual_result_ids'] if ref in cells])
    context = {'experiment_question': exp['question'], 'comparison': exp['comparison'],
               'claim_candidates': [{'claim': link['claim'], 'evidence_ids': link['evidence_ids']}
                                    for link in prose['claim_links']],
               'selected_visual_cells': selected}
    checked = client.complete(
        out / 'stages' / f'check_{eid}.json', model, (PROMPTS / 'hybrid_check.txt').read_text(),
        json.dumps(context, ensure_ascii=False), REPORT_SCHEMA)
    if checked['status'] != 'ok':
        return result, checked['status']
    revision = dict(checked['parsed'])
    ids = revision.pop('visual_result_ids')
    if not set(ids) <= {cell['id'] for cell in selected}:
        return result, 'out_of_scope_visual_ids'
    if DECIMAL_RANGE.search(json.dumps(revision, ensure_ascii=False)):
        return result, 'unverified_range'
    prose = [revision[field] for field in ('summary', 'key_results')]
    prose.extend(link[field] for link in revision['claim_links'] for field in ('claim', 'result', 'interpretation'))
    language = 'ok' if all(re.search(r'[가-힣]', value) for value in prose if value) else 'non_korean_prose'
    return {**result, 'analysis': {**analysis, **revision}, 'visual_result_ids': ids}, language


def resolve_result(result, eid, allowed, cells):
    analysis = {**result['analysis'], 'metric_results': list(result['analysis']['metric_results'])}
    selected = list(dict.fromkeys(result['visual_result_ids']))
    if any(key not in cells for key in selected):
        raise ValueError('Unknown selected visual cell')
    for key in selected:
        cell = cells[key]
        analysis['metric_results'].append({'metric': cell['metric'], 'result': f'{cell["condition"]} {visual_value(cell)}',
                                           'evidence_ids': [visual_source(key)]})

    def replace(value):
        if isinstance(value, str):
            comparisons = COMPARE_TAG.findall(value)
            used = CELL_TAG.findall(value) + [key for pair in comparisons for key in pair]
            if any(key not in selected for key in used):
                raise ValueError('Unselected visual cell placeholder')

            def compare(match):
                left, right = match.groups()
                if visual_source(left) != visual_source(right):
                    raise ValueError('Visual comparison spans different pages')
                return render_comparison(cells[left], cells[right])

            def deduplicate(match, key, number):
                exact = cells[key]['value']
                if re.fullmatch(r'[+-]?\d+(?:\.\d+)?', exact) and Decimal(exact) == Decimal(number):
                    return f'[[{key}]]'
                return match[0]

            value = DUPLICATED_CELL.sub(lambda m: deduplicate(m, m[2], m[1]), value)
            value = DUPLICATED_CELL_PAREN.sub(lambda m: deduplicate(m, m[2], m[1]), value)
            value = DUPLICATED_CELL_SUFFIX.sub(lambda m: deduplicate(m, m[1], m[2]), value)
            return COMPARE_TAG.sub(compare, CELL_TAG.sub(lambda m: visual_value(cells[m[1]]), value))
        if isinstance(value, list):
            return [replace(item) for item in value]
        if isinstance(value, dict):
            return {key: ([visual_source(ref) if ref in cells else ref
                           for ref in item] if key == 'evidence_ids' else replace(item))
                    for key, item in value.items()}
        return value

    analysis = replace(analysis)
    analysis['settings'] = normalize_settings(analysis['settings'])
    analysis['evidence_ids'] = list(dict.fromkeys(analysis['evidence_ids'] +
        [entry['evidence_ids'][0] for entry in analysis['metric_results'] if entry['evidence_ids']]))
    validate_analysis(analysis, eid, allowed)
    return analysis, replace(result['display'])


def analyze(client, out, manifest, inventory, exp, visual, model):
    eid = exp['experiment_id']
    pages = {1} | set().union(*(experiment_pages(exp, name) for name in ('result_pages', 'setup_pages', 'visual_pages')))
    refs = exp.get('evidence_ids', []) + [exp.get('design', {}).get('anchor_id', '')]
    pages |= {int(ref[1:ref.index('_')]) for ref in refs if re.fullmatch(r'p\d+_b\d+', ref)}
    neighbors = {page + offset for page in pages - {1} for offset in (-1, 1)}
    shared_setup = setup_reference_pages(manifest) - pages
    related = [row for row in visual if row['page'] in pages | neighbors and row['status'] == 'ok']
    cells = {cell['id']: cell for row in related for cell in row['cells']}
    images = [f'image:page_{row["page"]:03d}' for row in related]
    pages |= shared_setup
    allowed = source_ids(manifest, pages) | set(images)
    context = json.dumps({'paper_summary': inventory['paper_summary'], 'experiment': exp,
                          'shared_setup_reference_pages': sorted(shared_setup),
                          'image_evidence_ids': images,
                          'visual_evidence': related}, ensure_ascii=False)
    response = client.complete(out / 'stages' / f'text_{eid}.json', model,
                               (PROMPTS / 'hybrid_analysis.txt').read_text(),
                               f'{context}\n\nPDF excerpts:\n{text_for(manifest, pages)}', RESULT_SCHEMA)
    status = response['status']
    item = {'experiment': exp, 'status': status, 'analysis': None, 'text_coverage_pages': sorted(pages),
            'image_ids': images, 'tool_history': []}
    if status == 'ok':
        try:
            draft, checked = check_visual_ranges(client, out, eid, exp, model, response['parsed'], cells)
            if checked is not None:
                item['tool_history'].append({'check': 'visual_range', 'status': checked})
            unknown_cells = set(draft['visual_result_ids']) - cells.keys()
            if unknown_cells:
                draft = {**draft, 'visual_result_ids': [key for key in draft['visual_result_ids'] if key in cells]}
                item['tool_history'].append({'unsupported_visual_ids': sorted(unknown_cells)})
            available = allowed | cells.keys()
            analysis = dict(draft['analysis'])
            unsupported = {}
            for field in ('settings', 'claim_links', 'findings', 'metric_results'):
                rejected = [entry for entry in analysis[field] if not entry['evidence_ids']
                            or not set(entry['evidence_ids']) <= available]
                if rejected:
                    unsupported[field] = rejected
                    analysis[field] = [entry for entry in analysis[field] if entry not in rejected]
            if unsupported:
                draft = {**draft, 'analysis': analysis}
                item['tool_history'].append({'unsupported_rows': unsupported})
            item['analysis'], item['display'] = resolve_result(draft, eid, allowed, cells)
            if item['analysis']['next_action']['tool'] != 'finish':
                item['status'] = 'recheck_budget_exhausted'
            elif (unsupported or unknown_cells or checked not in (None, 'ok')
                  or any(row['status'] != 'ok' and row['page'] in pages for row in visual)):
                item['status'] = 'recheck_failed'
            else:
                item['status'] = 'finished'
        except ValueError as exc:
            item.update(status='invalid_evidence', tool_history=[{'validation_error': str(exc)}])
    dump(out / 'experiments' / f'{eid}.json', item)
    print(f'{manifest["paper_id"]} {eid}: {item["status"]}', flush=True)
    return item


def run_paper(client, workers, baseline, out, vision_model, text_model):
    inventory = load(baseline / 'inventory.json')
    manifest = load(baseline / 'document/manifest.json')
    experiments = inventory['experiments']
    out.mkdir(parents=True, exist_ok=True)
    if not (out / 'document').exists():
        (out / 'document').symlink_to((baseline / 'document').resolve(), target_is_directory=True)
    dump(out / 'inventory.json', inventory)
    groups = page_groups(manifest, experiments)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        visual_futures = [pool.submit(read_page, client, out, baseline, manifest, page, groups[page], vision_model)
                          for page in sorted(groups)]
        visual = sorted((job.result() for job in as_completed(visual_futures)), key=lambda row: row['page'])
        dump(out / 'visual_evidence.json', visual)
        jobs = {exp['experiment_id']: pool.submit(analyze, client, out, manifest, inventory, exp, visual, text_model)
                for exp in experiments}
        items = [jobs[exp['experiment_id']].result() for exp in experiments]
    return save_paper(out, manifest, inventory, visual, items, vision_model, text_model)


def save_paper(out, manifest, inventory, visual, items, vision_model, text_model):
    experiments = inventory['experiments']
    done = sum(row['status'] == 'finished' for row in items)
    summary = {'version': 'hybrid-pilot-v2', 'status': 'finished' if done == len(experiments) else 'partial',
               'pdf_sha256': manifest['pdf_sha256'], 'n': len(experiments),
               'analyzed_experiments': sum(item['analysis'] is not None for item in items),
               'finished_experiments': done, 'visual_pages': len(visual),
               'visual_pages_read': sum(row['status'] == 'ok' for row in visual),
               'visual_rechecks': sum(len(row['rechecks']) for row in visual),
               'text_rechecks': sum(entry.get('check') == 'visual_range' for row in items for entry in row['tool_history']),
               'vision_model': vision_model, 'text_model': text_model, 'inventory_reused': True}
    summary['logical_calls'] = len(visual) + len(experiments) + summary['visual_rechecks'] + summary['text_rechecks']
    inspection = {'paper_id': manifest['paper_id'], 'inventory': inventory, 'experiments': items, 'run_status': summary}
    dump(out / 'run_status.json', summary)
    dump(out / 'inspection.json', inspection)
    display = {item['experiment']['experiment_id']: item.get('display') or {} for item in items}
    presented = []
    for exp in experiments:
        labels = display[exp['experiment_id']]
        translated = dict(exp, design=dict(exp.get('design', {})))
        for field in ('question', 'comparison'):
            if labels.get(field):
                translated[field] = labels[field]
        if labels.get('protocol'):
            translated['design']['protocol'] = labels['protocol']
        presented.append(translated)
    write_report(out, {**inspection, 'inventory': {**inventory, 'experiments': presented}})
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('papers', nargs='+')
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--key-file', type=Path, default=Path('api.key'))
    parser.add_argument('--workers', type=int, default=6)
    parser.add_argument('--vision-model', default=MODEL)
    parser.add_argument('--text-model', default=TEXT_MODEL)
    args = parser.parse_args()
    if args.workers < 1 or len(args.papers) != len(set(args.papers)):
        parser.error('Use a positive worker count and unique paper names')
    unsafe_name = any(paper in ('.', '..') or Path(paper).name != paper for paper in args.papers)
    if args.out.resolve() == args.baseline.resolve() or unsafe_name:
        parser.error('Use a separate output directory and simple paper names')
    key = os.environ.get('OPENROUTER_API_KEY') or key_from_file(args.key_file)
    client = Requests(key, args.workers)
    with ThreadPoolExecutor(max_workers=min(len(args.papers), 4)) as pool:
        jobs = {pool.submit(run_paper, client, args.workers, args.baseline / paper, args.out / paper,
                            args.vision_model, args.text_model): paper for paper in args.papers}
        for job in as_completed(jobs):
            print(jobs[job], job.result(), flush=True)


if __name__ == '__main__':
    main()
