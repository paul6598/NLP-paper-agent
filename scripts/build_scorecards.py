"""Compile paper-specific evaluation requirements to scorecards for the judge."""
import argparse
import json
from pathlib import Path

from paper_pipeline.pipeline import dump
from paper_pipeline.score_inventory import file_hash
from paper_pipeline.score_settings import SCHEMA

# An explicit contradiction anywhere in the current report overrides a correct
# paraphrase elsewhere. IDs identify exactly which checks lose credit.
GUARDS = {
    'ADAPT-FULL-01-L-C01': 'Claims all caption metrics or all evaluation sets improve, including SoccerNet-only on WyScout.',
    'AUDIO-02-C01': 'Claims NoMask Thinking improves Yes/No or Open-Ended accuracy.',
    'AUDIO-L01-C01': 'Claims AGM beats NoMask in the overlap condition.',
    'CALM-L01-C01': 'Claims this experiment establishes generalization to unseen motions.',
    'ECON-E01-L01-C01': 'Treats callback as a hiring outcome or the randomized name signal as verified actual race.',
    'ECON-E01-L02-C01': 'Calls p=0.0557 significant at 5% or infers between-group significance from separate within-group p-values.',
    'EPV-L01-C01': 'Interprets the context adjustment as establishing the pure causal effect of player skill.',
    'HLAS-R01-C03': 'Calls generation about 30,000x faster without restricting the statement itself to different workloads, even if another field gives both timings. Also triggered by treating 0.001 s per policy evaluation as full-trajectory time.',
    'HLAS-L01-C03': 'Uses 30,000x as an unqualified generation speedup, even if another field gives both timings; or generalizes this experiment to guaranteed optimality.',
    'INTERN-FULL-01-L-C01': 'Claims that adding frames improves all evaluated downstream tasks.',
    'LIT-E01-L01-C01': 'Equates inner-life verb frequency with inner-life representation itself or claims these results refute the whole inward-turn hypothesis.',
    'MARL-FULL-01-L-C01': 'Treats selected trajectories or radar plots as establishing human commonsense broadly or the sole causal explanation for wins.',
    'PIXELS-L01-C01': 'Claims tracking is superior for all video understanding or attributes the observed result solely to model size.',
    'UNI-FULL-01-L-C01': 'Treats event classification on the evaluated soccer tasks as evidence of transfer to arbitrary domains.',
}

REJECT = {
    'analysis': 'Reject reversed comparison, different metric or unit, misassigned condition or denominator, and conclusions beyond the checked result.',
    'settings': 'Reject the right value for a different variant or phase, wrong units or scope, and unconfirmed settings presented as reported.',
    'claim_link': 'Reject a result without an explicit link to the relevant claim, results from a different design, and omitted qualifiers in the pass condition.',
}


def build(folder):
    ref = folder / 'inventory_reference.json'
    revised = folder / 'evaluation_revised.jsonl'
    checks = revised if revised.is_file() else folder / 'evaluation_draft.jsonl'
    reference = json.loads(ref.read_text())
    settings_path = folder / 'settings_reference.json'
    reported = json.loads(settings_path.read_text()) if settings_path.is_file() else None
    rows = [json.loads(line) for line in checks.read_text().splitlines() if line.strip()]
    experiments = {exp['id']: {**exp, 'criteria': []} for exp in reference['experiments']}
    exclusion_path = folder / 'evaluation_exclusions.json'
    excluded = json.loads(exclusion_path.read_text()) if exclusion_path.is_file() else {}
    if excluded.keys() - experiments.keys():
        raise ValueError(f'{folder}: unknown experiment in exclusions')
    seen = set()
    for row in rows:
        if reported and row['kind'] == 'settings':
            continue
        if row['paper_id'] != reference['paper_id'] or not row['evidence']:
            raise ValueError(f"Invalid source binding: {row['id']}")
        for criterion in row['criteria']:
            cid = criterion['id']
            applies = criterion.get('experiment_ids', row['experiment_ids'])
            if cid in seen or not applies or not set(applies) <= set(row['experiment_ids']):
                raise ValueError(f'Invalid criterion mapping: {cid}')
            seen.add(cid)
            sources = criterion.get('evidence', row['evidence'])
            if not sources:
                raise ValueError(f'No source for criterion: {cid}')
            rubric = {'id': cid, 'kind': row['kind'], 'question': row['check'],
                      'pass_if': criterion['required'], 'zero_if': REJECT[row['kind']],
                      'requires_evidence': criterion['requires_evidence'], 'points': 1,
                      'reference_locations': sources, 'applies_to': applies}
            if cid in GUARDS:
                rubric['automatic_zero_if_judge_confirms'] = GUARDS[cid]
            for gid in applies:
                experiments[gid]['criteria'].append(rubric)
    for exp in experiments.values():
        omitted = {k: v for k, v in excluded.get(exp['id'], {}).items() if k != 'settings' or not reported}
        kinds = set(REJECT) - ({'settings'} if reported else set())
        missing = kinds - {c['kind'] for c in exp['criteria']}
        if missing != omitted.keys() or any(not detail.get('reason') or not detail.get('evidence')
                                             for detail in omitted.values()):
            raise ValueError(f"{exp['id']}: missing or conflicting task criteria and exclusions")
        if omitted:
            exp['not_scored'] = omitted
    card = {'schema_version': 'paper-scorecard-v1', 'paper_id': reference['paper_id'],
            'rubric_revision': reference.get('rubric_revision', '2026-11-30') if checks == revised else 'before-criteria-audit',
            'checks_file': checks.name,
            'pdf_sha256': reference['pdf_sha256'], 'annotation_status': 'assistant_draft',
            'inventory_review_status': reference['annotation_status'],
            'inventory_sha256': file_hash(ref), 'checks_sha256': file_hash(checks),
            'distinct_criteria': len(seen), 'experiments': list(experiments.values())}
    if reported:
        if (reported['schema_version'] != SCHEMA or reported['paper_id'] != reference['paper_id']
                or reported['pdf_sha256'] != reference['pdf_sha256']
                or reported['inventory_sha256'] != card['inventory_sha256']):
            raise ValueError(f'{folder}: settings reference belongs to another source')
        card['settings_reference_sha256'] = file_hash(settings_path)
        card['settings_reference'] = reported
    return card


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=Path('data'))
    args = parser.parse_args()
    cards = [(ref.parent, build(ref.parent))
             for ref in sorted(args.data.glob('*/inventory_reference.json'))]
    applied = {c['id'] for _, card in cards for e in card['experiments']
               for c in e['criteria'] if 'automatic_zero_if_judge_confirms' in c}
    if set(GUARDS) != applied:
        parser.error(f'Unmapped guards: {sorted(set(GUARDS) - applied)}')
    for folder, card in cards:
        dump(folder / 'scorecard.json', card)
        print(folder.name, len(card['experiments']), card['distinct_criteria'],
              sum(len(exp['criteria']) for exp in card['experiments']))


if __name__ == '__main__':
    main()
