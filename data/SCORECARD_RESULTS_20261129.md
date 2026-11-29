# 논문별 채점표와 자동 채점 검증

이 문서의 점수는 11월 29일 채점표를 적용한 기록이다. 그때 사용한 채점표는 각 논문 폴더의 `archive/scorecard_before_criteria_audit.json`에 보관한다. 11월 30일 규칙과 새 기준은 별도 자료에서 확인할 수 있다. [319개 기준 개정 기록](CRITERIA_AUDIT_20261130.md)

2026-11-29. 기존 Agent 실행에 보관된 PDF-only 출력을 사용했다. 전체 실험 목록은 검토한 1:1 대응을 바탕으로 코드에서 P/R/F1을 계산했다. 결과·설정·주장 연결은 논문마다 통과 조건에 대조하고, `particle-ai/particle-1:free`의 판정과 실제 출력 문장 및 PDF 출처를 저장했다. 모든 채점표와 실험 대응은 팀원 교차 검토 전 초안이다.

[채점 규약](EVALUATION_PROTOCOL.md) · [Judge 프롬프트](../prompts/scorecard_judge_system.txt) · [채점 코드](../src/paper_pipeline/judge_scorecard.py)

## 논문별 정답과 채점 조건

채점표의 `experiments`에서 실험 질문과 비교 설계, 포함 범위, 기준별 정답 `pass_if`, 0점 조건 `zero_if`, PDF 근거를 확인할 수 있다. 일부 기준은 여러 실험에 적용한다. 표의 기준 개수는 중복 적용을 세지 않는다.

| 논문 | 정답 실험 | 기준 | 채점표 | 실제 출력 채점 |
|---|---:|---:|---|---|
| V-GEPF | 4 | 25 | [JSON](marl/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/marl/summary.json) |
| Domain Adaptation of VLM | 9 | 40 | [JSON](adapt/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/adapt/summary.json) |
| Spatial Audio QA | 2 | 20 | [JSON](audio/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/audio/summary.json) |
| HLAS | 3 | 30 | [JSON](hlas/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/hlas/summary.json) |
| CALM | 8 | 52 | [JSON](calm/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/calm/summary.json) |
| Player-aware EPV | 11 | 45 | [JSON](epv/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/epv/summary.json) |
| InternVideo2 | 22 | 82 | [JSON](intern/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/intern/summary.json) |
| Pixels or Positions | 5 | 28 | [JSON](pixels/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/pixels/summary.json) |
| Universal Soccer | 5 | 25 | [JSON](unisoccer/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/unisoccer/summary.json) |
| Soccer-CLIP | 6 | 25 | [JSON](soccerclip/archive/scorecard_before_criteria_audit.json) | 동일 판본 로컬 PDF와 SHA 연결 대기 |
| 이름 신호와 면접 연락률 | 4 | 15 | [JSON](callback_audit/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/callback_audit/summary.json) |
| 유럽 소설의 내면 묘사 | 3 | 10 | [JSON](novel_inner_life/archive/scorecard_before_criteria_audit.json) | [결과](../runs/scorecard_eval_20261129/split_sources/novel_inner_life/summary.json) |
| 합계 | 82 | 397 | | |

## HLAS 실험 1의 실제 채점

Agent는 명목 재진입 문제에서 HLAS-Control이 31.05°, NLP가 32.19°였다고 썼다. 같은 출력에 “생성 속도는 딥 RL이 NLP보다 약 30,000배 빠르다”라는 문장도 있었다. PDF 11쪽의 `p011_b047`에 따르면 0.001초는 정책 평가 1회이고, 30초는 NLP로 전체 궤적을 푸는 시간이다.

| 채점 기준 | 점수 | 이유 |
|---|---:|---|
| 결과의 위도·NLP 대비 성능 | 2/2 | 조건과 수치를 보존했다. |
| 두 시간의 측정 단위 | 0/1 | 시간 비교의 작업 단위를 보존하지 않았다. |
| NLP 솔버 | 1/1 | Pyomo/IPOPT를 해당 비교에 연결했다. |
| 주장 연결의 세부 조건 | 2/3 | 성능과 방법의 관계는 설명했지만 속도를 과장했다. |
| 역할 0–2점 | 1/2 | 실험이 주장을 뒷받침하는 연결은 있으나 필수 범위 제약을 위반했다. |

