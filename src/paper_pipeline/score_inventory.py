"""Score a source-reviewed, one-to-one experiment alignment; no model calls.

This computes metrics from explicit semantic judgments, not title similarity.
The alignment binds the exact reference, prediction, and PDF via SHA-256.
"""
import argparse
import hashlib
import json
from pathlib import Path


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def unique_ids(items, field):
    ids = [item[field] for item in items]
    if any(not isinstance(x, str) or not x for x in ids) or len(ids) != len(set(ids)):
        raise ValueError(f"Empty or duplicate {field}")
    return set(ids)


def score(reference, prediction, alignment, *, allow_draft=False):
    if reference.get('coverage_complete') is not True:
        raise ValueError('Incomplete reference inventory: precision/recall/F1 are not valid')
    if reference['paper_id'] != alignment['paper_id']:
        raise ValueError('Paper ID mismatch')
    draft = (reference.get('annotation_status') != 'human_reviewed'
             or alignment.get('review_status') != 'human_reviewed')
    if draft and not allow_draft:
        raise ValueError('Unreviewed annotations: use --allow-draft for development results only')
    gold = unique_ids(reference['experiments'], 'id')
    predicted = unique_ids(prediction['experiments'], 'experiment_id')
    decisions = alignment['decisions']
    if unique_ids(decisions, 'prediction_id') != predicted:
        raise ValueError('Every prediction needs exactly one reviewed decision')
    matched = set()
    matches, false_positives = [], []
    for decision in decisions:
        if not isinstance(decision.get('reason'), str) or not decision['reason'].strip():
            raise ValueError('Every alignment decision needs a reason')
        target = decision['gold_id']
        if target is None:
            false_positives.append(decision['prediction_id'])
        else:
            if target not in gold:
                raise ValueError(f'Unknown gold experiment: {target}')
            if target in matched:
                raise ValueError('Many-to-one match: count extra predictions as false positives')
            matched.add(target)
            matches.append({'prediction_id': decision['prediction_id'], 'gold_id': target})
    missed = gold - matched
    if unique_ids(alignment['missed_gold'], 'gold_id') != missed:
        raise ValueError('missed_gold must explain every unmatched reference exactly once')
    if any(not isinstance(x.get('reason'), str) or not x['reason'].strip()
           for x in alignment['missed_gold']):
        raise ValueError('Every missed reference needs a reason')
    tp, fp, fn = len(matched), len(false_positives), len(missed)
    # Undefined empty denominators stay null. With positive gold and empty
    # predictions, recall and F1 are zero, so a failed run cannot disappear.
    return {
        'paper_id': reference['paper_id'],
        'status': 'development_draft' if draft else 'reviewed',
        'metric_scope': 'experiment_discovery_one_to_one',
        'tp': tp, 'fp': fp, 'fn': fn,
        'precision': tp / (tp + fp) if tp + fp else None,
        'recall': tp / (tp + fn) if tp + fn else None,
        'f1': 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else None,
        'matches': matches, 'false_positive_ids': false_positives,
        'false_negative_ids': sorted(missed),
        'note': 'Inventory only. Result correctness, settings, claim links, and analysis completion are separate.',
    }


def score_files(reference_path, prediction_path, alignment_path, manifest_path, *, allow_draft=False):
    reference = json.loads(Path(reference_path).read_text())
    prediction = json.loads(Path(prediction_path).read_text())
    alignment = json.loads(Path(alignment_path).read_text())
    manifest = json.loads(Path(manifest_path).read_text())
    hashes = {'reference_sha256': file_hash(reference_path),
              'prediction_sha256': file_hash(prediction_path)}
    for key, value in hashes.items():
        if alignment.get(key) != value:
            raise ValueError(f'{key} mismatch: alignment belongs to different data')
    pdf_hash = reference.get('pdf_sha256')
    if not pdf_hash or manifest.get('pdf_sha256') != pdf_hash or alignment.get('pdf_sha256') != pdf_hash:
        raise ValueError('PDF version mismatch or missing PDF hash')
    result = score(reference, prediction, alignment, allow_draft=allow_draft)
    result.update(hashes)
    result['pdf_sha256'] = pdf_hash
    result['alignment_sha256'] = file_hash(alignment_path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--prediction', type=Path, required=True)
    parser.add_argument('--alignment', type=Path, required=True)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--allow-draft', action='store_true')
    args = parser.parse_args()
    try:
        result = score_files(args.reference, args.prediction, args.alignment, args.manifest,
                             allow_draft=args.allow_draft)
    except (ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ('paper_id', 'status', 'tp', 'fp', 'fn', 'precision', 'recall', 'f1')}))


if __name__ == '__main__':
    main()
