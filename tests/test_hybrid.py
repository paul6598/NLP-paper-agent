from pathlib import Path
import tempfile
import unittest

from paper_pipeline.hybrid import (
    analyze, conflicting_sources, normalize_settings, render_comparison, resolve_result,
    scope_visual_cells, setup_reference_pages,
)


class HybridTests(unittest.TestCase):
    def test_review_receives_only_named_outcome_groups_from_shared_table(self):
        exp = {'question': 'Does the controller solve Location and Strike?', 'comparison': 'Same controller'}
        cells = [{'id': f'V006-{k:03}', 'source': 'Table 2', 'condition': f'Run | {name}'}
                 for k, name in enumerate(('Heading', 'Location', 'Strike'), start=1)]
        supplemental = {'id': 'V006-004', 'source': 'Table 1', 'condition': 'Run | Heading'}
        self.assertEqual(scope_visual_cells(exp, [*cells, supplemental]), [*cells[1:], supplemental])
        self.assertEqual(scope_visual_cells(dict(exp, question='How well does the controller work?'), cells), cells)

    def test_split_explicit_min_max_keeps_scope_but_preserves_an_ordinary_sweep(self):
        base = {'name': 'tau_max_min', 'value': '30, 2', 'unit': 's',
                'applies_to': 'Variant A', 'evidence_ids': ['image:page_013']}
        sweep = dict(base, name='action duration sweep')
        fixed = dict(base, name='τmax, τmin', value='4 [fixed]')
        count = dict(base, name='num_generations_per_reference', value='3', unit='')
        actual = normalize_settings([base, sweep, fixed, count])
        self.assertEqual(actual, [
            dict(base, name='maximum action duration', value='30'),
            dict(base, name='minimum action duration', value='2'),
            sweep,
            dict(base, name='fixed action duration', value='4'),
            dict(count, name='generations per reference'),
        ])

    def test_comparison_orders_values_and_rejects_a_different_metric(self):
        lower = {'source': 'Table 1', 'condition': 'Baseline', 'metric': '위도',
                 'value': '26.39', 'unit': 'deg'}
        higher = dict(lower, condition='Fixed', value='27.96')
        self.assertIn('Baseline의 값(26.39 deg)이 Fixed의 값(27.96 deg)보다 낮았다',
                      render_comparison(lower, higher))
        self.assertIn('같았다', render_comparison(lower, dict(higher, value='26.390')))
        with self.assertRaisesRegex(ValueError, 'comparable'):
            render_comparison(lower, dict(higher, metric='종단 오차'))
        with self.assertRaisesRegex(ValueError, 'comparable'):
            render_comparison(dict(lower, condition='Run | Heading'),
                              dict(higher, condition='Run | Location'))

    def test_common_setup_retrieval_uses_headings(self):
        document = {'pages': [
            {'page': 1, 'blocks': [{'text': '3\nEXPERIMENTS'}]},
            {'page': 2, 'blocks': [{'text': 'We also report experiments.'}]},
            {'page': 4, 'blocks': [{'text': 'A\nARCHITECTURE DETAILS'}]},
            {'page': 5, 'blocks': [{'text': 'REFERENCES'}]},
        ]}
        self.assertEqual(setup_reference_pages(document), {1, 4})

    def test_detects_ambiguous_table_columns(self):
        cell = {'source': 'Table 2', 'condition': 'Walk', 'metric': 'Heading',
                'value': '0.81', 'unit': ''}
        self.assertEqual(conflicting_sources([cell, cell]), [])
        self.assertEqual(conflicting_sources([cell, {**cell, 'value': '0.92'}]), ['Table 2'])
        self.assertEqual(conflicting_sources([cell, {**cell, 'metric': 'Heading style'}]), [])

    def test_report_uses_visual_value_and_pdf_citation(self):
        cell_id = 'V006-001'
        cell = {'condition': 'Walk', 'metric': 'Heading style', 'value': '0.81', 'unit': ''}
        result = {
            'display': {'question': '', 'comparison': '', 'protocol': ''},
            'visual_result_ids': [cell_id],
            'analysis': {
                'experiment_id': 'E001', 'summary': '', 'conditions': '', 'metrics': [],
                'key_results': '걷기 스타일 점수는 0.810 [[V006-001]]이었다.',
                'evidence_ids': [cell_id], 'metric_results': [], 'settings': [],
                'claim_links': [], 'findings': [], 'unresolved': [],
                'next_action': {'tool': 'finish', 'query': '', 'pages': [], 'bbox': [], 'reason': ''},
            },
        }
        analysis, _ = resolve_result(result, 'E001', {'image:page_006'}, {cell_id: cell})
        self.assertEqual(analysis['key_results'], '걷기 스타일 점수는 0.81이었다.')
        self.assertEqual(analysis['evidence_ids'], ['image:page_006'])
        self.assertEqual(analysis['metric_results'][0]['result'], 'Walk 0.81')
        self.assertEqual(result['analysis']['metric_results'], [])
        result['analysis']['key_results'] = '걷기 스타일 점수는 0.810([[V006-001]])이었다.'
        analysis, _ = resolve_result(result, 'E001', {'image:page_006'}, {cell_id: cell})
        self.assertEqual(analysis['key_results'], '걷기 스타일 점수는 0.81이었다.')
        result['analysis']['key_results'] = '걷기 스타일 점수는 [[V006-001]]=0.810이었다.'
        analysis, _ = resolve_result(result, 'E001', {'image:page_006'}, {cell_id: cell})
        self.assertEqual(analysis['key_results'], '걷기 스타일 점수는 0.81이었다.')
        other_id = 'V006-002'
        first = dict(cell, source='Table 2')
        second = dict(first, condition='Run', value='1')
        result['visual_result_ids'].append(other_id)
        result['analysis']['key_results'] = f'[[compare:{cell_id}, {other_id}]].'
        analysis, _ = resolve_result(result, 'E001', {'image:page_006'}, {cell_id: first, other_id: second})
        self.assertEqual(analysis['key_results'], 'Heading style에서 Walk의 값(0.81)이 Run의 값(1)보다 낮았다.')
        with self.assertRaisesRegex(ValueError, 'Unknown selected visual cell'):
            resolve_result(result, 'E001', {'image:page_006'}, {})

    def test_figure_id_in_cell_selection_does_not_discard_text_analysis(self):
        evidence = ['p001_b000']
        exp = {'experiment_id': 'E001', 'visual_pages': [1]}
        data = {'analysis': {
            'experiment_id': 'E001', 'summary': '보고된 설정을 확인했다.', 'conditions': '',
            'metrics': [], 'key_results': '그림의 예시를 확인했다.', 'evidence_ids': evidence,
            'metric_results': [], 'settings': [
                {'name': 'participants', 'value': '40', 'unit': '', 'applies_to': 'shared',
                 'evidence_ids': evidence},
            ],
            'claim_links': [], 'findings': [], 'unresolved': [],
            'next_action': {'tool': 'finish', 'query': '', 'pages': [], 'bbox': [], 'reason': ''},
        }, 'visual_result_ids': ['image:page_001'],
            'display': {'question': '', 'comparison': '', 'protocol': ''}}

        class FigureClient:
            def complete(self, *args):
                return {'status': 'ok', 'parsed': data}

        manifest = {'paper_id': 'figure', 'pages': [{'page': 1, 'blocks': [
            {'source_id': evidence[0], 'text': '40 participants'}]}]}
        visual = [{'page': 1, 'status': 'ok', 'cells': []}]
        with tempfile.TemporaryDirectory() as folder:
            item = analyze(FigureClient(), Path(folder), manifest, {'paper_summary': ''}, exp, visual, 'fake')
        self.assertEqual(item['status'], 'recheck_failed')
        self.assertEqual(item['analysis']['settings'][0]['value'], '40')
        self.assertEqual(item['tool_history'], [{'unsupported_visual_ids': ['image:page_001']}])
