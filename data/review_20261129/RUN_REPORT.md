# PDF-only 파이프라인 실행 및 출력 평가

2026-11-29. 논문별 정답과 채점 조건은 [정답 문서](ANSWER_KEY.md)에 있다. 10편 중 판본 파일이 확인된 9편을 현재 Agent v2로 새로 실행했다. 기본 모델은 OpenRouter의 `nvidia/nemotron-3.5-super-vl:free`다. PDF만 제공했고 동일 설정으로 실험 상한 32, 초기 페이지 이미지 최대 3장, 논문당 추가 확인 최대 1회, 모델 출력 한도 6,500토큰을 사용했다. 이 배치의 설정 및 기준 해시는 [configuration.json](../../runs/dataset_eval_20261129/configuration.json)에 저장했다.

표의 실험 발견 점수는 유효한 목록의 예측과 정답을 PDF 근거로 일대일 대조한 결과다. 결과·역할·설정은 출력에 있는 설명, 수치, 조건 및 인용을 확인해 assistant가 각 기준을 0/1로 판정했다. 근거가 주장을 뒷받침해야 하고 같은 출력의 결론이 수치와 충돌하면 관련 기준을 감점했다. 사람 교차 검토는 남아 있다.

## 새 실행 결과

| 논문 | 정답 실험 | TP/FP/FN | P / R / F1 | 결과 기준 | 역할 기준 | 설정 기준 | 실행 상태 |
|---|---:|---:|---:|---:|---:|---:|---|
| [Spatial Audio QA](../../runs/dataset_eval_20261129/audio/evaluation/evaluation.json) | 2 | 0/0/2 | — / 0.000 / 0.000 | 0/9 | 0/3 | 0/8 | 목록 JSON 잘림 |
| [V-GEPF](../../runs/dataset_eval_20261129/marl/evaluation/evaluation.json) | 4 | 4/1/0 | 0.800 / 1.000 / 0.889 | 3/7 | 1/6 | 6/12 | 대응 분석 2개 완료, 추가 2개 HTTP 429 |
| [Domain Adaptation](../../runs/dataset_eval_20261129/adapt/evaluation/evaluation.json) | 9 | 0/0/9 | — / 0.000 / 0.000 | 0/13 | 0/11 | 0/20 | 목록 JSON 잘림 |
| [InternVideo2](../../runs/dataset_eval_20261129/intern/evaluation/evaluation.json) | 22 | 0/0/22 | — / 0.000 / 0.000 | 0/30 | 0/24 | 0/44 | 목록 호출 HTTP 429 |
| [Universal Soccer](../../runs/dataset_eval_20261129/unisoccer/evaluation/evaluation.json) | 5 | 4/3/1 | 0.571 / 0.800 / 0.667 | 2/9 | 3/7 | 2/15 | 대응 분석 2개 완료, 1개 확대 실패, 1개 HTTP 429 |
| [Pixels or Positions](../../runs/dataset_eval_20261129/pixels/evaluation/evaluation.json) | 5 | 0/0/5 | — / 0.000 / 0.000 | 0/11 | 0/7 | 0/21 | 목록 JSON 잘림 |
| [Player-aware EPV](../../runs/dataset_eval_20261129/epv/evaluation/evaluation.json) | 11 | 0/0/11 | — / 0.000 / 0.000 | 0/15 | 0/13 | 0/17 | 목록 호출 HTTP 429 |
| [HLAS](../../runs/dataset_eval_20261129/hlas/evaluation/evaluation.json) | 3 | 0/0/3 | — / 0.000 / 0.000 | 0/12 | 0/9 | 0/9 | 목록 JSON 잘림 |
| [CALM](../../runs/dataset_eval_20261129/calm/evaluation/evaluation.json) | 8 | 5/0/3 | 1.000 / 0.625 / 0.769 | 4/18 | 4/16 | 10/20 | 대응 분석 2개 완료, 추가 3개 HTTP 429 |
| [Soccer-CLIP 정답](../soccerclip/inventory_reference.json) | 6 | — | — | — | — | — | 동일 판본 PDF 다운로드 실패로 실행 대기 |

전체 9편, 69개 정답 실험에서 **TP 13, FP 4, FN 56**, micro P/R/F1 **0.765 / 0.188 / 0.302**, macro F1 **0.258**다. 목록이 없는 실패 실행은 빈 예측으로 집계했다. 빈 목록의 precision은 분모가 0이라 표에 —로 표시했다. 유효 목록이 나온 3편으로 범위를 좁히면 17개 정답 실험에서 TP 13, FP 4, FN 4로 P/R/F1이 모두 **0.765**다.

내용 점수의 분모는 criterion 적용 건수다. 한 기준이 여러 실험에 걸치면 각 적용 실험에 대해 판정한다. 논문 공통 설정은 근거와 올바른 적용 범위가 명시되면 한 번 보고한 내용을 인정한다. 근거를 확인한 잠정 분석도 내용 점수에 포함했다. Universal Soccer의 확대 요청 실패 1건은 잠정 분석으로 집계했다.

| 평가 대상 | 9편 전체 | 대응하고 채점할 분석이 있었던 실험만 |
|---|---:|---:|
| 결과 설명 | 9/124 | 9/15 |
| 논문 내 역할 기준 | 8/96 | 8/11 |
| 재현 설정 | 18/166 | 18/29 |
| 실험별 역할 0–2점 | 10/138 | 10/14 |

