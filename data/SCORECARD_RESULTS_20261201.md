# 발표용 9편 재평가 · 2026-12-01

논문 9편의 정답 실험 50건을 기준으로 저장된 12월 1일 실행을 평가했다. Nemotron 3.5 Super VL로 분석했고, Codex가 주요 결과와 주장 연결을 원문과 대조해 직접 채점했다. 실험 발견과 재현 설정의 정밀도·재현율·F1은 코드로 계산했다. [채점 규약](EVALUATION_PROTOCOL.md) · [Codex 판정 기록](../runs/presentation_eval_20261201/codex_review/review.md)

| 논문 | 발견 TP / FP / FN | 발견 P / R / F1 | 결과 설명 | 주장 연결 / 2 | 설정 P / R / F1 | 추가 호출 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [채용 콜백 현장실험](../runs/presentation_eval_20261201/callback_audit/inspection.md) | 6 / 5 / 0 | 0.545 / 1.000 / 0.706 | 100.00% | 2.00 | 0.035 / 0.061 / 0.044 | 2 |
| [유럽 소설의 내면 묘사](../runs/presentation_eval_20261201/novel_inner_life/inspection.md) | 3 / 3 / 0 | 0.500 / 1.000 / 0.667 | 66.67% | 1.67 | 0.123 / 0.178 / 0.145 | 2 |
| [Attention Is All You Need](../runs/presentation_eval_20261201/attention/inspection.md) | 3 / 3 / 3 | 0.500 / 0.500 / 0.500 | 50.00% | 0.83 | 0.080 / 0.038 / 0.052 | 2 |
| [RARe](../runs/presentation_eval_20261201/rare/inspection.md) | 6 / 2 / 0 | 0.750 / 1.000 / 0.857 | 100.00% | 2.00 | 0.279 / 0.256 / 0.267 | 2 |
| [Spatial Audio QA](../runs/presentation_eval_20261201/audio/inspection.md) | 2 / 6 / 1 | 0.250 / 0.667 / 0.364 | 42.86% | 1.00 | 0.008 / 0.011 / 0.009 | 2 |
| [HLAS](../runs/presentation_eval_20261201/hlas/inspection.md) | 3 / 2 / 0 | 0.600 / 1.000 / 0.750 | 56.67% | 1.33 | 0.288 / 0.205 / 0.239 | 2 |
| [CALM](../runs/presentation_eval_20261201/calm/inspection.md) | 9 / 1 / 4 | 0.900 / 0.692 / 0.783 | 53.85% | 1.23 | 0.014 / 0.006 / 0.009 | 2 |
| [Pixels or Positions?](../runs/presentation_eval_20261201/pixels/inspection.md) | 5 / 0 / 0 | 1.000 / 1.000 / 1.000 | 100.00% | 1.80 | 0.168 / 0.092 / 0.119 | 1 |
| [V-GEPF](../runs/presentation_eval_20261201/marl/inspection.md) | 5 / 2 / 0 | 0.714 / 1.000 / 0.833 | 60.00% | 1.60 | 0.039 / 0.028 / 0.033 | 2 |
| **전체** | **42 / 24 / 8** | **0.636 / 0.840 / 0.724** | **69.97%** | **1.48** | **0.130 / 0.101 / 0.114** | **17** |

결과 설명과 주장 연결은 정답 실험별 동일 가중 평균이다. 에이전트가 찾은 42건은 원문과 대조했고, 누락한 8건은 0점으로 넣었다. 설정은 출처가 있는 정답 804개를 적용 실험마다 펼쳐 1,634건을 대조했다. 조건별 값을 묶어 출력하거나 이름·출처를 다르게 표기한 경우도 설정 점수에 영향을 줬다. 발견과 설정의 P/R/F1은 건수를 합산한 micro 지표다.

전체 논리 호출 92회 중 17회가 근거 재확인 후 재분석이었다. 같은 실행의 최초 응답과 최종 응답을 비교한 설정 정답 수는 165건으로 같았다.

[전체 실행 집계](../runs/presentation_eval_20261201/summary.json) · [Codex 직접 채점 집계](../runs/presentation_eval_20261201/codex_review/summary.json) · [이전 자동 채점](archive/SCORECARD_RESULTS_20261201_PARTICLE.md)