Judge는 `A002`의 속도 문장을 두 감점 조건의 위반으로 확인했다. 코드가 시간과 역할의 해당 조건을 0점으로 반영했다. 위도 성능의 별도 기준은 영향을 받지 않았다. [실제 판정과 출처](../runs/scorecard_eval_20261129/split_sources/hlas/HLAS-E01.json)

## 채점 범위

실험 발견 점수는 기존 예측과 대응에서 재계산했다. 이후 각 문서의 저장된 분석에 새 채점표를 적용했다. 저장된 Agent 실행에는 복구 실행도 포함되어 있어 모델·리트라이 조건의 통제 비교에는 해당하지 않는다. 결과와 설정은 명시된 기준의 충족률로 해석한다. 기준 밖의 모든 사실에 대한 정밀도나 재현율까지 측정한 것은 아니다.

## 저장된 Agent 출력에 적용한 결과

11편의 정답 실험 76개에 적용했다. 실제 분석 59개 중 52개는 모든 조건을 확정했고 7개는 적어도 한 조건이 미판정이다. 실험 16개는 목록에서 빠졌고 1개는 유효한 분석이 없어 0점으로 포함했다. 공급자 공유 한도의 HTTP 429는 같은 모델과 입력으로 실패 항목만 다시 호출했고 최종적으로 13개를 복구했다.

각 셀은 **획득 점수 / 확정한 항목의 최대 점수**다. 괄호는 미판정 항목 개수다. 역할의 미판정은 최대 2점의 실험 1개를 뜻한다. 실험 발견 F1은 일대일 대응으로 계산했다.

| 논문 | TP / FP / FN | 발견 F1 | 결과 설명 | 재현 설정 | 연결 세부 기준 | 역할 0–2 |
|---|---:|---:|---:|---:|---:|---:|
| Domain Adaptation | 6 / 0 / 3 | 0.800 | 9/13 | 8/20 | 8/11 | 12/18 |
| Spatial Audio QA | 2 / 9 / 0 | 0.308 | 5/9 | 7/8 | 2/3 | 3/4 |
| 이름 신호와 면접 연락률 | 4 / 3 / 0 | 0.727 | 3/5 | 3/4 (1) | 4/5 | 6/6 (1) |
| CALM | 5 / 0 / 3 | 0.769 | 11/18 | 15/20 | 10/16 | 10/16 |
| Player-aware EPV | 7 / 0 / 4 | 0.778 | 9/14 (1) | 10/17 | 6/12 (1) | 9/20 (1) |
| HLAS | 3 / 0 / 0 | 1.000 | 9/10 (2) | 6/7 (2) | 6/7 (2) | 1/2 (2) |
| InternVideo2 | 17 / 2 / 5 | 0.829 | 22/30 | 20/44 | 15/24 | 26/44 |
| V-GEPF | 4 / 1 / 0 | 0.889 | 7/7 | 11/12 | 6/6 | 8/8 |
| 유럽 소설의 내면 묘사 | 3 / 0 / 0 | 1.000 | 2/2 (1) | 4/4 | 2/2 (1) | 4/4 (1) |
| Pixels or Positions | 5 / 0 / 0 | 1.000 | 11/11 | 16/20 (1) | 6/7 | 9/10 |
| Universal Soccer | 4 / 3 / 1 | 0.667 | 8/9 | 4/15 | 6/7 | 8/10 |

위 표는 첫 요청이 API에서 실패했을 때만 재호출 결과를 반영했다. 첫 판정·재시도·미판정 근거를 찾을 수 있도록 최종 요약의 각 행에 사용한 실행 경로를 기록했다. [최종 결과 JSON](../runs/scorecard_eval_20261129/summary.json)

구조 검증과 로컬 테스트 29개를 통과했다. 사람과의 일치도, 실험 경계 적절성, 그리고 실험 간 공통 설정 회수는 추가 검토 대상이다. HLAS와 CALM은 기준을 다듬는 데 사용한 개발 사례다.
