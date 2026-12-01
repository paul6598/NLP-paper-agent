# Particle 자동 채점 기록 · 2026-12-01

9편의 정답 실험 50건과 PDF 판본은 고정했다. 생성에는 Nemotron 3.5 Super VL, 결과·주장 채점에는 Particle 1을 사용했다. 재현 설정 채점은 코드로 계산했다. 논문별 대응과 설정 정답은 교차 검토 전의 개발 자료다. 설정 점검에서 원문과 대조해 확인한 누락과 동의어를 보완한 뒤 같은 출력으로 채점했다. 이전 Judge의 원시 판정은 로컬 아카이브에 있다. [평가 규약](../EVALUATION_PROTOCOL.md) · [현재 발표용 점수](../SCORECARD_RESULTS_20261201.md)

| 논문 | 발견 TP / FP / FN | 발견 P / R / F1 | 결과 충족률 | 주장 연결 / 2 | 설정 TP / FP / FN | 설정 P / R / F1 | 추가 호출 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [채용 콜백 현장실험](../../runs/presentation_eval_20261201/callback_audit/inspection.md) | 6 / 5 / 0 | 0.545 / 1.000 / 0.706 | 91.67–100.00% | 1.67–2.00 | 7 / 194 / 108 | 0.035 / 0.061 / 0.044 | 2 |
| [유럽 소설의 내면 묘사](../../runs/presentation_eval_20261201/novel_inner_life/inspection.md) | 3 / 3 / 0 | 0.500 / 1.000 / 0.667 | 100.00% | 1.33–2.00 | 8 / 57 / 37 | 0.123 / 0.178 / 0.145 | 2 |
| [Attention Is All You Need](../../runs/presentation_eval_20261201/attention/inspection.md) | 3 / 3 / 3 | 0.500 / 0.500 / 0.500 | 50.00% | 1.00 | 9 / 104 / 227 | 0.080 / 0.038 / 0.052 | 2 |
| [RARe](../../runs/presentation_eval_20261201/rare/inspection.md) | 6 / 2 / 0 | 0.750 / 1.000 / 0.857 | 100.00% | 1.83 | 79 / 204 / 229 | 0.279 / 0.256 / 0.267 | 2 |
| [Spatial Audio QA](../../runs/presentation_eval_20261201/audio/inspection.md) | 2 / 6 / 1 | 0.250 / 0.667 / 0.364 | 33.33–66.67% | 0.67–1.33 | 1 / 125 / 94 | 0.008 / 0.011 / 0.009 | 2 |
| [HLAS](../../runs/presentation_eval_20261201/hlas/inspection.md) | 3 / 2 / 0 | 0.600 / 1.000 / 0.750 | 80.00% | 1.67 | 36 / 89 / 140 | 0.288 / 0.205 / 0.239 | 2 |
| [CALM](../../runs/presentation_eval_20261201/calm/inspection.md) | 9 / 1 / 4 | 0.900 / 0.692 / 0.783 | 53.85% | 1.31 | 2 / 143 / 309 | 0.014 / 0.006 / 0.009 | 2 |
| [Pixels or Positions?](../../runs/presentation_eval_20261201/pixels/inspection.md) | 5 / 0 / 0 | 1.000 / 1.000 / 1.000 | 100.00% | 1.60 | 19 / 94 / 187 | 0.168 / 0.092 / 0.119 | 1 |
| [V-GEPF](../../runs/presentation_eval_20261201/marl/inspection.md) | 5 / 2 / 0 | 0.714 / 1.000 / 0.833 | 60.00% | 1.00 | 4 / 98 / 138 | 0.039 / 0.028 / 0.033 | 2 |
| **전체** | **42 / 24 / 8** | **0.636 / 0.840 / 0.724** | **71.80–74.80%** | **1.36–1.48** | **165 / 1108 / 1469** | **0.130 / 0.101 / 0.114** | **17** |

설정과 실험 발견은 논문 전체의 TP·FP·FN을 합산했다. 결과 충족률과 주장 점수는 실험별 동일 가중 평균이다. 미판정이 남은 경우 표시한 범위는 미판정에 최저점과 최고점을 각각 대입한 값이다.

