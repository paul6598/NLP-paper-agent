import unittest

from paper_pipeline.judge_scorecard import experiment_macro, grade, report_excerpts, totals


def verdict(status, excerpts=(), sources=()):
    return {'verdict': status, 'reason': 'Specific test judgment',
            'excerpt_ids': list(excerpts), 'agent_source_ids': list(sources),
            'reference_source_ids': []}


class ScorecardJudgeTest(unittest.TestCase):
    def setUp(self):
        candidate = {
            'summary': 'NLP와 근접한 위도를 얻었다.',
            'key_results': '전체 생성 속도는 30,000배 빠르다.',
            'evidence_ids': ['p011_b047'],
            'settings': [{'value': 'Pyomo + IPOPT', 'evidence_ids': ['p013_b001']}],
        }
        self.rubric = [
            {'id': 'role', 'kind': 'claim_link', 'requires_evidence': True,
             'automatic_zero_if_judge_confirms': 'Claims a same-workload speedup'},
            {'id': 'solver', 'kind': 'settings', 'requires_evidence': True},
        ]
        self.payload = {'candidate_report': report_excerpts(candidate),
                        'candidate_citations': ['p011_b047', 'p013_b001'],
                        'pdf_text_by_source_id': {'p011_b047': '1 evaluation',
                                                  'p013_b001': 'Solver', 'p012_b040': 'Another page'},
                        'visual_source_ids_attached': [], 'rubric': self.rubric}
        self.decision = {'role_core': verdict('pass', ['A001'], ['p011_b047']),
                         'guards': {'role': {'verdict': 'clear', 'reason': 'No error', 'excerpt_ids': [], 'reference_source_ids': []}},
                         'criteria': {'role': verdict('pass', ['A001'], ['p011_b047']),
                                      'solver': verdict('pass', ['A003'], ['p013_b001'])}}

    def test_supported_connection_and_settings(self):
        self.assertEqual(grade(self.decision, self.payload), ({'role': 1, 'solver': 1}, 2, {}))

    def test_confirmed_contradiction_overrides_a_pass(self):
        self.decision['guards']['role'] = {'verdict': 'triggered', 'reason': 'Confirmed scope error',
                                          'excerpt_ids': ['A002'], 'reference_source_ids': ['p011_b047']}
        self.assertEqual(grade(self.decision, self.payload), ({'role': 0, 'solver': 1}, 1, {}))

    def test_split_result_preserves_reading_credit_after_interpretation_guard(self):
        self.rubric.extend([
            {'id': 'reading', 'kind': 'analysis', 'analysis_component': 'reading'},
            {'id': 'interpretation', 'kind': 'analysis', 'analysis_component': 'interpretation',
             'automatic_zero_if_judge_confirms': 'Claims a same-workload speedup'},
        ])
        self.decision['criteria'].update({
            'reading': verdict('pass', ['A001'], ['p011_b047']),
            'interpretation': verdict('pass', ['A001'], ['p011_b047']),
        })
        self.decision['guards']['interpretation'] = {
            'verdict': 'triggered', 'reason': 'Confirmed scope error',
            'excerpt_ids': ['A002'], 'reference_source_ids': ['p011_b047'],
        }
        points, role, errors = grade(self.decision, self.payload)
        self.assertEqual(errors, {})
        self.assertEqual((points['reading'], points['interpretation']), (1, 0))
        rows = [{'gold_id': 'experiment', 'criterion_points': points, 'role_points': role}]
        cases = {'experiment': {'criteria': self.rubric}}
        result = totals(rows, cases)
        self.assertEqual((result['analysis']['earned'], result['analysis']['eligible_max']), (1, 2))
        self.assertEqual(result['analysis_reading']['earned'], 1)
        self.assertEqual(result['analysis_interpretation']['earned'], 0)
        self.assertEqual(experiment_macro(rows, cases)['analysis']['score'], 0.5)

    def test_missing_citation_and_invalid_excerpt_stay_unresolved(self):
        self.decision['criteria']['solver'] = verdict('pass', ['A003'])
        self.decision['criteria']['solver']['reference_source_ids'] = ['p012_b040']
        self.decision['role_core'] = verdict('pass', ['A999'], ['p011_b047'])
        criteria, role, errors = grade(self.decision, self.payload)
        self.assertEqual(criteria, {'role': 1, 'solver': None})
        self.assertIsNone(role)
        self.assertEqual(set(errors), {'solver', 'role_core'})

    def test_unresolved_judgment_and_agent_miss_have_different_denominators(self):
        cases = {gid: {'criteria': self.rubric} for gid in ('failed', 'missed', 'valid')}
        result = totals([{'gold_id': 'failed', 'role_points': None, 'criterion_points': {}},
                         {'gold_id': 'missed', 'role_points': 0, 'criterion_points': {'solver': 0, 'role': 0}},
                         {'gold_id': 'valid', 'role_points': 1, 'criterion_points': {'solver': 1, 'role': 0}}], cases)
        self.assertEqual(result['role_0_to_2'],
                         {'earned': 1, 'resolved_max': 4, 'eligible_max': 6, 'unresolved': 1})

    def test_macro_scores_equal_weight_per_experiment_and_pending_bounds(self):
        cases = {
            'short': {'criteria': [{'id': 'a', 'kind': 'analysis'}]},
            'long': {'criteria': [{'id': c, 'kind': 'analysis'} for c in ('b', 'c', 'd')]},
        }
        rows = [
            {'gold_id': 'short', 'role_points': 2, 'criterion_points': {'a': 1}},
            {'gold_id': 'long', 'role_points': None, 'criterion_points': {'b': 0, 'c': 0}},
        ]
        scores = experiment_macro(rows, cases)
        self.assertIsNone(scores['analysis']['score'])
        self.assertEqual(scores['analysis']['lower'], 0.5)
        self.assertAlmostEqual(scores['analysis']['upper'], 2 / 3)
        self.assertEqual(scores['analysis']['unresolved_experiments'], 1)
        self.assertEqual(scores['settings']['experiments'], 0)
        self.assertEqual(scores['role_0_to_2']['lower'], 1)
        self.assertEqual(scores['role_0_to_2']['upper'], 2)
        rows[1]['criterion_points']['d'] = 0
        self.assertEqual(experiment_macro(rows, cases)['analysis']['score'], 0.5)