기본 모델 호출은 26건으로 HTTP 200이 15건, HTTP 429가 11건이었다. 4편은 HTTP 200을 받았지만 실험 목록에서 페이지 번호가 반복돼 출력 한도에 닿았다. 2편은 목록 호출에서 HTTP 429가 반환됐다. 무료 요청 잔여량은 실행 중 0에 도달했다. 9편 중 목록과 그에 따른 분석 호출을 전부 완료한 논문은 0편이다. 대응된 분석 6개가 완료됐고 1개는 확대가 실패한 잠정 분석이다.

## 출력에서 확인한 사례

- **V-GEPF.** 비교 설계 4개를 모두 찾았다. Fig. 5의 잠재함수 곡선을 별개 실험으로 추가해 FP가 1개였다. 주 비교의 표본 예산과 스킬 재선택 주기를 찾았다. ρ=0.5 옆에 붙인 근거는 월드컵 xT 계산을 설명하는 블록이었다. 적응형 스킬 선택의 균형성도 올바른 결과 방향을 언급했지만 adaptive Fig. 4(b) 근거가 빠졌다. [원출력](../../runs/dataset_eval_20261129/marl/inspection.md) · [일대일 대응](../../runs/dataset_eval_20261129/marl/evaluation/alignment.json)
- **Universal Soccer.** Table 2의 이벤트 분류와 해설 생성을 합쳐 해설 생성이 독립 발견에서 FN이었다. 사전학습 데이터 구성이 다른 84.0%와 55.9%를 핵심 결과에서 한 조건처럼 비교했다. 상세 결과 필드에는 SN-only 82.5%와 55.9%가 들어 있었다. 파울 분석은 Max 0.70과 Mean 0.53을 전사했지만 요약에서 Max 0.70이 baseline 0.69에 못 미친다고 썼다. 확대 도구 요청은 실제 PDF 좌표 범위를 벗어났다. [원출력](../../runs/dataset_eval_20261129/unisoccer/inspection.md) · [일대일 대응](../../runs/dataset_eval_20261129/unisoccer/evaluation/alignment.json)
- **CALM.** ASE 대비 생성 제어 78% 대 35%, 사람 평가 자극 구성 및 Heading의 스타일/방향 점수를 복원했다. Heading과 FSM Location/Strike를 합쳐 FSM이 FN이었다. 장기 기술 전환과 latent 보간도 누락됐다. 생성 다양성에는 ASE 18.6±0.4를 쓰고 동시에 요약에서 ASE 표준편차를 누락으로 보고했다. 이는 현재 선택한 세부 정답 밖에서 관찰한 부정확한 주장이다. [원출력](../../runs/dataset_eval_20261129/calm/inspection.md) · [일대일 대응](../../runs/dataset_eval_20261129/calm/evaluation/alignment.json)

## 별도 복구와 저장된 개발 출력

Spatial Audio는 같은 실행 설정에서 모델만 `particle-ai/particle-1:free`로 바꾼 별도 복구 실행을 했다. P/R/F1은 **0.333 / 0.500 / 0.400**이다. 주 마스킹×thinking 비교를 찾았고 BAT와 지연시간을 중복 설계로 분리했다. 합성 QA에 대한 사람 평가를 놓쳤다. 분석 응답 2개는 유효한 JSON이 아니었고 1개는 HTTP 429였다. [복구 원출력](../../runs/dataset_eval_20261129/recovery_particle/audio/inspection.md) · [복구 채점](../../runs/dataset_eval_20261129/recovery_particle/audio/evaluation/evaluation.json)

오늘 호출이 막힌 경우와 성공한 분석의 품질을 함께 비교할 수 있도록 이전 v2의 HLAS/CALM 원출력도 같은 기준으로 채점했다. 아래 결과는 기존 저장 출력이다.

| 논문 | 발견 P/R/F1 | 결과 기준 | 역할 기준 | 설정 기준 | 역할 0–2점 |
|---|---:|---:|---:|---:|---:|
| [HLAS](../../runs/dataset_eval_20261129/prior_outputs/hlas/evaluation.json) | 1.000 / 1.000 / 1.000 | 2/12 | 1/9 | 0/9 | 1/6 |
| [CALM](../../runs/dataset_eval_20261129/prior_outputs/calm/evaluation.json) | 0.857 / 0.750 / 0.800 | 13/18 | 11/16 | 15/20 | 11/16 |

HLAS 이전 목록은 3개를 다 찾았지만 원래 출력의 2개 분석 JSON이 유효하지 않았다. 남은 1개 분석은 위도를 정확히 읽었고, 0.001초가 네트워크 입력 1회 평가라는 뜻을 분명히 쓰지 않아 시간 비교 기준을 놓쳤다. CALM 이전 출력은 논문 전체에서 더 많은 분석을 완료했지만 FSM 독립 발견과 latent 보간이 빠졌고 사람 평가 생성 정확도를 중복 항목으로 세었다. [HLAS 이전 출력](../../runs/hlas_evaluation/inspection.md) · [CALM 이전 출력](../../runs/calm_evaluation/inspection.md)

## 검토 파일

- [실험별 정답·세부 criterion·근거](ANSWER_KEY.md)
- [전체 실행 점수 JSON](../../runs/dataset_eval_20261129/evaluation_summary.json)
- [공통 채점 규약](../EVALUATION_PROTOCOL.md)

새 실행 점수에는 호출 제한과 JSON 검증 실패가 반영된다. 유효한 분석만의 점수는 7개 실험에서 나온 조건부 진단이다. 같은 PDF와 요청을 쓴 HLAS 이전 목록은 유효했고 이번에는 페이지 번호 반복으로 실패했다. 출력의 안정성과 논문 내용 추출을 별개로 볼 근거다. 이번 평가의 판단과 실험 경계는 assistant 기준이므로 발표 수치로 확정하기 전 사람이 어려운 대응과 오류를 교차 검토할 수 있다.