## 설정 채점

정답은 원문에 명시된 설정 **804개**이며 공통 설정을 적용 실험에 펼치면 **1634건**이다. 실험을 일대일로 찾은 경우에 한정하면 P / R / F1은 **0.180 / 0.118 / 0.142**다. 설정명·값·단위·조건·출처를 함께 대조한다. 범위가 분명한 표기 차이와 명확한 묶음만 정규화했다. 불일치는 실제 오류, 적용 범위 불일치, 인용 불일치, 정답과 모델의 표현 차이를 포함한다.

RARe는 환경별 설정을 한 줄에 묶는 경우가 있었고, HLAS는 최댓값·최솟값을 같은 행에 적었다. 명시적으로 분리할 수 있는 값은 채점기가 분리한다. 한국어로 번역한 설정명, 조건 설명을 길게 붙인 경우, 원문의 여러 위치에서 같은 값이 확인되는 경우에도 미등록 표현 때문에 일치하지 않을 수 있다.

## 추가 호출

논리 호출 총 **92회** 중 **17회**는 추가 근거 확보 후 재분석이었다. 같은 실행의 최초 응답을 기준으로 보면 설정 TP는 **165 → 165**였다. 이 비교는 실제 추가 호출 전후의 기록에 근거한다. 추가 호출을 끈 독립 실행은 따로 수행하지 않았다.

## 판정 상태

- 채용 콜백 현장실험 · ECON-E02 review, ECON-E04 review. [실험 대응](../../runs/presentation_eval_20261201/callback_audit/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/callback_audit/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/callback_audit/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/callback_audit/evaluation/recheck_audit.json)
- 유럽 소설의 내면 묘사 · LIT-E03 review. [실험 대응](../../runs/presentation_eval_20261201/novel_inner_life/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/novel_inner_life/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/novel_inner_life/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/novel_inner_life/evaluation/recheck_audit.json)
- Attention Is All You Need · Judge 미판정 없음. [실험 대응](../../runs/presentation_eval_20261201/attention/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/attention/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/attention/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/attention/evaluation/recheck_audit.json)
- RARe · Judge 미판정 없음. [실험 대응](../../runs/presentation_eval_20261201/rare/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/rare/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/rare/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/rare/evaluation/recheck_audit.json)
- Spatial Audio QA · AUDIO-E01 judge_api_error. [실험 대응](../../runs/presentation_eval_20261201/audio/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/audio/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/audio/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/audio/evaluation/recheck_audit.json)
- HLAS · Judge 미판정 없음. [실험 대응](../../runs/presentation_eval_20261201/hlas/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/hlas/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/hlas/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/hlas/evaluation/recheck_audit.json)
- CALM · Judge 미판정 없음. [실험 대응](../../runs/presentation_eval_20261201/calm/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/calm/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/calm/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/calm/evaluation/recheck_audit.json)
- Pixels or Positions? · Judge 미판정 없음. [실험 대응](../../runs/presentation_eval_20261201/pixels/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/pixels/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/pixels/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/pixels/evaluation/recheck_audit.json)
- V-GEPF · Judge 미판정 없음. [실험 대응](../../runs/presentation_eval_20261201/marl/evaluation/alignment.json) · [설정 세부 점수](../../runs/presentation_eval_20261201/marl/evaluation/settings.json) · [Judge 집계](../../runs/archive/presentation_eval_20261201_judge/marl/judge/summary.json) · [추가 호출 전후](../../runs/presentation_eval_20261201/marl/evaluation/recheck_audit.json)

Spatial Audio QA의 AUDIO-E01은 Particle에서 429가 반복됐다. 같은 채점표로 원문을 대조한 Codex 보조 판정은 결과 2/7, 주장 연결 1/2였다. 표의 전체 점수는 Particle 판정만으로 산출했고, 이 보조 판정은 별도로 저장했다. [AUDIO-E01 원문 대조 판정](../../runs/archive/presentation_eval_20261201_judge/audio/AUDIO-E01_codex_review.json)

[전체 집계 JSON](../../runs/archive/presentation_eval_20261201_judge/summary.json)
