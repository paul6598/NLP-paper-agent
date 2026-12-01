"""Score source-bound, explicitly reported reproduction settings as a set."""
import argparse
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path
import re
import unicodedata

from .pipeline import dump
from .score_inventory import file_hash, score_files

USABLE = {'finished', 'recheck_budget_exhausted', 'invalid_tool_request', 'no_new_evidence',
          'recheck_failed'}
SCHEMA = 'reported-settings-v1'
NUMBER = r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?'
SUPERSCRIPTS = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻', '0123456789+-')
UNIT_ALIASES = {'': '', 'dimensionless': '', 'unitless': '', 'none': '', 'percent': '%',
                'percentage': '%', 'seconds': 's', 'second': 's', 'sec': 's',
                'minutes': 'min', 'minute': 'min', 'meters': 'm', 'meter': 'm',
                'degrees': 'deg', 'degree': 'deg', '°': 'deg', 'degrees celsius': '°c',
                'steps': 'step', 'epochs': 'epoch', 'frames': 'frame', 'runs': 'run',
                'seeds': 'seed', 'hours': 'h', 'hour': 'h', 'samples': 'sample',
                'tokens': 'token', 'gpus': 'gpu', 'transitions': 'transition', 'entries': 'entry',
                'years': 'year', '년': 'year', 'episodes': 'episode'}
SHARED = {'all', 'all conditions', 'shared', 'common', 'both', 'all variants', 'all methods'}
NAME_ALIASES = (
    ('learning rate', 'lr', 'step size', '학습률', '학습률 LR'),
    ('discount factor', 'gamma', 'discounting factor', 'γ', 'discount γ', '할인 인자 γ', '할인율'),
    ('gae lambda', 'gae λ', 'lambda for gae'),
    ('ppo clip', 'ppo clip range', 'ppo clipping parameter', 'clip ratio', 'clipping epsilon'),
    ('entropy coefficient', 'ent coef', 'entropy coef', 'entropy bonus coefficient'),
    ('value function coefficient', 'vf coef', 'value loss coefficient', 'critic loss coefficient'),
    ('batch size', '배치 크기', 'mini-batch size', 'minibatch size'),
    ('optimizer', '최적화기', 'optimization algorithm'),
    ('training steps', 'train steps', '훈련 스텝'),
    ('warmup steps', 'warmup', 'warm-up steps'),
    ('steps per processor', 'steps / proc', 'steps per process', 'steps per proc'),
    ('polyak coefficient', 'polyak τ', 'polyak averaging coefficient', 'target update coefficient'),
    ('maximum skip', 'maximum skip J', 'max skip', 'max skip length'),
    ('replay capacity', 'replay size', 'replay buffer size', 'replay buffer capacity'),
    ('skip replay capacity', 'skip replay size', 'skip replay buffer size', 'skip replay buffer capacity'),
    ('maximum action duration', 'τmax', 'max action duration'),
    ('minimum action duration', 'τmin', 'min action duration'),
    ('fixed action duration', 'fixed τ', 'action duration'),
    ('dropout', 'dropout rate', 'dropout rate p_drop', 'p_drop', 'pdrop'),
    ('length penalty', 'length penalty α'),
    ('checkpoints averaged', 'checkpoint averaging count', 'number of averaged checkpoints'),
    ('checkpoint interval', 'checkpoint write interval'),
    ('maximum output length', 'maximum output length during inference', 'max output length'),
    ('GPU count', 'number of GPUs'),
    ('GPU model', 'GPU type'),
    ('reference motions', 'reference motions per model', 'number of reference motions'),
    ('number of seeds', 'random seeds', 'seed count', 'seeds'),
    ('number of workers', 'rollout workers', 'workers'),
    ('hidden dimension', 'hidden size'),
    ('attention heads', 'number of attention heads', 'number of heads', 'heads', 'h'),
    ('model dimension', 'd_model', 'model width'),
    ('feedforward dimension', 'd_ff', 'ffn dimension', 'ffn width'),
    ('key dimension', 'd_k', 'key width'),
    ('value dimension', 'd_v', 'value width'),
    ('label smoothing', 'label smoothing epsilon', 'epsilon ls', 'ε_ls'),
)


