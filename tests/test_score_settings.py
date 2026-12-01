import unittest

from paper_pipeline.score_settings import aggregate, atomize, compare


class SettingsScoringTests(unittest.TestCase):
    def setUp(self):
        self.gold = {'id': 'S1', 'name': 'learning rate', 'value': '5e-5', 'unit': '',
                     'applies_to': 'CALM', 'evidence': [{'pdf_page': 3, 'source_ids': ['p003_b001']}]}
        self.prediction = {'name': 'LR', 'value': '5 × 10⁻⁵', 'unit': '', 'applies_to': 'calm',
                           'evidence_ids': ['p003_b001']}
        self.pages = {'p003_b001': 3, 'p003_b002': 3, 'p004_b001': 4}

    def test_wrong_value_condition_or_block_does_not_receive_credit(self):
        for change in ({'value': '5e-4'}, {'applies_to': 'ASE'}, {'evidence_ids': ['p003_b002']}):
            with self.subTest(change=change):
                result = compare([self.gold], [{**self.prediction, **change}], self.pages)
                self.assertEqual(aggregate([result]), {'tp': 0, 'fp': 1, 'fn': 1,
                                                      'precision': 0, 'recall': 0, 'f1': 0})

    def test_one_to_one_credit_for_equivalent_values(self):
        result = compare([self.gold], [self.prediction, self.prediction], self.pages)
        self.assertEqual(aggregate([result]), {'tp': 1, 'fp': 1, 'fn': 0,
                                              'precision': .5, 'recall': 1, 'f1': 2/3})

    def test_layer_order_matters_unless_values_are_an_unordered_sweep(self):
        gold = {**self.gold, 'name': 'hidden sizes', 'value': '[256,128,64]'}
        pred = {**self.prediction, 'name': 'hidden sizes', 'value': '[64,128,256]'}
        self.assertEqual(compare([gold], [pred], self.pages)['matched'], [])
        self.assertEqual(len(compare([{**gold, 'unordered': True}], [pred], self.pages)['matched']), 1)

    def test_explicit_equivalent_units(self):
        gold = {**self.gold, 'name': 'warmup time', 'value': '1', 'unit': 'min'}
        pred = {**self.prediction, 'name': 'warmup time', 'value': '60', 'unit': 'seconds'}
        self.assertEqual(len(compare([gold], [pred], self.pages)['matched']), 1)

    def test_explicit_equivalent_label(self):
        gold = {**self.gold, 'name': 'activation', 'value': 'ReLU',
                'equivalents': [{'value': 'rectified linear unit', 'unit': ''}]}
        pred = {**self.prediction, 'name': 'activation', 'value': 'rectified linear unit'}
        self.assertEqual(len(compare([gold], [pred], self.pages)['matched']), 1)

    def test_grouped_values_require_every_condition_to_be_explicit(self):
        gold = [{**self.gold, 'id': c, 'applies_to': c, 'value': v}
                for c, v in [('Goal', '5e-5'), ('Button', '1e-4')]]
        grouped = {**self.prediction, 'value': 'Goal 5e-5; Button: 1e-4', 'applies_to': 'shared'}
        self.assertEqual(len(compare(gold, atomize(grouped, gold), self.pages)['matched']), 2)
        ambiguous = {**grouped, 'value': '5e-5; Button: 1e-4'}
        self.assertEqual(atomize(ambiguous, gold), [ambiguous])

    def test_duration_pair_is_split_without_swapping_bounds(self):
        pred = {**self.prediction, 'name': 'τmax, τmin', 'value': '30, 2', 'unit': 's'}
        values = [(s['name'], s['value']) for s in atomize(pred, [])]
        self.assertEqual(values, [('maximum action duration', '30'), ('minimum action duration', '2')])
