import copy
import json
from pathlib import Path
import tempfile
import unittest

from paper_pipeline.score_inventory import file_hash, score, score_files


class InventoryScoringTests(unittest.TestCase):
    def setUp(self):
        self.gold = {'paper_id': 'p', 'coverage_complete': True,
                     'annotation_status': 'human_reviewed', 'pdf_sha256': 'pdf-v1',
                     'experiments': [{'id': 'G1'}, {'id': 'G2'}]}
        self.pred = {'experiments': [{'experiment_id': 'E1'}, {'experiment_id': 'E2'}, {'experiment_id': 'E3'}]}
        self.alignment = {'paper_id': 'p', 'review_status': 'human_reviewed',
                          'decisions': [
                              {'prediction_id': 'E1', 'gold_id': 'G1', 'reason': 'same design'},
                              {'prediction_id': 'E2', 'gold_id': 'G2', 'reason': 'same design'},
                              {'prediction_id': 'E3', 'gold_id': None, 'reason': 'duplicate G1'}],
                          'missed_gold': []}

    def test_duplicate_costs_precision(self):
        result = score(self.gold, self.pred, self.alignment)
        self.assertEqual((result['tp'], result['fp'], result['fn']), (2, 1, 0))
        self.assertAlmostEqual(result['precision'], 2 / 3)
        self.assertEqual(result['recall'], 1)
        self.assertAlmostEqual(result['f1'], .8)

    def test_merged_prediction_cannot_recover_two_experiments(self):
        pred = {'experiments': [{'experiment_id': 'E1'}]}
        alignment = copy.deepcopy(self.alignment)
        alignment['decisions'] = alignment['decisions'][:1]
        alignment['missed_gold'] = [{'gold_id': 'G2', 'reason': 'merged into E1 without separate item'}]
        result = score(self.gold, pred, alignment)
        self.assertEqual((result['tp'], result['fp'], result['fn']), (1, 0, 1))
        self.assertAlmostEqual(result['f1'], 2 / 3)

    def test_failed_or_empty_inventory_preserves_misses(self):
        alignment = copy.deepcopy(self.alignment)
        alignment['decisions'] = []
        alignment['missed_gold'] = [{'gold_id': g, 'reason': 'failed inventory'} for g in ['G1', 'G2']]
        result = score(self.gold, {'experiments': []}, alignment)
        self.assertIsNone(result['precision'])
        self.assertEqual((result['recall'], result['f1'], result['fn']), (0, 0, 2))

    def test_incomplete_gold_and_unreviewed_gold_are_not_official_scores(self):
        gold = copy.deepcopy(self.gold)
        gold['coverage_complete'] = False
        with self.assertRaises(ValueError):
            score(gold, self.pred, self.alignment, allow_draft=True)
        gold['coverage_complete'] = True
        gold['annotation_status'] = 'assistant_draft'
        with self.assertRaises(ValueError):
            score(gold, self.pred, self.alignment)
        self.assertEqual(score(gold, self.pred, self.alignment, allow_draft=True)['status'], 'development_draft')

    def test_bad_alignments_are_rejected(self):
        for mutation in ['duplicate_gold', 'unknown_gold', 'omitted_prediction', 'duplicate_prediction', 'missing_reason', 'unexplained_miss']:
            alignment = copy.deepcopy(self.alignment)
            if mutation == 'duplicate_gold':
                alignment['decisions'][2]['gold_id'] = 'G1'
            elif mutation == 'unknown_gold':
                alignment['decisions'][2]['gold_id'] = 'G9'
            elif mutation == 'omitted_prediction':
                alignment['decisions'].pop()
            elif mutation == 'duplicate_prediction':
                alignment['decisions'][2]['prediction_id'] = 'E1'
            elif mutation == 'missing_reason':
                alignment['decisions'][0]['reason'] = ''
            else:
                alignment['decisions'][1]['gold_id'] = None
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                score(self.gold, self.pred, alignment)

    def test_hash_binding_rejects_different_run_or_pdf(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            paths = [root / name for name in ['gold.json', 'pred.json', 'align.json', 'manifest.json']]
            g, p, a, m = paths
            g.write_text(json.dumps(self.gold))
            p.write_text(json.dumps(self.pred))
            m.write_text(json.dumps({'pdf_sha256': 'pdf-v1'}))
            alignment = dict(self.alignment, reference_sha256=file_hash(g),
                             prediction_sha256=file_hash(p), pdf_sha256='pdf-v1')
            a.write_text(json.dumps(alignment))
            self.assertEqual(score_files(*paths)['tp'], 2)
            m.write_text(json.dumps({'pdf_sha256': 'pdf-v2'}))
            with self.assertRaises(ValueError):
                score_files(*paths)
            m.write_text(json.dumps({'pdf_sha256': 'pdf-v1'}))
            p.write_text(json.dumps(self.pred) + '\n')
            with self.assertRaises(ValueError):
                score_files(*paths)


if __name__ == '__main__':
    unittest.main()