def label(text):
    return ' '.join(re.findall(r'[^\W_]+', unicodedata.normalize('NFKC', text).casefold()))


NAMES = {label(alias): label(group[0]) for group in NAME_ALIASES for alias in group}


def name(text):
    key = label(text)
    return NAMES.get(key, key)


def condition(text):
    key = label(text)
    return 'shared' if key in SHARED else key


def unit(text):
    key = text.strip().casefold()
    return UNIT_ALIASES.get(key, key)


def value(text):
    text = re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+', lambda m: '^' + m[0].translate(SUPERSCRIPTS), text)
    text = unicodedata.normalize('NFKC', text).casefold().replace('−', '-')
    if re.fullmatch(r'[+-]?\d{1,3}(?:,\d{3})+(?:\.\d+)?', text):
        text = text.replace(',', '')
    text = re.sub(r'\s*[×x*]\s*10\s*\^?\s*\{?\s*([+-]?\d+)\s*\}?', r'e\1', text)
    text = re.sub(r'(?<![\w.])10\s*\^\s*\{?\s*([+-]?\d+)\s*\}?', r'1e\1', text)
    text = re.sub(r'(?<=\d)\s*e\s*([+-]?)\s*(?=\d)', r'e\1', text)
    text = re.sub(r'\s*±\s*', ' ± ', text.strip())
    text = re.sub(rf'^last\s+({NUMBER})\s+checkpoints?$', r'\1', text)
    if re.fullmatch(NUMBER, text):
        return Decimal(text)
    suffix = re.fullmatch(fr'({NUMBER})\s*(k|m|b|billion|million|thousand)', text)
    if suffix:
        powers = {'k': 3, 'thousand': 3, 'm': 6, 'million': 6, 'b': 9, 'billion': 9}
        return Decimal(suffix[1]).scaleb(powers[suffix[2]])
    interval = re.fullmatch(fr'({NUMBER})\s*(?:to|→|–|\.\.)\s*({NUMBER})(.*)', text)
    if interval:
        return Decimal(interval[1]), Decimal(interval[2]), label(interval[3])
    fields = re.split(r'[,;/]\s*|\s+and\s+', text.strip('[]{}()'))
    if len(fields) > 1 and all(re.fullmatch(NUMBER, x.strip()) for x in fields):
        return tuple(Decimal(x.strip()) for x in fields)
    return ' '.join(re.findall(r'\w+|[+%±<>=./-]', text))


def quantity(record):
    raw_unit = unit(record['unit'])
    literal = record['value'].strip()
    if not raw_unit:
        with_unit = re.fullmatch(fr'({NUMBER})\s+(minutes?|seconds?|hours?|epochs?|steps?|frames?|seeds?)',
                                 literal.casefold())
        if with_unit:
            literal, raw_unit = with_unit[1], unit(with_unit[2])
    if raw_unit == '%':
        raw = value(literal.removesuffix('%').strip())
    else:
        raw = value(literal)
    if name(record['name']) in {'replay capacity', 'skip replay capacity'} and raw_unit in {'entry', 'transition'}:
        raw_unit = ''
    if name(record['name']) == 'gpu count' and raw_unit == 'gpu':
        raw_unit = ''
    conversions = {'%': ('.01', ''), 'ms': ('.001', 's'), 'min': ('60', 's'),
                   'h': ('3600', 's'), 'km': ('1000', 'm')}
    if isinstance(raw, Decimal) and raw_unit in conversions:
        factor, raw_unit = conversions[raw_unit]
        raw *= Decimal(factor)
    return raw, raw_unit


