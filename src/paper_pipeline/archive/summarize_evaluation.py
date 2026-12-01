"""Render stored evaluation scores and answers without new model calls."""
import json
from pathlib import Path


def main():
    out=Path('runs/archive/smooth_action_20261117')
    metrics=json.loads((out/'metrics.json').read_text())
    ref=json.loads(Path('data/smooth_action/reference.json').read_text())
    lines=['# Smooth Action Chunking — 실제 OpenRouter 평가', '',
           '2026-11-17. arXiv:2610.39451v1, 8페이지. 사전 고정한 assistant 참조 22문항, 동일 무료 VLM 각 조건 1회.', '',
           '모델: `nvidia/nemotron-3.5-super-vl:free`. 입력은 전체 PDF 텍스트이며 multimodal에는 Table I·II 페이지와 Figure 3 crop을 추가했다.', '',
           '## 최초 실행 점수', '',
           '| 지표 | Text only | Text + images |', '|---|---:|---:|']
    for title,field,key in [('판정 Accuracy (16개)','classification','accuracy'),
                            ('문제 지적 Precision','classification','precision'),('문제 지적 Recall','classification','recall'),
                            ('문제 지적 F1','classification','f1'),('정상 사례 오경보율','classification','false_alarm_rate'),
                            ('표/본문 수치 문항 exact match (4개)','numeric','exact_match'),
                            ('표/본문 수치 element accuracy (9값)','numeric','element_accuracy'),
                            ('그림 눈금 strict exact match (2개)','visual_numeric','exact_match'),
                            ('인용 ID 존재율 (의미적 지지율 아님)','citation_id_existence','rate')]:
        vals=[f'{metrics[m][field][key]*100:.1f}%' for m in ['text_only','multimodal']]
        lines += ['| '+title+' | '+' | '.join(vals)+' |']
    lines += ['', '판정은 문제8개/정상8개이며 두 조건 모두 TP8·FP0·FN0·TN8이다. 수치값 허용 오차는 절대 1e-6, 배열 순서·길이를 확인한다. 숫자 문항은 values와 no_issue를 모두 만족해야 exact다.', '',
              '## 실패와 해석', '',
              '- N04 정답은 DiT Fold Cloth executed jerk +MP=12.81, +Cond=12.53. Text only는 [7.79,12.53], multimodal은 [12.81,7.79]로 답했다. 7.79는 MP+WS 열이다. 이미지를 추가해도 인접 열 혼동이 자동으로 해소되지 않았다.',
              '- Figure3 축 눈금 V01/V02: text only는 이미지 접근 불가를 설명했다. Multimodal은 rationale에 두 눈금을 정확히 적었지만 verdict=issue, values=[]로 반환했다. strict score는 둘 다0/2다. assistant의 설명문 대조에서는 multimodal 눈금 내용이2/2 맞지만, 이를 strict score에 소급 반영하지 않았다.',
              '- 인용 ID는 text31/31, multimodal33/33 존재한다. S02의 일부 인용은 제목이나 무관한 단락을 가리켜, ID 존재만으로 의미적 적절성을 보장할 수 없다.', '',
              '## 별도 실패 문항 재읽기', '']
    focus=out/'metrics_focus.json'
    if focus.exists():
        f=json.loads(focus.read_text())['multimodal_focus']
        lines += ['최초 오류를 본 뒤 N04,V01,V02만 다시 질문하고, 열 구분과 values 출력 계약을 강조했다. 정답 수치는 전달하지 않았다. 이는 개발용 수정 확인이며 독립 테스트 점수나 최초 성능을 대체하지 않는다.', '',
                  f'- 표 수치 N04 exact: {f["numeric"]["exact_cases"]}/{f["numeric"]["cases"]}.',
                  f'- 그림 눈금 exact: {f["visual_numeric"]["exact_cases"]}/{f["visual_numeric"]["cases"]}.', '']
    lines += ['## 논문 자체의 표 수치 검산', '',
              '- ACT Fold Cloth within-chunk jerk: 434.2/33.4 ≈13.0배 감소.',
              '- DiT Fold Cloth within-chunk jerk: 80.4/33.1 ≈2.43배 감소.',
              '- +MP→+Cond boundary jerk 감소: 실제6개 셀에서 약73.2–84.5%. 계산은 `paper_recalculated_effects.json`에 보관했다.',
              '- DiT inference: conditioning 추가3ms, RTC 추가92ms. 20ms control budget 충족을 의미하지 않는다.',
              '- 이는 공개된 평균값 산술 검산이며 로봇 재현이나 성공률 비열등성 검정 재계산이 아니다. McNemar 검산에는 공개되지 않은 paired episode outcomes가 필요하다.', '',
              '## 재현과 한계', '',
              '```bash', 'PYTHONPATH=src python -m paper_pipeline.archive.evaluate',
              'PYTHONPATH=src python -m paper_pipeline.archive.evaluate --focus',
              'PYTHONPATH=src python -m paper_pipeline.archive.summarize_evaluation', '```', '',
              '동일 입력의 성공 응답은 캐시된다. 참조 답안은 최초 요청 전에 고정했고 모델 입력에는 question/id/kind만 포함했다. 문제 지적은 질문이 지정된 진단 모드이며 자유로운 문제 발견 평가가 아니다. 한 논문·단회·같은 assistant 참조/검토이므로 100% 판정 점수를 일반 성능으로 해석하지 않는다. 22개는 직접적인 사람 검토를 완료한 최종 50개 데이터가 아니다. 모델 응답의 usage.cost는 세 요청 모두0이었다.', '',
              '- [이전 개발 코드 안내](../../src/paper_pipeline/archive/README.md)',
              '- [참조 답안](../../data/smooth_action/reference.json)',
              '- [최초 지표 JSON](metrics.json)', '- [전체 답변 대조](answers_comparison.md)',
              '- [실패 문항 재읽기 지표](metrics_focus.json)', '']
    (out/'evaluation_report.md').write_text('\n'.join(lines))
    answer_lines=['# 문항별 참조·모델 답변 대조', '', '참조는 최초 호출 전에 고정했다. 이후 모델 답변을 덧붙인 검토 문서다.', '']
    modes=['text_only','multimodal'] + (['multimodal_focus'] if focus.exists() else [])
    responses={mode:{a['id']:a for a in json.loads((out/f'{mode}_response.json').read_text())['parsed']['answers']} for mode in modes}
    for c in ref['cases']:
        answer_lines += [f'## {c["id"]}: {c["question"]}', '',
                         f'참조 판정: **{c["expected_verdict"]}**; 수치: `{c["expected_values"]}`.',
                         f'근거: {c["evidence_ids"]}. {c["reason"]}', '']
        for mode in modes:
            if c['id'] in responses[mode]:
                answer_lines += [f'### {mode}', '', '```json', json.dumps(responses[mode][c['id']],ensure_ascii=False,indent=2),'```','']
    (out/'answers_comparison.md').write_text('\n'.join(answer_lines))
    print(out/'evaluation_report.md')

if __name__=='__main__':main()
