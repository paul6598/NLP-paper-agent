"""Choose a bounded evidence check and apply only source-backed corrections."""
import re
from statistics import mean

import pymupdf


VISUAL = re.compile(r'\b(table|fig(?:ure)?\.?)\s+([a-z]?\d+[a-z]?|[ivxlcdm]+)(?![A-Za-z0-9])', re.I)
SETUP = re.compile(r'hyperparam|optimizer|learning rate|batch size|training settings|재현|하이퍼파라미터|학습률|배치|설정', re.I)
AMBIGUITY = re.compile(r'ambig|misread|mismatch|alignment|conflict|column headers|unclear'
                       r'|전사 오류|정렬|불일치|오독|열 헤더|열 제목|모호|혼동', re.I)
NUMBER = re.compile(r'(?<!\d)(?:\d+(?:\.\d+)?|(?<!\.)\.\d+)(?!\d)')


def visual_labels(text):
    return {('table' if kind.lower() == 'table' else 'figure', number.lower())
            for kind, number in VISUAL.findall(text)}


def caption_label(block):
    match = VISUAL.match(block['text'].strip())
    return visual_labels(match.group()) if match else set()


def table_crop(page, labels):
    """Use a named caption and the contiguous rows beneath it when separable."""
    blocks = [b for b in page['blocks'] if 'bbox' in b]
    captions = [b for b in blocks if caption_label(b) & labels]
    if len(captions) != 1:
        return None
    caption = captions[0]
    width, height = page['width'], page['height']
    left, top, right, bottom = caption['bbox']
    padding = height * .01
    rows = []
    for b in sorted(blocks, key=lambda b: b['bbox'][1]):
        x0, y0, x1, y1 = b['bbox']
        if b is caption or y0 < caption['bbox'][3] - padding or x0 < left - 2 * padding or x1 > right + 2 * padding:
            continue
        if y0 - bottom > 2 * padding or y1 - top > height * .48 or VISUAL.match(b['text'].strip()):
            break
        rows.append(b)
        bottom = max(bottom, y1)
    if not rows or not any(re.search(r'\d', b['text']) for b in rows):
        return None
    left = min(left, *(b['bbox'][0] for b in rows))
    right = max(right, *(b['bbox'][2] for b in rows))
    return [max(0, int(1000 * (left - padding) / width)), max(0, int(1000 * (top - padding) / height)),
            min(1000, round(1000 * (right + padding) / width)), min(1000, round(1000 * (bottom + padding) / height))]


def table_layout(pdf_path, page_number, bbox):
    """Keep text in visually aligned rows and columns instead of PDF stream order."""
    with pymupdf.open(pdf_path) as pdf:
        page = pdf[page_number - 1]
        x0, y0, x1, y1 = bbox
        rect = pymupdf.Rect(x0 * page.rect.width / 1000, y0 * page.rect.height / 1000,
                            x1 * page.rect.width / 1000, y1 * page.rect.height / 1000)
        words = page.get_text('words', clip=rect)
    if not words:
        return ''
    scale = mean((word[2] - word[0]) / len(word[4]) for word in words)
    if not scale:
        return ''
    lines = []
    for word in sorted(words, key=lambda w: (w[3], w[0])):
        if not lines or abs(word[3] - lines[-1][0][3]) > 2.5:
            lines.append([])
        lines[-1].append(word)
    rows = []
    for line in lines:
        row = ''
        for word in sorted(line, key=lambda w: w[0]):
            column = round((word[0] - rect.x0) / scale)
            row += ' ' * max(column - len(row), 1) + word[4]
        rows.append(row.rstrip())
    return '\n'.join(rows)