def source_pages(item, manifest):
    """Read only source IDs and visual crops supplied for this analysis."""
    pages = {b['source_id']: page['page'] for page in manifest['pages']
             if page['page'] in item['text_coverage_pages'] for b in page['blocks']}
    for image_id in item['image_ids']:
        if match := re.fullmatch(r'image:page_(\d+)', image_id):
            pages[image_id] = int(match[1])
    for entry in item['tool_history']:
        result = entry.get('result', {})
        if result.get('image_id') in item['image_ids']:
            pages[result['image_id']] = result['page']
    return pages


def evidence_matches(prediction, reference, pages):
    for source_id in prediction['evidence_ids']:
        for loc in reference['evidence']:
            if pages.get(source_id) != loc['pdf_page']:
                continue
            if not loc.get('source_ids') or source_id.startswith('image:') or source_id in loc['source_ids']:
                return True
    return False


def matches(prediction, reference, pages):
    if name(prediction['name']) not in {name(n) for n in [reference['name'], *reference.get('aliases', [])]}:
        return False
    if condition(prediction['applies_to']) not in {
            condition(n) for n in [reference['applies_to'], *reference.get('condition_aliases', [])]}:
        return False
    choices = [reference, *({**reference, **alt} for alt in reference.get('equivalents', []))]
    def normalized(row):
        amount, units = quantity(row)
        if reference.get('unordered') and isinstance(amount, tuple) and all(isinstance(x, Decimal) for x in amount):
            amount = tuple(sorted(amount))
        return amount, units
    return normalized(prediction) in [normalized(choice) for choice in choices] and evidence_matches(
        prediction, reference, pages)


def atomize(prediction, expected):
    """Split only explicit, unambiguous label–value pairs and declared bounds."""
    if label(prediction['name']) in {'τmax τmin', 'maximum minimum action duration'}:
        literal = prediction['value'].strip()
        if re.fullmatch(fr'{NUMBER}\s*\[fixed\]', literal, flags=re.I):
            return [{**prediction, 'name': 'fixed action duration', 'value': literal.split('[')[0].strip()}]
        values = [v.strip() for v in literal.split(',')]
        if len(values) == 2 and all(re.fullmatch(NUMBER, v) for v in values):
            return [{**prediction, 'name': n, 'value': v}
                    for n, v in zip(('maximum action duration', 'minimum action duration'), values)]
    fields = re.split(r'\s*;\s*|\n+', prediction['value'].strip())
    if len(fields) < 2:
        return [prediction]
    scoped = {}
    outer = prediction['applies_to']
    for item in expected:
        if name(prediction['name']) not in {name(n) for n in [item['name'], *item.get('aliases', [])]}:
            continue
        for scope in [item['applies_to'], *item.get('condition_aliases', [])]:
            words = scope.split()
            if condition(outer) not in {'shared', ''}:
                tail = outer.split()
                if condition(' '.join(words[-len(tail):])) != condition(outer):
                    continue
                words = words[:-len(tail)]
            if words and condition(scope) != 'shared':
                scoped[' '.join(words)] = scope
    split = []
    for field in fields:
        candidates = [(scope, match[1].strip()) for prefix, scope in scoped.items()
                      if (match := re.fullmatch(re.escape(prefix) + r'(?:\s*[:=]\s*|\s+)(.+)',
                                               field, flags=re.I))]
        if len(candidates) != 1:
            return [prediction]
        scope, literal = candidates[0]
        split.append({**prediction, 'value': literal, 'applies_to': scope})
    return split


