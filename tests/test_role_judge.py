import unittest

from paper_pipeline.judge_role import AXES, rubric_score


class RoleJudgeTests(unittest.TestCase):
    def verdict(self, **overrides):
        checks = {key: {'pass': overrides.get(key, 1), 'reason': 'checked',
                       'source_ids': ['p003_b005']} for key in AXES}
        return {'checks': checks, 'needs_review': False, 'review_reason': ''}

    def test_role_score_requires_connection_and_preserves_partial_credit(self):
        ids = {'p003_b005'}
        self.assertEqual(rubric_score(self.verdict(link=0), ids, ids), 0)
        self.assertEqual(rubric_score(self.verdict(scope=0), ids, ids), 1)
        self.assertEqual(rubric_score(self.verdict(), ids, ids), 2)

    def test_judge_cannot_award_evidence_for_uncited_reference(self):
        with self.assertRaisesRegex(ValueError, 'actual candidate citations'):
            rubric_score(self.verdict(), {'p003_b005'}, {'p001_b001'})
        with self.assertRaisesRegex(ValueError, 'invalid source IDs'):
            rubric_score(self.verdict(), {'p001_b001'}, {'p003_b005'})

    def test_review_request_does_not_create_an_error_score(self):
        decision = self.verdict()
        decision.update(needs_review=True, review_reason='figure unreadable')
        self.assertIsNone(rubric_score(decision, {'p003_b005'}, {'p003_b005'}))
