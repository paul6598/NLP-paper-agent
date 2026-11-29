import unittest

from paper_pipeline.synthesize import build_prompt, validate_inspection


class SynthesisContractTests(unittest.TestCase):
    def test_no_findings_is_a_valid_outcome(self):
        result = {'paper_summary': 'No supported issues.',
                  'experiments': [{'description': 'Comparison.', 'evidence_ids': ['p001_b001']}],
                  'confirmed_settings': [], 'findings': [], 'limitations': []}
        validate_inspection(result, {'p001_b001'})

    def test_uninspected_document_may_have_no_extractable_experiments(self):
        validate_inspection({'paper_summary': 'Extraction insufficient.', 'experiments': [],
                             'confirmed_settings': [], 'findings': [],
                             'limitations': ['No extractable experimental text.']}, set())

    def test_nonexistent_visual_citation_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'source ID'):
            validate_inspection({'paper_summary': 'Summary.', 'experiments': [],
                'confirmed_settings': [], 'findings': [{'category': 'unknown',
                'observation': 'Unreadable graph.', 'interpretation': 'Unknown.',
                'requested_information': 'Readable image.', 'must_not_conclude': 'No result.',
                'evidence_ids': ['image:unread']}], 'limitations': []}, {'p001_b001'})

    def test_unrelated_paper_receives_only_its_supplied_materials(self):
        system, user = build_prompt({'paper_id': 'robotics-study'}, '[p001_b001] robot trial', [])
        self.assertIn('robotics-study', user)
        self.assertIn('[p001_b001] robot trial', user)
        self.assertIn('Visual observation count: 0', user)
        for stale in ['SQuAD', 'GLUE', 'BitFit']:
            self.assertNotIn(stale, system + user)


if __name__ == '__main__':
    unittest.main()