def compare(expected, reported, pages):
    # Each answer and prediction can get credit once. An augmenting path avoids
    # assigning a flexible alias to an answer that another prediction alone fits.
    eligible = [[idx for idx, row in enumerate(expected) if matches(pred, row, pages)] for pred in reported]
    matched = {}

    def assign(pred_index, visited):
        for idx in eligible[pred_index]:
            if idx in visited:
                continue
            visited.add(idx)
            if idx not in matched or assign(matched[idx], visited):
                matched[idx] = pred_index
                return True
        return False

    for idx in range(len(reported)):
        assign(idx, set())
    used = set(matched.values())
    return {
        'matched': [{'setting_id': expected[idx]['id'], 'prediction': reported[match]}
                    for idx, match in sorted(matched.items())],
        'false_positive_settings': [pred for idx, pred in enumerate(reported) if idx not in used],
        'false_negative_setting_ids': [row['id'] for idx, row in enumerate(expected) if idx not in matched],
    }


def metrics(tp, fp, fn):
    return {'tp': tp, 'fp': fp, 'fn': fn,
            'precision': tp / (tp + fp) if tp + fp else None,
            'recall': tp / (tp + fn) if tp + fn else None,
            'f1': 2 * tp / (2 * tp + fp + fn) if tp + fp + fn else None}


def aggregate(rows):
    return metrics(sum(len(row['matched']) for row in rows),
                   sum(len(row['false_positive_settings']) for row in rows),
                   sum(len(row['false_negative_setting_ids']) for row in rows))


def score(card, aligned, items, manifest):
    reference = card['settings_reference']
    if reference['schema_version'] != SCHEMA or reference['coverage_complete'] is not True:
        raise ValueError('Settings reference does not declare complete coverage of its scope')
    pairs = {m['gold_id']: m['prediction_id'] for m in aligned['matches']}
    rows = []
    for exp in card['experiments']:
        gid = exp['id']
        pid = pairs.get(gid)
        rows.append(score_experiment(reference, items.get(pid), manifest, gid, pid))
    for pid in aligned['false_positive_ids']:
        rows.append(score_experiment(reference, items.get(pid), manifest, None, pid))
    present = [row for row in rows if row['gold_id'] in pairs]
    return {'scope': SCHEMA, 'annotation_status': card['annotation_status'],
            'end_to_end': aggregate(rows), 'matched_experiments': aggregate(present), 'rows': rows}


def score_experiment(reference, item, manifest, gid, pid, *, normalize_grouped=True):
    expected = [row for row in reference['settings'] if gid in row['experiment_ids']]
    reported = (item.get('analysis') or {}).get('settings', []) if item and item['status'] in USABLE else []
    pages = source_pages(item, manifest) if reported else {}
    if normalize_grouped:
        reported = [setting for pred in reported for setting in atomize(pred, expected)]
    return {'gold_id': gid, 'prediction_id': pid,
            'status': item['status'] if item else 'missing_analysis',
            **compare(expected, reported, pages)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('run', 'reference', 'scorecard', 'alignment', 'out'):
        parser.add_argument('--' + arg, type=Path, required=True)
    parser.add_argument('--allow-draft', action='store_true')
    args = parser.parse_args()
    manifest_path = args.run / 'document' / 'manifest.json'
    read = lambda path: json.loads(path.read_text())
    aligned = score_files(args.reference, args.run / 'inventory.json', args.alignment,
                          manifest_path, allow_draft=args.allow_draft)
    card = read(args.scorecard)
    if (card['paper_id'] != aligned['paper_id'] or card['inventory_sha256'] != aligned['reference_sha256']
            or card['pdf_sha256'] != aligned['pdf_sha256']):
        parser.error('Scorecard belongs to a different paper or reference version')
    if card['annotation_status'] != 'human_reviewed' and not args.allow_draft:
        parser.error('Use --allow-draft to score with an unreviewed scorecard')
    items = {path.stem: read(path) for path in (args.run / 'experiments').glob('E*.json')}
    result = score(card, aligned, items, read(manifest_path))
    result.update(paper_id=card['paper_id'], scorecard_sha256=file_hash(args.scorecard), discovery=aligned)
    dump(args.out, result)
    print(card['paper_id'], result['end_to_end'])


if __name__ == '__main__':
    main()
