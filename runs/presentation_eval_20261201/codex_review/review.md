# Codex 직접 채점 · 발표용 9편 50건

2026-12-01 재실행의 저장 출력과 기존 채점표를 사용했다. Codex가 출력을 원문 근거와 직접 대조하고, 코드는 판정과 출처를 검증해 점수를 집계했다. Particle 판정은 이 점수에 반영하지 않았다. 기존 실험 대응표에 따라 발견한 42건을 채점했고, 발견하지 못한 8건은 0점으로 포함했다.

| 논문 | 직접 검토 / 전체 | 주요 결과 충족률 | 주장 연결 / 2 |
| --- | ---: | ---: | ---: |
| [Attention Is All You Need](attention/review.json) | 3 / 6 | 50.00% | 0.83 |
| [Spatial Audio QA](audio/review.json) | 2 / 3 | 42.86% | 1.00 |
| [채용 콜백 현장 실험](callback_audit/review.json) | 6 / 6 | 100.00% | 2.00 |
| [CALM](calm/review.json) | 9 / 13 | 53.85% | 1.23 |
| [HLAS](hlas/review.json) | 3 / 3 | 56.67% | 1.33 |
| [V-GEPF](marl/review.json) | 5 / 5 | 60.00% | 1.60 |
| [유럽 소설의 내면 묘사](novel_inner_life/review.json) | 3 / 3 | 66.67% | 1.67 |
| [Pixels or Positions?](pixels/review.json) | 5 / 5 | 100.00% | 1.80 |
| [RARe](rare/review.json) | 6 / 6 | 100.00% | 2.00 |
| **전체** | **42 / 50** | **69.97%** | **1.48** |

두 점수 모두 정답 실험별 동일 가중 평균이다. 원문과 직접 대조한 42건의 세부 판정과 8건의 누락 점수를 합하면 결과 기준 81개 중 54개, 주장 연결 세부 기준 52개 중 34개가 통과다. 주장 연결의 실험별 점수는 기본 연결과 세부 조건을 합쳐 0–2점으로 계산했다.

## 주요 판정 근거

- HLAS 표 II의 35.26과 29.38은 HLAS-Control 및 Baseline PPO의 평균 비할인 보상이다. 에이전트는 종단 오차로 표시했다. 명목 재진입 비교에서는 0.001초가 정책 입력 한 번의 평가 시간이라는 단위도 빠졌다. [실험별 판정](hlas/review.json)
- CALM 표 2는 Heading의 스타일·방향 점수와 FSM의 Location·Strike 점수를 보고한다. 에이전트는 두 실험에서 시연의 의미를 설명했으나 해당 점수를 추출하지 못했다. [실험별 판정](calm/review.json)
- V-GEPF의 counterattack Easy 곡선은 학습 도중 교차한다. 최종 우위는 맞지만 학습 내내 V-GEPF가 앞섰다는 설명은 원문 그림과 어긋난다. [실험별 판정](marl/review.json)
- Spatial Audio QA는 6.19초와 2.36초의 지연 및 전체 정확도 수치를 맞췄다. 원문 본문과 표의 불일치와 음원 겹침 조건의 동률은 빠졌다. [실험별 판정](audio/review.json)

이 점수는 Codex의 직접 판정이다. 사용자 판정과의 일치도는 측정하지 않았다. [전체 집계 JSON](summary.json)