def choose_target(exp, action, manifest, pages_seen, images, *, missing_results=False):
    pages = action['pages']
    if any(page < 1 or page > manifest['page_count'] for page in pages):
        return None
    text = f"{action['query']}\n{action['reason']}"
    labels = visual_labels(action['query']) or visual_labels(action['reason'])
    outcome_pages = {p for e in exp['result_evidence'] if e['role'] == 'outcome' for p in e['pages']}
    anchored = bool(labels & {label for e in exp['result_evidence'] if e['role'] == 'outcome'
                              for label in visual_labels(e['label'])})
    result = missing_results or not SETUP.search(action['query'] or action['reason'])
    action = dict(action)
    # A broad or redundant request for a named table can still yield a useful crop.
    tables = {label for label in labels if label[0] == 'table'}
    bbox = action['bbox']
    precise_zoom = (action['tool'] == 'zoom' and len(pages) == 1 and len(bbox) == 4
                    and 0 <= bbox[0] < bbox[2] <= 1000 and 0 <= bbox[1] < bbox[3] <= 1000
                    and (bbox[2] - bbox[0]) * (bbox[3] - bbox[1]) < 800_000)
    if tables and result and action['tool'] in {'read_pages', 'zoom'}:
        candidate_pages = sorted(set(pages) | outcome_pages) if anchored else pages
        if not any(caption_label(b) & tables for p in candidate_pages for b in manifest['pages'][p-1]['blocks']):
            matching = [p['page'] for p in manifest['pages'] if any(caption_label(b) & tables for b in p['blocks'])]
            if len(matching) == 1:
                candidate_pages = matching
                if action['tool'] == 'read_pages':
                    pages = matching
        crops = [(page, table_crop(manifest['pages'][page - 1], tables)) for page in candidate_pages]
        crops = [(p, box) for p, box in crops if box]
        if len(crops) == 1:
            page, bbox = crops[0]
            action.update(tool='zoom', pages=[page], bbox=bbox)
            precise_zoom = True
    if action['tool'] == 'zoom' and not precise_zoom:
        return None
    if action['tool'] == 'read_pages':
        action['pages'] = [p for p in pages if p not in pages_seen or f'image:page_{p:03d}' not in images]
        if not action['pages']:
            return None
    linked = anchored or (not labels and bool(set(action['pages']) & outcome_pages))
    if result and linked and precise_zoom and AMBIGUITY.search(text):
        priority = 0
    elif result and linked and (tables or missing_results):
        priority = 1
    elif result and linked:
        priority = 2
    elif not result and action['tool'] == 'search_paper':
        priority = 3
    else:
        priority = 4
    return {'action': action, 'scope': 'result' if result else 'settings', 'priority': priority,
            'visual_labels': sorted(labels)}


def editable_fields(analysis, scope, on_target, labels):
    """Bind patch paths to existing values and preserve unrelated rows."""
    if scope == 'settings':
        groups = {'settings': ('name', 'value', 'unit', 'applies_to')}
        fields = {}
    else:
        groups = {'metric_results': ('metric', 'result'), 'claim_links': ('claim', 'result', 'interpretation'),
                  'findings': ('observation', 'interpretation')}
        fields = {name: (analysis, name) for name in ('summary', 'key_results')}
    for group, keys in groups.items():
        for index, row in enumerate(analysis[group]):
            if any(on_target(ref) for ref in row['evidence_ids']) or any(visual_labels(row[k]) & labels for k in keys):
                for key in keys:
                    fields[f'{group}[{index}].{key}'] = (row, key)
    return fields


def apply_focused_edits(analysis, fields, patch, allowed, fresh, additions_key, *, figure_text=None):
    """Modify the caller's private copy. Reject the whole patch on an invalid edit."""
    def checked_sources(refs):
        if not set(refs) <= allowed or not set(refs) & fresh:
            raise ValueError('Correction must cite newly supplied evidence')

    def check_figure_numbers(before, after):
        if figure_text is not None:
            explicit = set(NUMBER.findall(before)) | set(NUMBER.findall(figure_text))
            if set(NUMBER.findall(after)) - explicit:
                raise ValueError('Figure correction introduces a number absent from the supplied labels or text')

    changed = set()
    for edit in patch['edits']:
        field_id = edit['field']
        if field_id not in fields or field_id in changed:
            raise ValueError('Correction targets an unrelated field')
        row, field = fields[field_id]
        after = edit['after']
        if row[field] == after:
            continue
        if not after.strip() or (field == 'metric' and after.count(';') > max(1, row[field].count(';'))):
            raise ValueError('Correction must provide a revised field value')
        checked_sources(edit['evidence_ids'])
        check_figure_numbers(row[field], after)
        row[field] = after
        row['evidence_ids'] = list(dict.fromkeys(row['evidence_ids'] + edit['evidence_ids']))
        changed.add(field_id)

    def signature(row):
        keys = ('name', 'applies_to') if additions_key == 'settings' else ('metric', 'result')
        return tuple(' '.join(row[k].lower().split()) for k in keys)

    existing = {signature(row) for row in analysis[additions_key]}
    for row in patch['additions']:
        checked_sources(row['evidence_ids'])
        check_figure_numbers('', ' '.join(value for value in row.values() if isinstance(value, str)))
        key = signature(row)
        if key in existing:
            raise ValueError('Correction adds an existing result or setting')
        analysis[additions_key].append(row)
        existing.add(key)

    resolved = set()
    for point in patch['resolved']:
        index = point['index']
        if not 0 <= index < len(analysis['unresolved']) or index in resolved:
            raise ValueError('Unknown or duplicate resolved item')
        checked_sources(point['evidence_ids'])
        resolved.add(index)
    if resolved and not (changed or patch['additions']):
        raise ValueError('Resolving an issue requires a source-backed correction')
    analysis['unresolved'] = [x for i, x in enumerate(analysis['unresolved']) if i not in resolved]
    return len(changed)
