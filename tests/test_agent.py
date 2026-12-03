import copy
import json
from pathlib import Path
import tempfile
import unittest
import pymupdf

from paper_pipeline.agent import run_agent, execute_tool


def inventory():
    return {'paper_summary': 'A study.', 'experiments': [
        {'question': 'Does A work?', 'comparison': 'A vs B', 'evidence_ids': ['p001_b000'],
         'design': {'anchor_id': 'p001_b000', 'separate_comparison': '',
                    'varied_conditions': ['A', 'B'], 'evaluation_units': ['Dataset X'], 'protocol': 'Same test split'},
         'result_evidence': [{'label': 'accuracy', 'role': 'outcome', 'pages': [1]}],
         'setup_pages': [], 'visual_pages': []},
        {'question': 'Does C work?', 'comparison': 'C vs D', 'evidence_ids': ['p002_b000'],
         'design': {'anchor_id': 'p002_b000', 'separate_comparison': '',
                    'varied_conditions': ['C', 'D'], 'evaluation_units': ['Dataset X'], 'protocol': 'Same test split'},
         'result_evidence': [{'label': 'accuracy', 'role': 'outcome', 'pages': [2]}],
         'setup_pages': [], 'visual_pages': []}], 'limitations': []}


def analysis(eid, ref, action='finish'):
    return {'experiment_id': eid, 'summary': 'Result.', 'conditions': 'Specified.', 'metrics': ['accuracy'],
        'key_results': 'Reported.', 'evidence_ids': [ref], 'settings': [], 'claim_links': [],
        'findings': [], 'unresolved': [],
        'metric_results': [{'metric': 'accuracy', 'result': 'Reported.', 'evidence_ids': [ref]}],
        'next_action': {'tool': action, 'query': 'optimizer' if action=='search_paper' else '',
                        'pages': [], 'bbox': [], 'reason': 'Verify missing setup.' if action!='finish' else 'Done.'}}


def patch(*, edits=(), additions=(), resolved=()):
    return {'edits': list(edits), 'additions': list(additions), 'resolved': list(resolved),
            'assessment': 'Checked the requested fact.'}


class FakeClient:
    def __init__(self, records):
        self.records=records; self.requests=0; self.cache_hits=0; self.stages=[]; self.users=[]
        self.schemas = []

    def complete(self, stage, system, user, images, schema):
        self.requests+=1;self.stages.append(stage);self.users.append(user)
        self.schemas.append(schema)
        return {'status':'ok','parsed':copy.deepcopy(self.records[stage])}


class AgentFlowTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.out=Path(self.temp.name)
        self.m={'paper_id':'study','pdf_sha256':'hash','page_count':3,'_root':str(self.out),
                'pdf_path':str(self.out/'paper.pdf'),'pages':[
                    {'page':i,'width':600,'height':800,'image_path':f'p{i}.png',
                     'blocks':[{'source_id':f'p{i:03d}_b000','text':t}]}
                    for i,t in [(1,'Experiment A'),(2,'Experiment C'),(3,'optimizer AdamW')]]}

    def tearDown(self):self.temp.cleanup()

    def test_experiments_have_independent_calls_and_local_evidence(self):
        c=FakeClient({'inventory':inventory(),'E001_step_0':analysis('E001','p001_b000'),
                      'E002_step_0':analysis('E002','p002_b000')})
        s=run_agent(self.m,self.out,c)
        self.assertEqual(c.stages,['inventory','E001_step_0','E002_step_0'])
        self.assertEqual(s['logical_calls_executed'],3)
        self.assertEqual(s['r'],0)
        self.assertNotIn('[p002_b000]',c.users[1])
        self.assertNotIn('[p001_b000]',c.users[2])

    def test_full_text_analysis_can_cite_setup_outside_the_experiment_page_hints(self):
        result = analysis('E001', 'p001_b000')
        result['settings'] = [{'name': 'optimizer', 'value': 'AdamW', 'unit': '',
                               'applies_to': 'shared', 'evidence_ids': ['p003_b000']}]
        client = FakeClient({'inventory': inventory(), 'E001_step_0': result,
                             'E002_step_0': analysis('E002', 'p002_b000')})
        status = run_agent(self.m, self.out, client, full_text_analysis=True)
        context, _ = json.JSONDecoder().raw_decode(client.users[1])
        self.assertEqual(context['experiment']['setup_pages'], [])
        self.assertEqual(context['text_coverage_pages'], [1, 2, 3])
        self.assertIn('[p003_b000] optimizer AdamW', client.users[1])
        self.assertEqual(status['analysis_text_scope'], 'full_pdf')
        self.assertEqual(status['analyzed_experiments'], 2)
        self.assertEqual(status['logical_calls_executed'], 3)

    def test_final_report_puts_reproduction_settings_after_interpretation(self):
        result = analysis('E001', 'p001_b000')
        result['settings'] = [{'name': 'Optimizer', 'value': 'AdamW', 'unit': '',
                               'applies_to': 'A', 'evidence_ids': ['p001_b000']}]
        result['summary'] = 'Duplicate summary text.'
        result['key_results'] = 'Reported (p001_b000, `image:page_001`).'
        result['claim_links'] = [{'claim': 'A improves accuracy.', 'result': 'A scored higher.',
                                  'interpretation': 'p001_b000에서 확인했다. p001_b000는 테스트 결과를 보여준다.',
                                  'evidence_ids': ['p001_b000']}]
        result['findings'] = [{'category': 'scope_limitation', 'observation': 'One test split.',
                               'interpretation': 'Scope limited to that split.', 'evidence_ids': ['p001_b000']}]
        result['unresolved'] = ['The seed count needs checking.']
        client = FakeClient({'inventory': inventory(), 'E001_step_0': result,
                             'E002_step_0': analysis('E002', 'p002_b000')})
        run_agent(self.m, self.out, client)

        report = (self.out / 'inspection.md').read_text()
        self.assertIn('분석 완료 2/2개', report)
        self.assertIn('](#e001)', report)
        self.assertIn('### 핵심 결과', report)
        self.assertIn('### 결과 해석과 적용 범위', report)
        self.assertIn('Scope limited to that split.', report)
        self.assertIn('The seed count needs checking.', report)
        self.assertNotIn('Duplicate summary text.', report)
        self.assertNotIn('결과 출처', report)
        self.assertNotIn('| 지표 |', report)
        settings = '### 논문에 명시된 재현 설정'
        self.assertLess(report.index('### 결과 해석과 적용 범위'), report.index(settings))
        self.assertLess(report.index(settings), report.index('### 추가 확인이 필요한 사항'))
        self.assertIn('- **Optimizer** · AdamW (A)', report)
        self.assertIn('PDF 1쪽에서 확인했다.', report)
        self.assertIn('PDF 1쪽은 테스트 결과를 보여준다.', report)
        self.assertIn('\nReported.\n', report)
        self.assertNotRegex(report, r'p001\\?_b000|image:page_001|</?(?:details|summary)>')
        saved = json.loads((self.out / 'inspection.json').read_text())['experiments'][0]['analysis']
        self.assertEqual(saved, result)
        self.assertEqual(client.requests, 3)

    def test_inventory_failure_replaces_report_with_failure_status(self):
        (self.out / 'inspection.md').write_text('Stale report')
        client = FakeClient({})
        client.complete = lambda *args: {'status': 'api_error'}

        with self.assertRaisesRegex(ValueError, 'Inventory call failed'):
            run_agent(self.m, self.out, client)

        report = (self.out / 'inspection.md').read_text()
        self.assertIn('실험 목록 추출 실패', report)
        self.assertNotIn('Stale report', report)

    def test_outcomes_and_supporting_views_share_the_comparison_call(self):
        planned = inventory()
        planned['experiments'][0]['result_evidence'].extend([
            {'label': 'calibration error', 'role': 'outcome', 'pages': [1]},
            {'label': 'learning curve', 'role': 'supporting_view', 'pages': [3]},
        ])
        result = analysis('E001', 'p001_b000')
        result['metric_results'].append({'metric': 'calibration error', 'result': 'Decreased.',
                                         'evidence_ids': ['p003_b000']})
        client = FakeClient({'inventory': planned, 'E001_step_0': result,
                             'E002_step_0': analysis('E002', 'p002_b000')})
        status = run_agent(self.m, self.out, client)
        saved = json.loads((self.out / 'experiments/E001.json').read_text())

        self.assertEqual(status['logical_calls_executed'], 3)
        self.assertEqual(saved['experiment']['result_pages'], [1, 3])
        self.assertEqual(saved['text_coverage_pages'], [1, 3])
        self.assertEqual(saved['analysis']['metric_results'], result['metric_results'])
        self.assertIn('[p003_b000]', client.users[1])
        self.assertNotIn('[p003_b000]', client.users[2])
        inventory_fields = client.schemas[0]['properties']['experiments']['items']['properties']
        evidence_fields = inventory_fields['result_evidence']['items']['properties']
        self.assertEqual(evidence_fields['pages']['items']['enum'], [1, 2, 3])

    def test_audit_flags_identical_designs_with_different_questions(self):
        planned = inventory()
        planned['experiments'][1]['design'] = copy.deepcopy(planned['experiments'][0]['design'])
        planned['experiments'][1]['design']['anchor_id'] = 'p002_b000'
        client = FakeClient({'inventory': planned, 'E001_step_0': analysis('E001', 'p001_b000'),
                             'E002_step_0': analysis('E002', 'p002_b000')})
        run_agent(self.m, self.out, client)
        audit = json.loads((self.out / 'coverage_audit.json').read_text())

        self.assertEqual(audit['same_reported_design_pairs'], [['E001', 'E002']])
        self.assertEqual(audit['exact_duplicate_question_pairs'], [])

    def test_candidates_with_same_comparison_anchor_share_one_analysis(self):
        planned = inventory()
        first, second = planned['experiments']
        second['design']['anchor_id'] = first['design']['anchor_id']
        second['design']['varied_conditions'] = first['design']['varied_conditions'] + ['A variant']
        first['result_evidence'].append({'label': 'learning curve', 'role': 'supporting_view', 'pages': [3]})
        second['result_evidence'][0]['label'] = 'risk'
        first['visual_pages'] = [3]
        second['visual_pages'] = [2]
        client = FakeClient({'inventory': planned, 'E001_step_0': analysis('E001', 'p002_b000')})
        status = run_agent(self.m, self.out, client)
        saved = json.loads((self.out / 'experiments/E001.json').read_text())

        self.assertEqual(status['n'], 1)
        self.assertEqual(client.stages, ['inventory', 'E001_step_0'])
        self.assertEqual(saved['experiment']['source_questions'], [first['question'], second['question']])
        self.assertEqual(saved['text_coverage_pages'], [1, 2, 3])
        self.assertEqual(saved['image_ids'], ['image:page_002', 'image:page_003'])

    def test_inventory_budget_uses_raw_model_count_before_consolidation(self):
        planned = inventory()
        planned['experiments'][1]['design']['anchor_id'] = 'p001_b000'
        for workers in (1, 2):
            with self.subTest(workers=workers):
                client = FakeClient({'inventory': planned, 'E001_step_0': analysis('E001', 'p001_b000')})
                status = run_agent(self.m, self.out, client, max_rechecks=None,
                                   per_experiment_rechecks=2, analysis_workers=workers)
                self.assertEqual(status['n'], 1)
                self.assertEqual(status['max_rechecks'], 2)
                self.assertEqual(status['r'], 0)
                self.assertEqual(json.JSONDecoder().raw_decode(client.users[1])[0]['remaining_rechecks'], 1)

    def test_distinct_comparisons_can_share_one_anchor(self):
        planned = inventory()
        planned['experiments'][1]['design'].update(anchor_id='p001_b000', separate_comparison='Robustness test')
        client = FakeClient({'inventory': planned, 'E001_step_0': analysis('E001', 'p001_b000'),
                             'E002_step_0': analysis('E002', 'p002_b000')})

        self.assertEqual(run_agent(self.m, self.out, client)['n'], 2)

    def test_shared_section_and_scope_consolidate_metrics_and_link_curves(self):
        self.m['pages'][0]['blocks'].insert(0, {'source_id': 'p001_b001', 'text': '4.1\nMain Results'})
        self.m['pages'][2]['blocks'].insert(0, {'source_id': 'p003_b001', 'text': 'A\nLearning Curves'})
        planned = inventory()
        first, second = planned['experiments']
        second['design'].update(varied_conditions=['B', 'A'], protocol=first['design']['protocol'])
        second['result_evidence'][0]['label'] = 'error'
        curve = copy.deepcopy(first)
        curve['design']['anchor_id'] = 'p003_b000'
        curve['result_evidence'] = [{'label': 'learning curve', 'role': 'supporting_view', 'pages': [3]}]
        unlinked = copy.deepcopy(curve)
        unlinked['design'].update(anchor_id='p003_b001', evaluation_units=['Different dataset'])
        planned['experiments'].extend([curve, unlinked])
        client = FakeClient({'inventory': planned, 'E001_step_0': analysis('E001', 'p002_b000')})

        self.assertEqual(run_agent(self.m, self.out, client)['n'], 1)
        saved = json.loads((self.out / 'inventory.json').read_text())
        self.assertEqual(saved['experiments'][0]['result_pages'], [1, 2, 3])
        self.assertEqual([e['label'] for e in saved['experiments'][0]['result_evidence']],
                         ['accuracy', 'error', 'learning curve'])
        self.assertEqual(len(saved['unattached_supporting_evidence']), 1)

    def test_unread_metric_evidence_is_rejected(self):
        result = analysis('E001', 'p001_b000')
        result['metric_results'][0]['evidence_ids'] = ['p002_b000']
        client = FakeClient({'inventory': inventory(), 'E001_step_0': result,
                             'E002_step_0': analysis('E002', 'p002_b000')})
        run_agent(self.m, self.out, client)
        saved = json.loads((self.out / 'experiments/E001.json').read_text())

        self.assertEqual(saved['status'], 'invalid_evidence')
        report = (self.out / 'inspection.md').read_text()
        section = report.split('## E001', 1)[1].split('## E002', 1)[0]
        self.assertIn('인용 검증 실패', section)
        self.assertNotIn('### 핵심 결과', section)

    def test_unsourced_optional_finding_does_not_invalidate_cited_results(self):
        result = analysis('E001', 'p001_b000')
        result['findings'] = [{'category': 'reporting_gap', 'observation': 'Unconfirmed',
                               'interpretation': 'Cannot verify', 'evidence_ids': []}]
        client = FakeClient({'inventory': inventory(), 'E001_step_0': result,
                             'E002_step_0': analysis('E002', 'p002_b000')})
        run_agent(self.m, self.out, client)
        saved = json.loads((self.out/'experiments/E001.json').read_text())
        self.assertEqual(saved['status'], 'finished')
        self.assertEqual(saved['analysis']['findings'], [])
        self.assertEqual(saved['tool_history'][0]['excluded_unsourced_findings'], 1)

    def test_requested_search_supplies_new_evidence_and_counts_one_extra_call(self):
        c=FakeClient({'inventory':inventory(),'E001_step_0':analysis('E001','p001_b000','search_paper'),
            'E001_step_1':patch(additions=[{'name':'optimizer','value':'AdamW','unit':'','applies_to':'shared',
                                           'evidence_ids':['p003_b000']}]),
            'E002_step_0':analysis('E002','p002_b000')})
        s=run_agent(self.m,self.out,c)
        self.assertEqual(s['logical_calls_executed'],4)
        self.assertEqual(s['r'],1)
        self.assertIn('[p003_b000]',c.users[3])
        e=json.loads((self.out/'experiments/E001.json').read_text())
        self.assertEqual(e['tool_history'][0]['result']['matched_pages'],[3])
        self.assertEqual(e['analysis']['settings'][0]['value'], 'AdamW')
        self.assertEqual(e['analysis']['key_results'], 'Reported.')

    def test_exhausted_budget_counts_retained_analysis_as_complete(self):
        c=FakeClient({'inventory':inventory(),'E001_step_0':analysis('E001','p001_b000','search_paper'),
                      'E002_step_0':analysis('E002','p002_b000')})
        s=run_agent(self.m,self.out,c,max_rechecks=0)
        self.assertEqual(s['status'], 'finished')
        self.assertEqual(s['analyzed_experiments'], 2)
        e=json.loads((self.out/'experiments/E001.json').read_text())
        self.assertEqual(e['status'],'recheck_budget_exhausted')
        self.assertEqual(c.requests,3)
        report = (self.out / 'inspection.md').read_text()
        self.assertIn('분석 완료 2/2개', report)
        self.assertIn('**추가 확인 상태** · 추가 확인 한도 도달 1건', report)

    def test_citing_another_unread_experiment_is_not_accepted(self):
        c=FakeClient({'inventory':inventory(),'E001_step_0':analysis('E001','p002_b000'),
                      'E002_step_0':analysis('E002','p002_b000')})
        s=run_agent(self.m,self.out,c)
        self.assertEqual(s['status'],'partial')
        self.assertEqual(s['analyzed_experiments'], 1)
        self.assertIn('분석 완료 1/2개', (self.out / 'inspection.md').read_text())
        self.assertEqual(json.loads((self.out/'experiments/E001.json').read_text())['status'],'invalid_evidence')

    def test_failed_initial_model_call_is_not_a_completed_analysis(self):
        client = FakeClient({'inventory': inventory(), 'E002_step_0': analysis('E002', 'p002_b000')})
        complete = client.complete
        client.complete = lambda stage, *args: {'status': 'api_error'} if stage == 'E001_step_0' else complete(stage, *args)
        summary = run_agent(self.m, self.out, client)
        self.assertEqual(summary['status'], 'partial')
        self.assertEqual(summary['analyzed_experiments'], 1)
        report = (self.out / 'inspection.md').read_text()
        self.assertIn('분석 완료 1/2개', report)
        self.assertIn('**모델 API 오류** · 표시할 검증된 분석 결과가 없습니다.', report)

    def test_no_discovered_experiments_has_an_explicit_report_status(self):
        plan = {**inventory(), 'experiments': []}
        summary = run_agent(self.m, self.out, FakeClient({'inventory': plan}))
        self.assertEqual(summary['status'], 'no_experiments_found')
        self.assertIn('찾은 실험 없음 · 찾은 실험 0개 · 분석 완료 0/0개',
                      (self.out / 'inspection.md').read_text())

    def test_out_of_page_zoom_is_rejected(self):
        with self.assertRaisesRegex(ValueError,'bbox'):
            execute_tool({'tool':'zoom','pages':[1],'bbox':[0,0,1100,900]},self.m,self.out,{1},'zoom')

    def test_zoom_renders_requested_region_without_an_llm_call(self):
        with pymupdf.open() as pdf:
            pdf.new_page(width=600, height=800).insert_text((60, 80), 'visual evidence')
            pdf.save(self.m['pdf_path'])
        pages, images, trace = execute_tool({'tool':'zoom','pages':[1],'bbox':[40,40,900,180]},
                                           self.m,self.out,{1},'E001_zoom')
        self.assertEqual(pages,[1])
        self.assertEqual(images[0]['id'],'image:E001_zoom')
        self.assertTrue(Path(images[0]['path']).is_file())
        self.assertEqual(trace['bbox'],[40,40,900,180])

    def test_can_read_a_missing_image_even_if_its_text_was_supplied(self):
        planned = inventory()
        planned['experiments'][0].update(setup_pages=[3], visual_pages=[3])
        client = FakeClient({'inventory': planned, 'E001_step_0': analysis('E001', 'p001_b000'),
                             'E001_step_1': patch(),
                             'E002_step_0': analysis('E002', 'p002_b000')})
        self.assertEqual(run_agent(self.m, self.out, client, image_limit=0)['r'], 1)
        self.assertIn('image:page_003', client.users[3])

    def test_named_table_conflict_runs_before_an_earlier_setup_request(self):
        planned = inventory()
        planned['experiments'][1]['result_evidence'][0]['label'] = 'Table II: main results'
        planned['experiments'][1]['visual_pages'] = [2]
        page = self.m['pages'][1]
        page['blocks'][0].update(text='TABLE II: main results', bbox=[100, 50, 450, 60])
        page['blocks'].append({'source_id': 'p002_b001', 'text': 'Method | return\nC | 35.26',
                               'bbox': [110, 65, 440, 95]})
        with pymupdf.open() as pdf:
            for _ in self.m['pages']:
                pdf.new_page(width=600, height=800)
            pdf.save(self.m['pdf_path'])
        first = analysis('E001', 'p001_b000', 'search_paper')
        second = analysis('E002', 'p002_b000', 'read_pages')
        second['next_action'].update(pages=[2], query='Table II column headers', reason='Check ambiguous cell alignment')
        second['settings'] = [{'name': 'Learning rate', 'value': '0.001', 'unit': '',
                               'applies_to': 'C', 'evidence_ids': ['p002_b000']}]
        second['unresolved'] = ['Check which column reports 35.26.', 'Check reported seeds.']
        correction = {'field': 'metric_results[0].result', 'after': 'Return 35.26.',
                      'evidence_ids': ['image:E002_step_1_tool']}
        client = FakeClient({'inventory': planned, 'E001_step_0': first, 'E002_step_0': second,
                             'E002_step_1': patch(edits=[correction], resolved=[
                                 {'index': 0, 'evidence_ids': ['image:E002_step_1_tool']}])})
        result = run_agent(self.m, self.out, client, max_rechecks=1)
        self.assertEqual(result['r'], 1)
        self.assertEqual(client.stages, ['inventory', 'E001_step_0', 'E002_step_0', 'E002_step_1'])
        item = json.loads((self.out/'experiments/E002.json').read_text())
        self.assertEqual(item['tool_history'][0]['result']['tool'], 'zoom')
        self.assertEqual(item['analysis']['metric_results'][0]['result'], 'Return 35.26.')
        self.assertEqual(item['analysis']['settings'], second['settings'])
        self.assertEqual(item['analysis']['conditions'], second['conditions'])
        self.assertEqual(item['analysis']['unresolved'], ['Check reported seeds.'])

    def test_mixed_valid_and_out_of_scope_patch_preserves_first_analysis(self):
        first = analysis('E001', 'p001_b000', 'read_pages')
        first['next_action'].update(pages=[3], reason='Verify missing result')
        edits = [{'field': 'key_results', 'after': 'Revised.', 'evidence_ids': ['p003_b000']},
                 {'field': 'conditions', 'after': 'Revised.', 'evidence_ids': ['p003_b000']}]
        client = FakeClient({'inventory': inventory(), 'E001_step_0': first,
                             'E002_step_0': analysis('E002', 'p002_b000'), 'E001_step_1': patch(edits=edits)})
        summary = run_agent(self.m, self.out, client)
        self.assertEqual(summary['r'], 1)
        self.assertEqual(summary['analyzed_experiments'], 2)
        item = json.loads((self.out/'experiments/E001.json').read_text())
        self.assertEqual(item['status'], 'recheck_failed')
        self.assertEqual(item['analysis'], first)
        self.assertNotIn('image:page_003', item['image_ids'])

    def test_figure_recheck_cannot_insert_estimated_curve_values(self):
        first = analysis('E001', 'p001_b000', 'read_pages')
        first['next_action'].update(pages=[3], query='Fig. 1 final trend')
        self.m['pages'][2]['blocks'][0]['text'] = 'Fig. 1: Results. Axis ticks: 0, 10, 20.'
        edit = {'field': 'key_results', 'after': 'Curve ended at 19.3.', 'evidence_ids': ['p003_b000']}
        client = FakeClient({'inventory': inventory(), 'E001_step_0': first,
                             'E002_step_0': analysis('E002', 'p002_b000'), 'E001_step_1': patch(edits=[edit])})
        self.assertEqual(run_agent(self.m, self.out, client)['r'], 1)
        item = json.loads((self.out/'experiments/E001.json').read_text())
        self.assertEqual(item['status'], 'recheck_failed')
        self.assertIn('Figure correction', item['tool_history'][-1]['recheck_error'])
        self.assertEqual(item['analysis'], first)

    def test_distinct_protocols_in_one_section_are_not_merged(self):
        self.m['pages'][0]['blocks'].insert(0, {'source_id': 'p001_b001', 'text': '4.1\nMain Results'})
        planned = inventory()
        planned['experiments'][1]['design'].update(varied_conditions=['A', 'B'], protocol='Another test split')
        client = FakeClient({'inventory': planned, 'E001_step_0': analysis('E001', 'p001_b000'),
                             'E002_step_0': analysis('E002', 'p002_b000')})
        self.assertEqual(run_agent(self.m, self.out, client)['n'], 2)


if __name__=='__main__':unittest.main()
