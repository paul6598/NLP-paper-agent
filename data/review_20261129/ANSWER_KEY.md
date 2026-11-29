# 논문별 평가데이터와 정답

논문 한 편의 본문과 부록 PDF를 Agent에 입력한다. 평가자는 아래 실험 목록과 세부 기준을 사용한다. 실험 ID, 질문, 정답, 근거 페이지와 개수는 채점 자료다.

실험을 별개로 세는 기준은 독립적인 비교 설계다. 같은 설계의 지표, 조건별 결과, 본문과 부록의 반복은 함께 연결한다. 근거 페이지는 인쇄된 페이지 번호 대신 PDF 첫 페이지부터 센 번호다.

| 평가 대상 | 지표와 계산 |
|---|---|
| 전체 실험 발견 | 정답과 예측을 비교 질문, 조건, 절차, 근거로 일대일 대응한다. Precision = TP/(TP+FP), Recall = TP/(TP+FN), F1 = 2TP/(2TP+FP+FN). 중복 예측은 FP, 누락은 FN. 한 예측에 여러 설계를 합치면 가장 명확한 한 설계와 대응한다. |
| 중요 결과 설명 | 각 criterion에서 요구한 결과, 대상, 조건과 근거가 맞으면 1점이다. 결과 설명 점수는 충족 criterion 수를 적용 criterion 수로 나눈다. |
| 논문 내 역할 | 동일한 0/1 criterion을 채점한다. 실험별로 별도 0–2점도 기록한다. 0은 누락·틀린 연결, 1은 관련 주장/방법과 연결했으나 근거·범위가 불완전, 2는 관련성·근거·범위를 충족한 경우다. |
| 보고된 재현 설정 | 값·단위·조건 및 근거를 기준별 0/1로 채점한다. 공통 설정의 적용 범위를 확인한다. |
| 실행 실패 | 추론을 시도했으나 결과 목록이 유효하지 않으면 빈 예측으로 집계한다. 정답 실험의 누락 및 유효한 분석의 부재는 해당 실험의 end-to-end 요건에 0점으로 들어간다. 조건부 점수는 유효한 대응 분석의 분모를 별도로 명시한다. |

결과와 설정 점수의 모집단은 여기 적은 기준이다. 발견 F1, 결과 충족률, 역할 점수, 설정 충족률을 각각 보고한다. 같은 criterion이 여러 실험에 적용되면 적용 실험마다 기록한다. 같은 비교를 직접 요구하는 복수 실험 기준은 필요한 비교 양쪽의 근거를 대조한다.

모든 정답은 assistant가 작성한 검토용 초안이다. HLAS/CALM은 개발에 사용한 논문이다. EPV의 synthetic-policy 항목은 짧게 보고된 실험이라 경계 검토 대상으로 표시했다. Soccer-CLIP의 PDF 판본 연결 상태는 아래 표에 별도로 표시했다.

| 논문 | 목록 정답 | 평가 문항 | 세부 기준 | PDF 상태 |
|---|---:|---:|---:|---|
| Spatial Audio QA | 2 | 11 | 20 | 판본 연결 |
| V-GEPF | 4 | 14 | 25 | 판본 연결 |
| Domain Adaptation of VLM | 9 | 29 | 40 | 판본 연결 |
| InternVideo2 | 22 | 69 | 82 | 판본 연결 |
| Universal Soccer | 5 | 17 | 25 | 판본 연결 |
| Soccer-CLIP | 6 | 19 | 25 | 웹 원문 검토 · 실행용 파일 대기 |
| Pixels or Positions | 5 | 17 | 28 | 판본 연결 |
| Player-aware EPV | 11 | 35 | 45 | 판본 연결 |
| HLAS | 3 | 13 | 30 | 판본 연결 |
| CALM | 8 | 26 | 52 | 판본 연결 |

아래 각 논문에서 실험 질문과 정답을 먼저 보고, 그 실험을 평가하는 세부 criterion을 확인할 수 있다. 여러 실험에 걸친 공통 문항은 표에 한 번씩 표시했다.

## Spatial Audio QA

[실험 목록](../audio/inventory_reference.json) · [채점 기준 JSONL](../audio/evaluation_draft.jsonl) · [원문 출처와 검토](../audio/review.md) · [PDF](../audio/paper.pdf)

### AUDIO-E01 음원 마스킹과 Thinking이 공간음향 QA 결과에 어떤 영향을 주는가?

비교 조건은 BAT, NoMask/AGM/GT, Thinking/Non-Thinking. 평가 대상은 합성 동적 공간음향 QA. 동일 평가에서 질문형식·겹침·관련 음원수로 정확도를 나누고 reasoning/rationale 및 오류 유형을 분석한다. 본문 평균 지연시간을 부가 측정으로 보존.

근거는 PDF p.6 §5–6, PDF p.7 Tables 3–5 및 latency, PDF p.8 Table 6, PDF p.16 Tables 7–8, PDF p.17 Tables 9–10, PDF p.21 Table 10 계속. Tables 3–9는 같은 masking×thinking 비교의 outcomes/breakdowns. Table 10은 선택 사례. 별도 지연시간 벤치마크 설계가 없어 latency도 여기에 연결.

- **결과 설명 정답** Thinking 전체 정확도 NoMask 54.3, AGM 55.0, GT 56.1%. 조건별 예외를 보존. Table 7의 rationale 평균은 Thinking에서 NoMask 4.156, AGM 4.168, GT 4.179이며 non-thinking보다 항상 높지는 않음.
- **논문 내 역할 정답** query-relevant 분리가 공간 추론을 돕는다는 §7 결론에 조건별 정확도를 연결하고, 모든 조건의 개선이나 진정한 reasoning 인과를 단정하지 않음.
- **재현 설정 정답** §5.2의 학습률·10 epochs·4 A100 설정과 inference-time AGM 마스킹을 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.8 §7 Conclusion 및 Limitations.

평가 문항 `AUDIO-02`, `AUDIO-03`, `AUDIO-04`, `AUDIO-05`, `AUDIO-06`, `AUDIO-07`, `AUDIO-L01`, `AUDIO-FULL-01-R-RATIONALE`

### AUDIO-E02 합성 Spatial AQA 데이터의 품질은 사람이 보기에 어떠한가?

비교 조건은 Answer Accuracy, Reasoning Quality, Groundedness. 평가 대상은 200 randomly selected synthesized QA samples. 사람이 QA 품질을 1–5 척도로 평가한 데이터 검증.

근거는 PDF p.4 §3.1.3, Table 1. 데이터 크기 통계가 아니라 별도 표본과 평가자를 둔 품질 검증이므로 포함. 주 masking×thinking 모델 평가와 분리.

- **결과 설명 정답** Answer Accuracy4.93, Reasoning Quality4.94, Groundedness4.97은 1–5 점수이며 93/94/97% 정확도가 아님.
- **논문 내 역할 정답** 합성 질문/답변의 answerability·reasoning·grounding 품질을 뒷받침. 모델 평가용 GPT-5-mini judge와 구별.
- **재현 설정 정답** 200개 무작위 표본, 사람 평가,1–5 higher-is-better 척도.

논문 내 역할을 확인할 추가 근거는 PDF p.4 §3.1.3, Table 1.

평가 문항 `AUDIO-FULL-02-R`, `AUDIO-FULL-02-S`, `AUDIO-FULL-02-L`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `AUDIO-02-C01` | AUDIO-E01 | Thinking−Non-Thinking 기준 Yes/No 72.1−72.6=−0.5%p, Open-Ended 41.0−41.2=−0.2%p, Multiple-Choice 53.1−50.4=+2.7%p | PDF p.7 Table 3의 두 NoMask 열 및 ‘Thinking over non-thinking’ 단락 |
| 결과 설명 · `AUDIO-02-C02` | AUDIO-E01 | 본문의 Yes/No와 Open-Ended 소폭 개선 서술은 표와 방향이 다르고, MCQ 개선은 표와 일치 | PDF p.7 Table 3의 두 NoMask 열 및 ‘Thinking over non-thinking’ 단락 |
| 결과 설명 · `AUDIO-03-C01` | AUDIO-E01 | No overlap에서 NoMask 55.0%, AGM 56.4%, GT 57.9%로 각각 +1.4%p, +2.9%p | PDF p.7 Table 4 두 행 및 ‘Accuracy by overlap’ 단락 |
| 결과 설명 · `AUDIO-03-C02` | AUDIO-E01 | Overlap에서 NoMask와 AGM 모두 53.7%, GT는 54.3%로 +0.6%p. 이 조건의 AGM은 NoMask와 동률 | PDF p.7 Table 4 두 행 및 ‘Accuracy by overlap’ 단락 |
| 결과 설명 · `AUDIO-04-C01` | AUDIO-E01 | 평균 추론 시간은 Thinking 6.19초, Non-Thinking 2.36초로 약 2.6배 | PDF p.7 ‘Thinking over non-thinking’ 마지막 단락 |
| 결과 설명 · `AUDIO-04-C02` | AUDIO-E01 | 이는 논문에서 보고한 평균 추론 시간이며 질문 유형마다 같은 배율이라고 추정할 수 없음 | PDF p.7 ‘Thinking over non-thinking’ 마지막 단락 |
| 재현 설정 · `AUDIO-05-C01` | AUDIO-E01 | 공간 오디오 인코더 5e−6 | PDF p.6 §5.2 Experiment Setup |
| 재현 설정 · `AUDIO-05-C02` | AUDIO-E01 | Q-former projection 1e−4 | PDF p.6 §5.2 Experiment Setup |
| 재현 설정 · `AUDIO-05-C03` | AUDIO-E01 | Qwen3 4B Thinking LLM 2e−5 | PDF p.6 §5.2 Experiment Setup |
| 재현 설정 · `AUDIO-06-C01` | AUDIO-E01 | 4개 NVIDIA A100 GPU, 모델 병렬 분산 학습, 10 epochs | PDF p.6 §5.2 Experiment Setup |
| 재현 설정 · `AUDIO-07-C01` | AUDIO-E01 | 프레임 점수 threshold 0.8 | PDF p.6 AGM temporal event boundaries와 fallback 설명 |
| 재현 설정 · `AUDIO-07-C02` | AUDIO-E01 | 0.3초 median filter로 경계를 정제 | PDF p.6 AGM temporal event boundaries와 fallback 설명 |
| 재현 설정 · `AUDIO-07-C03` | AUDIO-E01 | 검출한 구간 밖 파형을 0으로 만들고 경계 검출 실패 시 마스킹을 적용하지 않음 | PDF p.6 AGM temporal event boundaries와 fallback 설명 |
| 논문 내 역할 · `AUDIO-L01-C01` | AUDIO-E01 | query-relevant 음원을 분리하면 공간 추론을 돕는다는 결론에 Table 4의 조건별 정확도를 연결 | PDF p.8 §7 Conclusion 및 Limitations, PDF p.7 Table 4 |
| 논문 내 역할 · `AUDIO-L01-C02` | AUDIO-E01 | No-overlap의 AGM +1.4%p 및 GT +2.9%p와 달리 overlap에서 AGM은 NoMask와 동률이므로 모든 조건의 엄격한 개선으로 확대하지 않음 | PDF p.8 §7 Conclusion 및 Limitations, PDF p.7 Table 4 |
| 결과 설명 · `AUDIO-FULL-02-R-C01` | AUDIO-E02 | Answer Accuracy4.93, Reasoning Quality4.94, Groundedness4.97은 1–5 점수이며 93/94/97% 정확도가 아님. | PDF p.4 §3.1.3, Table 1 |
| 재현 설정 · `AUDIO-FULL-02-S-C01` | AUDIO-E02 | 200개 무작위 표본, 사람 평가,1–5 higher-is-better 척도. | PDF p.4 §3.1.3, Table 1 |
| 논문 내 역할 · `AUDIO-FULL-02-L-C01` | AUDIO-E02 | 합성 질문/답변의 answerability·reasoning·grounding 품질을 뒷받침. 모델 평가용 GPT-5-mini judge와 구별. | PDF p.4 §3.1.3, Table 1 |
| 결과 설명 · `AUDIO-FULL-01-R-RATIONALE-C01` | AUDIO-E01 | Thinking 전체 정확도 NoMask 54.3, AGM 55.0, GT 56.1%. 조건별 예외를 보존. | PDF p.6 §5–6, PDF p.7 Tables 3–5 및 latency, PDF p.8 Table 6, PDF p.16 Tables 7–8, PDF p.17 Tables 9–10, PDF p.21 Table 10 계속 |
| 결과 설명 · `AUDIO-FULL-01-R-RATIONALE-C02` | AUDIO-E01 | Table 7의 rationale 평균은 Thinking에서 NoMask 4.156, AGM 4.168, GT 4.179이며 non-thinking보다 항상 높지는 않음. | PDF p.6 §5–6, PDF p.7 Tables 3–5 및 latency, PDF p.8 Table 6, PDF p.16 Tables 7–8, PDF p.17 Tables 9–10, PDF p.21 Table 10 계속 |

## V-GEPF

[실험 목록](../marl/inventory_reference.json) · [채점 기준 JSONL](../marl/evaluation_draft.jsonl) · [원문 출처와 검토](../marl/review.md) · [PDF](../marl/paper.pdf)

### MARL-E01 11v11에서 V-GEPF는 다른 MARL 방법보다 어떤 정책과 승률을 얻는가?

비교 조건은 V-GEPF, MAPPO-xT, MAPPO, IPPO, HAPPO. 평가 대상은 GRF 11v11 easy/hard. 11명 agent를 훈련하여 승률 학습곡선을 비교. 정책 스타일·선택한 한 run의 potential trace·플레이 시각화를 보조 분석으로 연결.

근거는 PDF p.5 §5.1, PDF p.6 §5.2–5.3, Figs. 3–5, PDF p.7 §5.5, Fig. 6. §5.3은 선택한 주 학습 run의 계측이며 새 훈련 조건을 도입하지 않아 supporting view. Fig. 6은 주 정책의 예시.

- **결과 설명 정답** easy에서는 일부 baseline이 빠르게 수렴하나 V-GEPF 최종 승률이 높다는 본문 결론을 구별.
- **논문 내 역할 정답** 승률과 정책 스타일을 인간 상식에 가까운 협동 정책이라는 목적에 연결. radar·선택 영상만으로 사람 상식 전체의 검증이나 유일한 인과 메커니즘이라고 쓰지 않음.
- **재현 설정 정답** 32 workers, 본문 3000 steps/epoch, 300 epochs. Appendix rollout length 3001 표기는 별도 보존.

논문 내 역할을 확인할 추가 근거는 PDF p.5 §4.2 목적, PDF p.7 §5.5.

평가 문항 `MARL-02`, `MARL-04`, `MARL-05`, `MARL-06`, `MARL-FULL-01-L`

### MARL-E02 적응적 skill 선택과 고정 instruction의 정책 스타일은 어떻게 다른가?

비교 조건은 adaptive V-GEPF, fixed attack, fixed defend, fixed dribble, fixed formation. 평가 대상은 GRF 정책 스타일. adaptive Fig. 4(b)와 fixed instruction별 Fig. 7의 radar 지표를 비교.

근거는 PDF p.6 §5.4, Fig. 4(b), PDF p.7 Fig. 7 및 §5.4 결론. Fig. 4(a)의 MAPPO를 고정 instruction condition으로 쓰지 않는다.

- **결과 설명 정답** 고정 지시는 특정 스타일에 치우치고 적응 선택은 더 균형적이라고 해석.
- **논문 내 역할 정답** adaptive skill selection 설계의 균형성 목적을 뒷받침하나 최종 승률 개선량을 이 radar에서 읽지 않음.
- **재현 설정 정답** 고정 지시 조건은 attack/defend/dribble/formation. radar 지표는 승률 곡선과 별도.

논문 내 역할을 확인할 추가 근거는 PDF p.5 §4.2, PDF p.7 §5.4.

평가 문항 `MARL-03`, `MARL-L01`, `MARL-FULL-02-S`

### MARL-E03 보상계수 ρ 선택은 승률에 어떤 영향을 주는가?

비교 조건은 ρ=1, ρ=0.5, ρ=0.1. 평가 대상은 GRF 11v11 hard. 같은 hard 시나리오에서 reward coefficient를 바꿔 승률 학습곡선 비교.

근거는 PDF p.17 Appendix C.4 Analysis on Coefficient ρ, PDF p.18 Fig. 11. 주 비교의 default와 별도 하이퍼파라미터 스윕. Fig. 11 각 곡선은 조건.

- **결과 설명 정답** ρ=1은 goal reward보다 potential reward가 지배하고, 0.1도 0.5보다 최종 승률이 낮다고 보고.
- **논문 내 역할 정답** dense potential과 sparse goal reward 균형을 위한 ρ=0.5 선택 근거. 다른 환경에서도 최적이라는 보장은 없음.
- **재현 설정 정답** 스윕은 11v11 hard의 1,0.5,0.1. 기본 비교 선택값은 0.5.

논문 내 역할을 확인할 추가 근거는 PDF p.17 C.4 보상 균형 설명.

평가 문항 `MARL-FULL-03-R`, `MARL-FULL-03-S`, `MARL-FULL-03-L`

### MARL-E04 더 적은 agent를 제어하는 counterattack에서도 V-GEPF가 효과적인가?

비교 조건은 V-GEPF, MAPPO, easy/hard. 평가 대상은 GRF academy counterattack. 4명만 RL이 제어하는 환경에서 별도 예산으로 훈련하여 승률 비교.

근거는 PDF p.18 C.4 Additional Experiments, Fig. 12. 11v11과 제어 agent 수·훈련 예산·ρ가 달라 독립 프로토콜. easy/hard는 내부 조건.

- **결과 설명 정답** V-GEPF가 easy/hard 모두 MAPPO보다 높은 승률을 보고. 수치 좌표를 추정하지 않음.
- **논문 내 역할 정답** 줄어든 탐색공간에서도 방법의 유효성이라는 목적에 연결. 11v11의 ρ=0.5를 여기 적용하거나 다중 seed 통계로 해석하지 않음.
- **재현 설정 정답** 80 workers, rollout 400, 200 epochs, 6.4M steps, ρ=1. 곡선은 같은 random seed 사용.

논문 내 역할을 확인할 추가 근거는 PDF p.18 C.4 Additional Experiments, Fig. 12.

평가 문항 `MARL-FULL-04-R`, `MARL-FULL-04-S`, `MARL-FULL-04-L`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `MARL-02-C01` | MARL-E01 | Easy에서는 HAPPO·MAPPO·MAPPO-xT가 수렴 속도에서 앞선다고 본문이 설명하나, 최종 승률은 V-GEPF가 더 높음 | PDF p.6 §5.2와 Figure 3(a),(b) |
| 결과 설명 · `MARL-02-C02` | MARL-E01 | Hard에서는 MAPPO·MAPPO-xT·HAPPO가 약 1,500만 스텝에서 정체하며 V-GEPF가 최종 승률에서 더 높다고 보고 | PDF p.6 §5.2와 Figure 3(a),(b) |
| 결과 설명 · `MARL-03-C01` | MARL-E02 | Figure 4(b)의 adaptive V-GEPF와 Figure 7의 고정 지시별 정책을 비교. Figure 4(a)는 MAPPO이므로 adaptive 유무 비교의 고정 지시 조건으로 쓰지 않음 | PDF p.6 §5.4, Figure 4(b) adaptive V-GEPF, PDF p.7 Figure 7 고정 지시별 정책과 §5.4 결론 |
| 결과 설명 · `MARL-03-C02` | MARL-E02 | 저자는 적응 선택을 사용한 정책 스타일이 더 균형적이라고 해석 | PDF p.6 §5.4, Figure 4(b) adaptive V-GEPF, PDF p.7 Figure 7 고정 지시별 정책과 §5.4 결론 |
| 결과 설명 · `MARL-03-C03` | MARL-E02 | 레이더 차트의 정책 특성 비교이며 이 비교만으로 최종 승률이 얼마나 달라졌는지 수치로 주장하지 않음 | PDF p.6 §5.4, Figure 4(b) adaptive V-GEPF, PDF p.7 Figure 7 고정 지시별 정책과 §5.4 결론 |
| 재현 설정 · `MARL-04-C01` | MARL-E01 | 32 workers | PDF p.5 §5.1 parallel sampling과 종료 조건, PDF p.17 Table 1, Rollout length |
| 재현 설정 · `MARL-04-C02` | MARL-E01 | 본문 기준 worker마다 epoch당 3,000 steps, 총 300 epochs | PDF p.5 §5.1 parallel sampling과 종료 조건, PDF p.17 Table 1, Rollout length |
| 재현 설정 · `MARL-04-C03` | MARL-E01 | 본문의 총량은 약 2,800만 steps. Table 1의 rollout length 3001과는 보고 위치별로 구별 | PDF p.5 §5.1 parallel sampling과 종료 조건, PDF p.17 Table 1, Rollout length |
| 재현 설정 · `MARL-05-C01` | MARL-E01 | 잠재함수를 평가하는 VLM은 CLIP-RN50 | PDF p.5 §5.1 V-GEPF setup |
| 재현 설정 · `MARL-05-C02` | MARL-E01 | 스킬을 선택하는 vLLM은 MiniCPM-Llama3-V2 | PDF p.5 §5.1 V-GEPF setup |
| 재현 설정 · `MARL-05-C03` | MARL-E01 | 학습 중 스킬은 50 epochs마다 재선택 | PDF p.5 §5.1 V-GEPF setup |
| 재현 설정 · `MARL-06-C01` | MARL-E01 | 기본 V-GEPF ρ=0.5 | PDF p.17 Appendix C.2 Table 1의 마지막 두 행, PDF p.17 Appendix C.4의 ρ 스윕 소개 |
| 재현 설정 · `MARL-06-C02` | MARL-E01 | MAPPO-xT ρ=0.02 | PDF p.17 Appendix C.2 Table 1의 마지막 두 행, PDF p.17 Appendix C.4의 ρ 스윕 소개 |
| 재현 설정 · `MARL-06-C03` | MARL-E01 | 부록의 별도 ρ 스윕 값을 기본 비교 설정에 적용하지 않음 | PDF p.17 Appendix C.2 Table 1의 마지막 두 행, PDF p.17 Appendix C.4의 ρ 스윕 소개 |
| 논문 내 역할 · `MARL-L01-C01` | MARL-E02 | 적응적 skill 선택의 목적은 단일 지시가 만드는 편향된 스타일을 완화해 균형적 정책을 얻는 것 | PDF p.6 §5.4 및 Fig. 4(b), PDF p.7 §5.4 결론 및 Fig. 7 |
| 논문 내 역할 · `MARL-L01-C02` | MARL-E02 | Fig. 4(b)와 Fig. 7의 정책 특성 비교를 이 목적의 근거로 연결 | PDF p.6 §5.4 및 Fig. 4(b), PDF p.7 §5.4 결론 및 Fig. 7 |
| 논문 내 역할 · `MARL-L01-C03` | MARL-E02 | 레이더 특성 비교만으로 win-rate의 인과 효과 크기나 사람 상식 전체를 입증했다고 확대하지 않음 | PDF p.6 §5.4 및 Fig. 4(b), PDF p.7 §5.4 결론 및 Fig. 7 |
| 논문 내 역할 · `MARL-FULL-01-L-C01` | MARL-E01 | 승률과 정책 스타일을 인간 상식에 가까운 협동 정책이라는 목적에 연결. radar·선택 영상만으로 사람 상식 전체의 검증이나 유일한 인과 메커니즘이라고 쓰지 않음. | PDF p.5 §5.1, PDF p.6 §5.2–5.3, Figs. 3–5, PDF p.7 §5.5, Fig. 6, PDF p.5 §4.2 목적, PDF p.7 §5.5 |
| 재현 설정 · `MARL-FULL-02-S-C01` | MARL-E02 | 고정 지시 조건은 attack/defend/dribble/formation. radar 지표는 승률 곡선과 별도. | PDF p.6 §5.4, Fig. 4(b), PDF p.7 Fig. 7 및 §5.4 결론 |
| 결과 설명 · `MARL-FULL-03-R-C01` | MARL-E03 | ρ=1은 goal reward보다 potential reward가 지배하고, 0.1도 0.5보다 최종 승률이 낮다고 보고. | PDF p.17 Appendix C.4 Analysis on Coefficient ρ, PDF p.18 Fig. 11 |
| 재현 설정 · `MARL-FULL-03-S-C01` | MARL-E03 | 스윕은 11v11 hard의 1,0.5,0.1. 기본 비교 선택값은 0.5. | PDF p.17 Appendix C.4 Analysis on Coefficient ρ, PDF p.18 Fig. 11 |
| 논문 내 역할 · `MARL-FULL-03-L-C01` | MARL-E03 | dense potential과 sparse goal reward 균형을 위한 ρ=0.5 선택 근거. 다른 환경에서도 최적이라는 보장은 없음. | PDF p.17 Appendix C.4 Analysis on Coefficient ρ, PDF p.18 Fig. 11, PDF p.17 C.4 보상 균형 설명 |
| 결과 설명 · `MARL-FULL-04-R-C01` | MARL-E04 | V-GEPF가 easy/hard 모두 MAPPO보다 높은 승률을 보고. 수치 좌표를 추정하지 않음. | PDF p.18 C.4 Additional Experiments, Fig. 12 |
| 재현 설정 · `MARL-FULL-04-S-C01` | MARL-E04 | 80 workers, rollout 400, 200 epochs, 6.4M steps, ρ=1. 곡선은 같은 random seed 사용. | PDF p.18 C.4 Additional Experiments, Fig. 12 |
| 논문 내 역할 · `MARL-FULL-04-L-C01` | MARL-E04 | 줄어든 탐색공간에서도 방법의 유효성이라는 목적에 연결. 11v11의 ρ=0.5를 여기 적용하거나 다중 seed 통계로 해석하지 않음. | PDF p.18 C.4 Additional Experiments, Fig. 12 |

## Domain Adaptation of VLM

[실험 목록](../adapt/inventory_reference.json) · [채점 기준 JSONL](../adapt/evaluation_draft.jsonl) · [원문 출처와 검토](../adapt/review.md) · [PDF](../adapt/paper.pdf)

### ADAPT-E01 축구 적응이 caption 품질을 어떻게 바꾸는가?

비교 조건은 Base, 3K, 10K, 20K, Claude/LLaMA. 평가 대상은 SoccerNet/WyScout caption test. Stage 2 후 caption을 생성하고 Correctness/Detailness 및 BLEU/ROUGE로 평가.

근거는 PDF p.4 §5.1 Task 1, PDF p.5 §5.2, PDF p.6 Table 1, PDF p.17 Table 6. Table 6은 caption의 추가 지표. Table 1의 각 dataset 열은 별도 실험이 아니다.

- **결과 설명 정답** 20K Correctness 평균 2.528이 Base 2.130보다 높지만 3K 평균 1.782는 낮음.
- **논문 내 역할 정답** multi-stage domain adaptation의 caption 활용성을 지지하되 SoccerNet-only 학습의 WyScout 성능 저하와 전통 지표의 예외를 보존.
- **재현 설정 정답** 1,000 test와 200 ablation subset. Claude 3.5 Sonnet V1의 correctness/detailness는 1–5 척도.

논문 내 역할을 확인할 추가 근거는 PDF p.8 §6 Conclusion, PDF p.5 §5.2.

평가 문항 `ADAPT-02`, `ADAPT-04`, `ADAPT-FULL-01-S`, `ADAPT-FULL-01-L`

### ADAPT-E02 적응 모델은 soccer VQA를 잘 수행하는가?

비교 조건은 Base, 3K, 10K, 20K, Claude/LLaMA. 평가 대상은 SoccerNet/WyScout VQA. Stage 2 모델을 5개 질문 유형과 free-form/MC 형식으로 평가. reference 대비 judge relative score 사용.

근거는 PDF p.5 §5.1 Task 2, PDF p.6 Fig. 2, PDF p.7 Table 2, Fig. 3, PDF p.21 Figs. 11–12. Fig. 2와 Table 2 및 선택 qualitative 예시는 동일 주 평가의 여러 표현.

- **결과 설명 정답** Table 2 overall Base 60.20, 3K 71.31, 10K 73.77, 20K 82.79. relative score이며 분류 정확도가 아님.
- **논문 내 역할 정답** soccer query 대응 능력으로 전문 분야 적응의 활용성을 설명. judge 점수와 실제 오류 없는 답변을 동일시하지 않음.
- **재현 설정 정답** 1,000 및 200 test, SoccerNet/WyScout 균등, free-form:MC=4:1.

논문 내 역할을 확인할 추가 근거는 PDF p.8 §6 Conclusion, PDF p.5 Task 2.

평가 문항 `ADAPT-04`, `ADAPT-05`, `ADAPT-06`, `ADAPT-FULL-02-R`, `ADAPT-FULL-02-L`

### ADAPT-E03 추가 task fine-tuning으로 action classification이 개선되는가?

비교 조건은 Base, 3K, 10K, 20K, 일반 VLM. 평가 대상은 SoccerNet 13 action classes. Stage 3 후 2초 클립의 action을 instruction 형식으로 출력. accuracy/precision/recall/F1.

근거는 PDF p.5 Task 3, PDF p.6 §5.2, PDF p.8 Fig. 4, PDF p.17 Table 7. Fig. 4는 Table 7의 confusion view. Stage 2 VQA와 출력·학습·평가 절차가 다름.

- **결과 설명 정답** Table 7은 Base accuracy 0.118, 3K 0.578, 10K 0.623, 20K 0.635. 본문 6쪽은 20K를 57.8%로 서술하지만 Fig. 4와 Table 7은 63.5%여서 출처별 불일치를 보존.
- **논문 내 역할 정답** 도메인 적응 후 작은 task-specific 학습으로 action classification을 수행한다는 목적. 본문/표 충돌을 임의 수정하지 않음.
- **재현 설정 정답** Stage 3 training 3.3K, test 1,300 (13 classes×100) 및 100 subset. classifier head 추가 없이 instruction-following.

논문 내 역할을 확인할 추가 근거는 PDF p.4 Stage 3 목적, PDF p.5 Task 3.

평가 문항 `ADAPT-04`, `ADAPT-FULL-03-R`, `ADAPT-FULL-03-S`, `ADAPT-FULL-03-L`

### ADAPT-E04 VQA에서 CA/IT의 적용 단계 조합은 어떤 영향을 주는가?

비교 조건은 Base, CA, IT, CA→IT. 평가 대상은 VQA ablation. 20K 단계별 변형을 average relative score로 비교.

근거는 PDF p.7 Table 3, Multi-Stage Training Process. 순서 양방향 비교가 아니라 사용 단계·CA→IT 조합 비교. AC ablation은 별도.

- **결과 설명 정답** 58.57/54.85/79.09/85.80을 Base/CA/IT/CA→IT에 대응.
- **논문 내 역할 정답** CA 다음 IT라는 학습 구성의 근거지만 CA 단독이 항상 유리하거나 IT→CA도 시험했다고 주장하지 않음.
- **재현 설정 정답** 20K 단계 조합 ablation이며 Table 2의 main overall score와 분모/평가 결과를 혼용하지 않음.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Table 3, Multi-Stage Training Process.

평가 문항 `ADAPT-03`, `ADAPT-L01`, `ADAPT-FULL-04-S`

### ADAPT-E05 projector까지 학습시키면 어떻게 달라지는가?

비교 조건은 3K LLM-only, 3K projector+LLM. 평가 대상은 caption 및 VQA 200-sample ablation. 동일 개입 변형을 caption과 VQA outcomes로 평가.

근거는 PDF p.6 Training the Projector or Not, PDF p.18 Appendix 4.1, Tables 8–9. 동일 training intervention의 두 평가 결과로 묶는다. 주 VQA와 독립 ablation.

- **결과 설명 정답** caption correctness 평균 1.76→1.92, VQA overall 71.85→72.99. WyScout VQA는 66.35→65.09로 하락.
- **논문 내 역할 정답** projector를 함께 학습하는 권고의 근거. 모든 source/task에서 이득이라고 일반화하지 않음.
- **재현 설정 정답** 3K 변형, 평가 200개 중 SoccerNet/WyScout 각100. projector 학습 유무 조작.

논문 내 역할을 확인할 추가 근거는 PDF p.6 Training the Projector or Not, PDF p.18 Appendix 4.1, Tables 8–9.

평가 문항 `ADAPT-FULL-05-R`, `ADAPT-FULL-05-S`, `ADAPT-FULL-05-L`

### ADAPT-E06 LoRA rank 32와 64의 영향은 무엇인가?

비교 조건은 rank32, rank64. 평가 대상은 10K caption/VQA ablation. rank를 바꾼 변형을 같은 두 평가 과제로 비교.

근거는 PDF p.19 Appendix 4.2, Tables 10–11. dataset·metric별 결과를 rank 비교의 outcomes로 둔다.

- **결과 설명 정답** caption correctness 평균 2.08→2.16, VQA overall 78.15→77.94로 서로 방향이 다름.
- **논문 내 역할 정답** capacity 선택 근거이지만 rank 증가가 모든 성능을 높인다는 결론은 지지하지 않음.
- **재현 설정 정답** 10K 학습 변형의 rank32/64. 20K 주 모델은 rank64 선택.

논문 내 역할을 확인할 추가 근거는 PDF p.19 Appendix 4.2, Tables 10–11.

평가 문항 `ADAPT-FULL-06-R`, `ADAPT-FULL-06-S`, `ADAPT-FULL-06-L`

### ADAPT-E07 CA에 이미지 데이터를 넣는 방식이 어떤 영향을 주는가?

비교 조건은 No Image, Image then Video, Image and Video Mixed. 평가 대상은 10K caption/VQA ablation. CA stage의 이미지 포함 방식·순서를 바꾸고 두 task를 평가.

근거는 PDF p.20 Appendix 4.3, Tables 12–13. Tables 12–13 같은 intervention, 이전 rank 표의 숫자와 임의 합치지 않음.

- **결과 설명 정답** VQA overall 78.15/79.04/76.18로 순차 포함은 높고 mixed는 낮음.
- **논문 내 역할 정답** 이미지 활용 가능성과 한계를 검토하는 설계. 이미지 양/epoch 증가 시 incoherent output 보고도 있어 항상 유리하다고 쓰지 않음.
- **재현 설정 정답** 10K ablation. 주 실험에서는 이미지 데이터를 제외했다는 설명과 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.20 Appendix 4.3, Tables 12–13.

평가 문항 `ADAPT-FULL-07-R`, `ADAPT-FULL-07-S`, `ADAPT-FULL-07-L`

### ADAPT-E08 action classification에서 다단계 학습이 필요한가?

비교 조건은 Base, Base→AC, CA, CA→AC, CA→IT→AC. 평가 대상은 SoccerNet action classification ablation. 학습 단계 변형의 classification accuracy를 비교.

근거는 PDF p.7 Multi-Stage Training Process, PDF p.20 Appendix 4.4, Table 14. VQA Table 3와 metric·downstream training protocol이 달라 별도.

- **결과 설명 정답** 11.8/16/23/52/63.5%를 순서대로 대응.
- **논문 내 역할 정답** 완전한 CA→IT→AC 경로의 downstream 적용 근거. 모든 단계 단독의 인과 효과를 완전히 분리했다고 보지 않음.
- **재현 설정 정답** Table 14의 20K CA/IT 단계와 AC task-specific fine-tuning 적용 여부를 보존.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Multi-Stage Training Process, PDF p.20 Appendix 4.4, Table 14.

평가 문항 `ADAPT-FULL-08-R`, `ADAPT-FULL-08-S`, `ADAPT-FULL-08-L`

### ADAPT-E09 2초로 학습한 모델은 5초 영상에도 적용되는가?

비교 조건은 2-second eval, 5-second eval. 평가 대상은 action classification clip-length transfer. 2초 클립으로 학습한 fine-tuned 모델을 5초 클립에 평가.

근거는 PDF p.7 Extension to longer duration clips. Fig. 5의 2초/14초 프레임 도식은 동기 설명이며 이 2초/5초 모델 평가와 다르다.

- **결과 설명 정답** macro F1은 5초 0.61, 2초 0.63으로 보고. 큰 차이가 없다는 서술과 소폭 하락을 함께 보존.
- **논문 내 역할 정답** 길이 변화에 대한 제한적 일반화 근거. 모든 길이의 견고함을 입증하지 않음.
- **재현 설정 정답** 바뀌는 것은 평가 clip duration. 5초 클립으로 재학습했다고 쓰지 않음.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Extension to longer duration clips.

평가 문항 `ADAPT-FULL-09-R`, `ADAPT-FULL-09-S`, `ADAPT-FULL-09-L`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `ADAPT-02-C01` | ADAPT-E01 | Base→3K Correctness는 SoccerNet 2.158→2.214로 증가 | PDF p.6 Table 1의 Base Model·3K 행과 Correctness 열 |
| 결과 설명 · `ADAPT-02-C02` | ADAPT-E01 | WyScout는 2.102→1.350, 전체는 2.130→1.782로 감소 | PDF p.6 Table 1의 Base Model·3K 행과 Correctness 열 |
| 결과 설명 · `ADAPT-02-C03` | ADAPT-E01 | 3K 훈련 데이터는 SoccerNet만 사용 | PDF p.6 Table 1의 Base Model·3K 행과 Correctness 열 |
| 결과 설명 · `ADAPT-03-C01` | ADAPT-E04 | Table 3: Base 58.57, CA만 54.85, IT만 79.09, CA→IT 85.80 | PDF p.7 Table 3과 훈련 단계 설명 |
| 결과 설명 · `ADAPT-03-C02` | ADAPT-E04 | CA만으로는 Base보다 낮지만 순차 CA→IT가 이 ablation에서 가장 높음. 정답 형식은 relative score | PDF p.7 Table 3과 훈련 단계 설명 |
| 재현 설정 · `ADAPT-04-C01` | ADAPT-E01, ADAPT-E02, ADAPT-E03 | 시각 인코더는 고정 | PDF p.4 §4의 Stage 1 학습 설명 |
| 재현 설정 · `ADAPT-04-C02` | ADAPT-E01, ADAPT-E02, ADAPT-E03 | 언어 모델에는 LoRA adapter를 적용하고 정답 caption에 대해 next-token 예측으로 학습 | PDF p.4 §4의 Stage 1 학습 설명 |
| 재현 설정 · `ADAPT-05-C01` | ADAPT-E02 | 1,000개 및 200개 테스트셋 | PDF p.5 §5.1 Task 2: Visual Question Answering |
| 재현 설정 · `ADAPT-05-C02` | ADAPT-E02 | 각 테스트셋에서 SoccerNet과 WyScout 클립이 균등 | PDF p.5 §5.1 Task 2: Visual Question Answering |
| 재현 설정 · `ADAPT-05-C03` | ADAPT-E02 | free-form 대 multiple-choice 비율 4:1 | PDF p.5 §5.1 Task 2: Visual Question Answering |
| 재현 설정 · `ADAPT-06-C01` | ADAPT-E02 | Claude 3.5 Sonnet V1이 예측 답변과 기준 답변을 각 1–10점으로 평가 | PDF p.5 §5.1 Task 2 평가 설명, PDF p.7 Table 2 캡션 |
| 재현 설정 · `ADAPT-06-C02` | ADAPT-E02 | 예측 답변 점수를 기준 답변 점수로 정규화하고 데이터셋 평균을 보고 | PDF p.5 §5.1 Task 2 평가 설명, PDF p.7 Table 2 캡션 |
| 재현 설정 · `ADAPT-06-C03` | ADAPT-E02 | 100을 넘어갈 수 있는 상대 점수이며 분류 정확도(%)가 아님 | PDF p.5 §5.1 Task 2 평가 설명, PDF p.7 Table 2 캡션 |
| 논문 내 역할 · `ADAPT-L01-C01` | ADAPT-E04 | 합성 instruction 데이터로 일반 VLM을 축구에 다단계 적응시킬 수 있다는 결론에 CA→IT의 VQA 결과를 연결 | PDF p.8 §5.4 및 §6, PDF p.7 Table 3 |
| 논문 내 역할 · `ADAPT-L01-C02` | ADAPT-E04 | Base 58.57, CA 54.85, IT 79.09, CA→IT 85.80을 고려해 단계 조합의 유용성을 해당 비교에 한정 | PDF p.8 §5.4 및 §6, PDF p.7 Table 3 |
| 논문 내 역할 · `ADAPT-L01-C03` | ADAPT-E04 | CA 단독은 낮아지므로 각 단계가 항상 향상한다고 주장하지 않으며 다른 VLM·분야 일반화는 미검증 | PDF p.8 §5.4 및 §6, PDF p.7 Table 3 |
| 재현 설정 · `ADAPT-FULL-01-S-C01` | ADAPT-E01 | 1,000 test와 200 ablation subset. Claude 3.5 Sonnet V1의 correctness/detailness는 1–5 척도. | PDF p.4 §5.1 Task 1, PDF p.5 §5.2, PDF p.6 Table 1, PDF p.17 Table 6 |
| 논문 내 역할 · `ADAPT-FULL-01-L-C01` | ADAPT-E01 | multi-stage domain adaptation의 caption 활용성을 지지하되 SoccerNet-only 학습의 WyScout 성능 저하와 전통 지표의 예외를 보존. | PDF p.4 §5.1 Task 1, PDF p.5 §5.2, PDF p.6 Table 1, PDF p.17 Table 6, PDF p.8 §6 Conclusion |
| 결과 설명 · `ADAPT-FULL-02-R-C01` | ADAPT-E02 | Table 2 overall Base 60.20, 3K 71.31, 10K 73.77, 20K 82.79. relative score이며 분류 정확도가 아님. | PDF p.5 §5.1 Task 2, PDF p.6 Fig. 2, PDF p.7 Table 2, Fig. 3, PDF p.21 Figs. 11–12 |
| 논문 내 역할 · `ADAPT-FULL-02-L-C01` | ADAPT-E02 | soccer query 대응 능력으로 전문 분야 적응의 활용성을 설명. judge 점수와 실제 오류 없는 답변을 동일시하지 않음. | PDF p.5 §5.1 Task 2, PDF p.6 Fig. 2, PDF p.7 Table 2, Fig. 3, PDF p.21 Figs. 11–12, PDF p.8 §6 Conclusion, PDF p.5 Task 2 |
| 결과 설명 · `ADAPT-FULL-03-R-C01` | ADAPT-E03 | Table 7은 Base accuracy 0.118, 3K 0.578, 10K 0.623, 20K 0.635. | PDF p.5 Task 3, PDF p.6 §5.2, PDF p.8 Fig. 4, PDF p.17 Table 7 |
| 결과 설명 · `ADAPT-FULL-03-R-C02` | ADAPT-E03 | 본문 6쪽은 20K를 57.8%로 서술하지만 Fig. 4와 Table 7은 63.5%여서 출처별 불일치를 보존. | PDF p.5 Task 3, PDF p.6 §5.2, PDF p.8 Fig. 4, PDF p.17 Table 7 |
| 재현 설정 · `ADAPT-FULL-03-S-C01` | ADAPT-E03 | Stage 3 training 3.3K, test 1,300 (13 classes×100) 및 100 subset. classifier head 추가 없이 instruction-following. | PDF p.5 Task 3, PDF p.6 §5.2, PDF p.8 Fig. 4, PDF p.17 Table 7 |
| 논문 내 역할 · `ADAPT-FULL-03-L-C01` | ADAPT-E03 | 도메인 적응 후 작은 task-specific 학습으로 action classification을 수행한다는 목적. 본문/표 충돌을 임의 수정하지 않음. | PDF p.5 Task 3, PDF p.6 §5.2, PDF p.8 Fig. 4, PDF p.17 Table 7, PDF p.4 Stage 3 목적 |
| 재현 설정 · `ADAPT-FULL-04-S-C01` | ADAPT-E04 | 20K 단계 조합 ablation이며 Table 2의 main overall score와 분모/평가 결과를 혼용하지 않음. | PDF p.7 Table 3, Multi-Stage Training Process |
| 결과 설명 · `ADAPT-FULL-05-R-C01` | ADAPT-E05 | caption correctness 평균 1.76→1.92, VQA overall 71.85→72.99. WyScout VQA는 66.35→65.09로 하락. | PDF p.6 Training the Projector or Not, PDF p.18 Appendix 4.1, Tables 8–9 |
| 재현 설정 · `ADAPT-FULL-05-S-C01` | ADAPT-E05 | 3K 변형, 평가 200개 중 SoccerNet/WyScout 각100. projector 학습 유무 조작. | PDF p.6 Training the Projector or Not, PDF p.18 Appendix 4.1, Tables 8–9 |
| 논문 내 역할 · `ADAPT-FULL-05-L-C01` | ADAPT-E05 | projector를 함께 학습하는 권고의 근거. 모든 source/task에서 이득이라고 일반화하지 않음. | PDF p.6 Training the Projector or Not, PDF p.18 Appendix 4.1, Tables 8–9 |
| 결과 설명 · `ADAPT-FULL-06-R-C01` | ADAPT-E06 | caption correctness 평균 2.08→2.16, VQA overall 78.15→77.94로 서로 방향이 다름. | PDF p.19 Appendix 4.2, Tables 10–11 |
| 재현 설정 · `ADAPT-FULL-06-S-C01` | ADAPT-E06 | 10K 학습 변형의 rank32/64. 20K 주 모델은 rank64 선택. | PDF p.19 Appendix 4.2, Tables 10–11 |
| 논문 내 역할 · `ADAPT-FULL-06-L-C01` | ADAPT-E06 | capacity 선택 근거이지만 rank 증가가 모든 성능을 높인다는 결론은 지지하지 않음. | PDF p.19 Appendix 4.2, Tables 10–11 |
| 결과 설명 · `ADAPT-FULL-07-R-C01` | ADAPT-E07 | VQA overall 78.15/79.04/76.18로 순차 포함은 높고 mixed는 낮음. | PDF p.20 Appendix 4.3, Tables 12–13 |
| 재현 설정 · `ADAPT-FULL-07-S-C01` | ADAPT-E07 | 10K ablation. 주 실험에서는 이미지 데이터를 제외했다는 설명과 구별. | PDF p.20 Appendix 4.3, Tables 12–13 |
| 논문 내 역할 · `ADAPT-FULL-07-L-C01` | ADAPT-E07 | 이미지 활용 가능성과 한계를 검토하는 설계. 이미지 양/epoch 증가 시 incoherent output 보고도 있어 항상 유리하다고 쓰지 않음. | PDF p.20 Appendix 4.3, Tables 12–13 |
| 결과 설명 · `ADAPT-FULL-08-R-C01` | ADAPT-E08 | 11.8/16/23/52/63.5%를 순서대로 대응. | PDF p.7 Multi-Stage Training Process, PDF p.20 Appendix 4.4, Table 14 |
| 재현 설정 · `ADAPT-FULL-08-S-C01` | ADAPT-E08 | Table 14의 20K CA/IT 단계와 AC task-specific fine-tuning 적용 여부를 보존. | PDF p.7 Multi-Stage Training Process, PDF p.20 Appendix 4.4, Table 14 |
| 논문 내 역할 · `ADAPT-FULL-08-L-C01` | ADAPT-E08 | 완전한 CA→IT→AC 경로의 downstream 적용 근거. 모든 단계 단독의 인과 효과를 완전히 분리했다고 보지 않음. | PDF p.7 Multi-Stage Training Process, PDF p.20 Appendix 4.4, Table 14 |
| 결과 설명 · `ADAPT-FULL-09-R-C01` | ADAPT-E09 | macro F1은 5초 0.61, 2초 0.63으로 보고. 큰 차이가 없다는 서술과 소폭 하락을 함께 보존. | PDF p.7 Extension to longer duration clips |
| 재현 설정 · `ADAPT-FULL-09-S-C01` | ADAPT-E09 | 바뀌는 것은 평가 clip duration. 5초 클립으로 재학습했다고 쓰지 않음. | PDF p.7 Extension to longer duration clips |
| 논문 내 역할 · `ADAPT-FULL-09-L-C01` | ADAPT-E09 | 길이 변화에 대한 제한적 일반화 근거. 모든 길이의 견고함을 입증하지 않음. | PDF p.7 Extension to longer duration clips |

## InternVideo2

[실험 목록](../intern/inventory_reference.json) · [채점 기준 JSONL](../intern/evaluation_draft.jsonl) · [원문 출처와 검토](../intern/review.md) · [PDF](../intern/paper.pdf)

### INTERN-E01 fine-tuning 후 행동 인식 성능은 어떠한가?

비교 조건은 Stage1 1B/6B, 8/16 frames, baselines. 평가 대상은 K400, K600, K700, SSv2, MiT, ANet, HACS. backbone을 포함해 task별 fine-tuning 후 top-1 비교.

근거는 PDF p.7 §5.1.1, Table 2, PDF p.11 Table 15의 Action Recognition 집계. Table 15는 기존 결과의 집계이므로 독립 실험을 추가하지 않음.

- **결과 설명 정답** 6B 8→16 frames: K400 91.9→92.1, SSv2 77.5→77.4.
- **논문 내 역할 정답** video representation의 downstream 성능을 검증하나 프레임 증가가 모든 task에 유리하지 않음.
- **재현 설정 정답** Stage1, end-to-end fine-tuning, 해당 6B 비교는 224 해상도.

논문 내 역할을 확인할 추가 근거는 PDF p.7 §5.1.1, Table 2, PDF p.11 Table 15의 Action Recognition 집계.

평가 문항 `INTERN-02`, `INTERN-05`, `INTERN-FULL-01-S`, `INTERN-FULL-01-L`

### INTERN-E02 frozen backbone의 attentive probing 성능은?

비교 조건은 Stage2 1B/6B, frozen baselines. 평가 대상은 K400, K600, K700, MiT, SSv2. backbone을 고정하고 attention pooling classifier를 학습.

근거는 PDF p.7 §5.1.1, Table 3. linear probing과 학습 head가 달라 분리.

- **결과 설명 정답** 6B K400 88.8, SSv2 67.7; SSv2 V-JEPA 72.2보다 낮음.
- **논문 내 역할 정답** 표현의 전이성을 검증하되 전체 fine-tuning 결과와 같은 절차로 비교하지 않음.
- **재현 설정 정답** backbone frozen, 추가 attention pooling head 학습.

논문 내 역할을 확인할 추가 근거는 PDF p.7 §5.1.1, Table 3.

평가 문항 `INTERN-05`, `INTERN-FULL-02-R`, `INTERN-FULL-02-S`, `INTERN-FULL-02-L`

### INTERN-E03 linear probing에서 Stage2 표현의 변화는?

비교 조건은 Stage1/Stage2, 1B/6B, baselines. 평가 대상은 K400, SSv2, UCF-101, HMDB-51. frozen representation에 linear head를 학습.

근거는 PDF p.8 Table 4. attentive probing과 head/입력 절차 차이 보존.

- **결과 설명 정답** 6B Stage1→2: K400 82.0→84.2, SSv2 47.8→56.7.
- **논문 내 역할 정답** Stage2 정렬 후에도 행동 정보가 전이됨을 검사.
- **재현 설정 정답** 16×224 입력, backbone frozen, linear head.

논문 내 역할을 확인할 추가 근거는 PDF p.8 Table 4.

평가 문항 `INTERN-05`, `INTERN-FULL-03-R`, `INTERN-FULL-03-S`, `INTERN-FULL-03-L`

### INTERN-E04 zero-shot 행동 분류는 얼마나 일반화되는가?

비교 조건은 Stage2 1B/6B, baselines. 평가 대상은 K400, K600, K700, UCF, HMDB, MiT, SSv2-MC, Charades. text-video matching 기반 zero-shot 분류.

근거는 PDF p.8 Tables 5–6, PDF p.11 Table 15의 Zero-shot Action Recognition 집계. 같은 zero-shot 절차의 여러 데이터셋을 outcomes로 보존.

- **결과 설명 정답** K400 6B 72.7 < 1B 73.1; 모든 규모 증가가 이득은 아님.
- **논문 내 역할 정답** 언어 정렬 표현의 zero-shot 전이 근거.
- **재현 설정 정답** Stage2, zero-shot, 8 frames; downstream classification fine-tuning과 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.8 Tables 5–6, PDF p.11 Table 15의 Zero-shot Action Recognition 집계.

평가 문항 `INTERN-05`, `INTERN-FULL-04-R`, `INTERN-FULL-04-S`, `INTERN-FULL-04-L`

### INTERN-E05 temporal action localization 성능은?

비교 조건은 1B/6B features, baselines. 평가 대상은 THUMOS14/ActivityNet/HACS/FineAction. 사전 추출 feature에 ActionFormer를 학습해 localization mAP 평가.

근거는 PDF p.8 §5.1.2, PDF p.9 Table 7. 주 방법 비교와 feature-layer 선택 ablation은 분리.

- **결과 설명 정답** 6B mAP은 THUMOS14 72.0, HACS 43.3, ActivityNet 41.2, FineAction 27.7.
- **논문 내 역할 정답** clip-level 표현의 시간 위치 검출 전이를 검증.
- **재현 설정 정답** ActionFormer downstream head; feature-layer 선택은 Table 23 별도 ablation과 연결.

논문 내 역할을 확인할 추가 근거는 PDF p.8 §5.1.2, PDF p.9 Table 7.

평가 문항 `INTERN-05`, `INTERN-FULL-05-R`, `INTERN-FULL-05-S`, `INTERN-FULL-05-L`

### INTERN-E06 video instance segmentation으로 전이되는가?

비교 조건은 InternVideo2, InternViT, Swin. 평가 대상은 YouTube-VIS 2019. Mask2Former와 ViT adapter를 사용하여 instance segmentation 평가.

근거는 PDF p.9 §5.1.2, Table 8. localization과 task/head/metric이 달라 분리.

- **결과 설명 정답** 6B AP 64.2 vs InternViT 63.4, Swin 60.3.
- **논문 내 역할 정답** 다른 dense prediction task로 표현이 전이되는 근거.
- **재현 설정 정답** Mask2Former + ViT adapter, YouTube-VIS 2019.

논문 내 역할을 확인할 추가 근거는 PDF p.9 §5.1.2, Table 8.

평가 문항 `INTERN-05`, `INTERN-FULL-06-R`, `INTERN-FULL-06-S`, `INTERN-FULL-06-L`

### INTERN-E07 zero-shot text-video retrieval 성능은?

비교 조건은 Stage2 1B/6B, 4/8 frames, baselines. 평가 대상은 MSRVTT, DiDeMo, ActivityNet, MSVD, LSMDC, VATEX (Appendix Table 24). task fine-tuning 없이 text↔video retrieval. 부록의 R@1/5/10과 프레임 조건 포함.

근거는 PDF p.9 §5.2.1, Table 9, PDF p.11 Table 15 Retrieval 집계, PDF p.26 Appendix C.2, Table 24. Table 24는 같은 평가의 추가 조건/지표이며 새 학습 프로토콜이 아님.

- **결과 설명 정답** 6B MSRVTT R@1 T2V 55.9, V2T 53.7. 방향과 zero-shot 조건을 구별.
- **논문 내 역할 정답** video-text alignment의 retrieval 전이 목적을 검증.
- **재현 설정 정답** 주 비교 8 frames uniform sampling, R@1 양방향; Table 24의 4/8 frames와 R@5/10은 추가 조건/지표.

논문 내 역할을 확인할 추가 근거는 PDF p.9 §5.2.1, Table 9, PDF p.11 Table 15 Retrieval 집계, PDF p.26 Appendix C.2, Table 24.

평가 문항 `INTERN-05`, `INTERN-06`, `INTERN-FULL-07-R`, `INTERN-FULL-07-S`, `INTERN-FULL-07-L`

### INTERN-E08 retrieval fine-tuning 후 성능은?

비교 조건은 Stage2 1B/6B, baselines. 평가 대상은 video retrieval benchmarks. 각 retrieval dataset에서 fine-tuning 후 양방향 recall 평가.

근거는 PDF p.9 §5.2.1, Table 10. zero-shot retrieval과 학습 유무가 달라 독립 항목.

- **결과 설명 정답** 6B MSRVTT R@1 T2V 62.8, V2T 60.2.
- **논문 내 역할 정답** 정렬 표현을 task에 적응시켰을 때의 성능 근거.
- **재현 설정 정답** 8 frames uniform sampling, R@1; dataset별 fine-tuning.

논문 내 역할을 확인할 추가 근거는 PDF p.9 §5.2.1, Table 10.

평가 문항 `INTERN-05`, `INTERN-06`, `INTERN-FULL-08-R`, `INTERN-FULL-08-S`, `INTERN-FULL-08-L`

### INTERN-E09 자연어 temporal grounding/highlight는 가능한가?

비교 조건은 1B/6B features, baselines. 평가 대상은 QVHighlights/Charades-STA. CG-DETR에 feature를 제공하여 구간 grounding 및 highlight 평가.

근거는 PDF p.10 §5.2.2, Table 11. Table 11의 관련 grounding/highlight outcomes는 동일 방법 비교 안에서 보존.

- **결과 설명 정답** Charades-STA R1@0.5는 1B 68.36, 6B 70.03.
- **논문 내 역할 정답** video-language 표현의 시간 구간 정렬 활용성을 검증.
- **재현 설정 정답** CG-DETR, QVHighlights와 Charades-STA; metric/threshold 보존.

논문 내 역할을 확인할 추가 근거는 PDF p.10 §5.2.2, Table 11.

평가 문항 `INTERN-05`, `INTERN-FULL-09-R`, `INTERN-FULL-09-S`, `INTERN-FULL-09-L`

### INTERN-E10 zero-shot text-audio retrieval 성능은?

비교 조건은 Stage2 6B, baselines. 평가 대상은 AudioCaps/Clotho v1/v2. downstream fine-tuning 없이 text-to-audio R@1 평가.

근거는 PDF p.10 §5.2.3, Table 12. 동일 표라도 fine-tuning과 별도 절차.

- **결과 설명 정답** AudioCaps 37.1, Clotho v1/v2 17.4 R@1.
- **논문 내 역할 정답** audio까지 포함한 multimodal 정렬의 전이성 근거.
- **재현 설정 정답** zero-shot 영역과 fine-tuning 영역을 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.10 §5.2.3, Table 12.

평가 문항 `INTERN-03`, `INTERN-05`, `INTERN-FULL-10-R`, `INTERN-FULL-10-S`, `INTERN-FULL-10-L`

### INTERN-E11 fine-tuned text-audio retrieval 성능은?

비교 조건은 Stage2 6B, baselines. 평가 대상은 AudioCaps/Clotho v1/v2. 각 audio retrieval dataset fine-tuning 후 text-to-audio R@1.

근거는 PDF p.10 §5.2.3, Table 12. zero-shot과 학습 유무를 분리.

- **결과 설명 정답** AudioCaps 55.2, Clotho v1 25.3, v2 27.2.
- **논문 내 역할 정답** audio retrieval에 적응했을 때 얻는 성능 근거.
- **재현 설정 정답** fine-tuning 결과이며 zero-shot 37.1과 조건을 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.10 §5.2.3, Table 12.

평가 문항 `INTERN-03`, `INTERN-05`, `INTERN-FULL-11-R`, `INTERN-FULL-11-S`, `INTERN-FULL-11-L`

### INTERN-E12 audio question answering 성능은?

비교 조건은 Stage2 6B, baselines. 평가 대상은 Clotho-AQA, Audio-MusicAVQA (AMAVQA). audio QA downstream fine-tuning 평가.

근거는 PDF p.10 Table 13(a), §5.2.3. audio classification과 출력 task가 달라 분리.

- **결과 설명 정답** Clotho-AQA 30.14, AMAVQA 80.51.
- **논문 내 역할 정답** audio representation의 QA 활용을 검증.
- **재현 설정 정답** fine-tuned audio QA이며 Table 14의 Stage3 video LLM QA와 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.10 Table 13(a), §5.2.3.

평가 문항 `INTERN-05`, `INTERN-FULL-12-R`, `INTERN-FULL-12-S`, `INTERN-FULL-12-L`

### INTERN-E13 audio classification 성능은?

비교 조건은 Stage2 6B, BEATs 등. 평가 대상은 ESC-50. audio classification fine-tuning 후 accuracy 비교.

근거는 PDF p.10 Table 13(b). Table 13(a) QA와 별도 task/head.

- **결과 설명 정답** InternVideo2 98.6 vs BEATs 98.1.
- **논문 내 역할 정답** audio 표현의 분류 전이 근거.
- **재현 설정 정답** ESC-50, fine-tuning, accuracy.

논문 내 역할을 확인할 추가 근거는 PDF p.10 Table 13(b).

평가 문항 `INTERN-05`, `INTERN-FULL-13-R`, `INTERN-FULL-13-S`, `INTERN-FULL-13-L`

### INTERN-E14 VideoChat2 기반 video LLM의 benchmark QA 성능은?

비교 조건은 Stage3 1B/6B, F8/F16, baselines. 평가 대상은 MVBench/EgoSchema/PerceptionTest. video LLM instruction tuning 후 benchmark QA 비교.

근거는 PDF p.11 §5.3, Table 14. Stage2 matching QA(Table 25), 영화 multi-scene QA(Table 26)와 분리.

- **결과 설명 정답** 6B F16 67.2/60.0/63.4; EgoSchema Gemini 72.2보다 낮음.
- **논문 내 역할 정답** video representation을 LLM에 연결한 이해 성능 근거이며 모든 benchmark 최고라는 주장은 피함.
- **재현 설정 정답** Stage3 VideoChat2; F16 condition을 보존.

논문 내 역할을 확인할 추가 근거는 PDF p.11 §5.3, Table 14.

평가 문항 `INTERN-04`, `INTERN-05`, `INTERN-L01`, `INTERN-FULL-14-S`

### INTERN-E15 선택한 video-language 사례에서 응답은 어떻게 다른가?

비교 조건은 InternVideo2 video LLM, Gemini 등. 평가 대상은 선택 영상·질문 사례. 질문/영상과 모델별 자연어 응답을 비교한 정성 진단.

근거는 PDF p.12 Figs. 4–5, PDF p.13 Figs. 6–7, PDF p.14 Figs. 8–9. 별도로 구성한 정성 질문 프로토콜이며 여러 그림을 별개 성공률 실험으로 세지 않음.

- **결과 설명 정답** 반복 동작 counting 사례에서 InternVideo2는 3회, Gemini는 6회로 답함. 선택 사례만으로 성공률을 계산하지 않음.
- **논문 내 역할 정답** counting, 동작/사건/공간 이해의 능력과 실패를 정성적으로 보이는 목적.
- **재현 설정 정답** 논문에 제시된 동일 영상·질문·모델 답변을 비교. benchmark 전체 표본과 동일시하지 않음.

논문 내 역할을 확인할 추가 근거는 PDF p.12 Figs. 4–5, PDF p.13 Figs. 6–7, PDF p.14 Figs. 8–9.

평가 문항 `INTERN-FULL-15-R`, `INTERN-FULL-15-S`, `INTERN-FULL-15-L`

### INTERN-E16 Stage1 teacher/data/model 규모 선택의 영향은?

비교 조건은 ViT1B/6B, InternVL, VideoMAE, 훈련 데이터 조합. 평가 대상은 K400/SSv2. Stage1 사전학습 구성을 바꾼 변형의 downstream top-1 비교.

근거는 PDF p.11 Table 16, PDF p.12 §5.4.2. Table 15 요약과 다르게 별도 사전학습 intervention. 여러 요인을 동시에 바꾼 행에서 원인을 단정하지 않음.

- **결과 설명 정답** 1B에서 VideoMAE teacher 추가 시 SSv2 76.5→77.1, K400 91.4→91.3.
- **논문 내 역할 정답** 다중 teacher의 complementary knowledge 설계 근거이나 모든 task 개선은 아님.
- **재현 설정 정답** 8×224 입력. Table 16 row별 teacher/data/model 조건을 함께 대조.

논문 내 역할을 확인할 추가 근거는 PDF p.11 Table 16, PDF p.12 §5.4.2.

평가 문항 `INTERN-07`, `INTERN-FULL-16-R`, `INTERN-FULL-16-L`

### INTERN-E17 Stage2 modality/encoder alignment의 영향은?

비교 조건은 baseline, audio-text, audio-video-text, speech 추가. 평가 대상은 MSRVTT zero-shot retrieval. ViT-B/BERT-B ablation에서 정렬 구성을 바꾸어 R@1 비교.

근거는 PDF p.13 §5.4.3 Encoder Alignment, PDF p.15 Table 17. caption/segmentation 개입(Table 18)과 분리.

- **결과 설명 정답** 24.7→audio-text 24.0, audio-video-text 27.8, speech 추가 25.7.
- **논문 내 역할 정답** alignment 구성 효과와 일부 modality 추가의 역효과를 검토.
- **재현 설정 정답** ViT-B/BERT-B ablation; 6B 주 모델 수치를 섞지 않음. Table 17–18 Stage2 ablation 입력은 8×224×224.

논문 내 역할을 확인할 추가 근거는 PDF p.13 §5.4.3 Encoder Alignment, PDF p.15 Table 17.

평가 문항 `INTERN-FULL-17-R`, `INTERN-FULL-17-S`, `INTERN-FULL-17-L`

### INTERN-E18 caption 구성과 video segmentation의 영향은?

비교 조건은 video captions, fused VAS, AutoShot segmentation. 평가 대상은 MSRVTT zero-shot retrieval. caption과 segment 구성 변형을 비교.

근거는 PDF p.13 §5.4.3 Caption Fusion, PDF p.15 Table 18. 같은 ablation 표의 복합 변형이며 차이를 caption 단독의 효과로 단정하지 않음.

- **결과 설명 정답** video 24.7, fused VAS 27.1, AutoShot 34.8 R@1.
- **논문 내 역할 정답** 풍부한 caption 및 의미적 segment 구성의 training signal 근거.
- **재현 설정 정답** ViT-B/BERT-B ablation, row별 caption fusion/segmentation 조건 보존. Table 17–18 Stage2 ablation 입력은 8×224×224.

논문 내 역할을 확인할 추가 근거는 PDF p.13 §5.4.3 Caption Fusion, PDF p.15 Table 18.

평가 문항 `INTERN-FULL-18-R`, `INTERN-FULL-18-S`, `INTERN-FULL-18-L`

### INTERN-E19 Stage3 Q-Former instruction 사용 효과는?

비교 조건은 with instruction, without instruction. 평가 대상은 MVBench/NextQA/EgoSchema. Q-Former에 instruction을 넣는지 바꿔 QA 비교.

근거는 PDF p.14 §5.4.4, PDF p.15 Table 19. 주 Stage3 model 비교와 별도 intervention.

- **결과 설명 정답** with:59.9/79.0/52.9, without:60.4/78.6/55.8. NextQA만 방향이 다름.
- **논문 내 역할 정답** instruction conditioning의 일반화 한계를 보이는 설계 선택 근거.
- **재현 설정 정답** NextQA는 instruction training에 포함되었다는 조건을 보존.

논문 내 역할을 확인할 추가 근거는 PDF p.14 §5.4.4, PDF p.15 Table 19.

평가 문항 `INTERN-FULL-19-R`, `INTERN-FULL-19-S`, `INTERN-FULL-19-L`

### INTERN-E20 feature extraction layer가 localization에 미치는 영향은?

비교 조건은 last-1…last-7, 1B/6B. 평가 대상은 THUMOS14/ActivityNet/HACS/FineAction. 추출 feature layer를 바꾸고 ActionFormer 성능 비교.

근거는 PDF p.25 Appendix C.1, PDF p.26 Table 23. 주 Table 7의 모델 비교와 다른 조작이며 각 layer는 조건.

- **결과 설명 정답** 6B THUMOS14는 last-1 70.3, last-6 72.0.
- **논문 내 역할 정답** 주 localization에서 feature layer를 선택하는 근거.
- **재현 설정 정답** backbone feature layer를 조작; downstream은 ActionFormer.

논문 내 역할을 확인할 추가 근거는 PDF p.25 Appendix C.1, PDF p.26 Table 23.

평가 문항 `INTERN-FULL-20-R`, `INTERN-FULL-20-S`, `INTERN-FULL-20-L`

### INTERN-E21 Stage2 matching 기반 multiple-choice QA 성능은?

비교 조건은 Stage2 6B, baselines. 평가 대상은 MSRVTT/LSMDC. 질문 선택지와 video를 정렬해 multiple-choice 정확도 비교.

근거는 PDF p.26 Table 25, PDF p.27 Appendix C.3. 주 Table 14와 model stage/추론 방법 차이로 분리.

- **결과 설명 정답** Table 25의 MSRVTT 94.4, LSMDC 76.9; LSMDC는 InternVideo 77.3보다 낮음. C.3 본문은 VATEX라고 쓰지만 Table 25 열은 LSMDC. 충돌을 보존하고 임의로 동일시하지 않음.
- **논문 내 역할 정답** 정렬 기반 표현이 multiple-choice QA로 전이되는 범위를 검토.
- **재현 설정 정답** Stage2 alignment 방식; Stage3 video LLM과 분리.

논문 내 역할을 확인할 추가 근거는 PDF p.26 Table 25, PDF p.27 Appendix C.3.

평가 문항 `INTERN-FULL-21-R`, `INTERN-FULL-21-S`, `INTERN-FULL-21-L`

### INTERN-E22 영화의 multi-scene/full-scene QA 성능은?

비교 조건은 VideoChat2+InternVideo2, baselines. 평가 대상은 MoVQA movie questions. 장면 범위·질문형태별 영화 QA 및 overall 정확도 비교.

근거는 PDF p.27 Appendix C.4, Table 26. 주 benchmark QA와 입력 장면 범위·별도 benchmark protocol 차이로 분리.

- **결과 설명 정답** 6B overall 40.1. 단일 clip QA와 동일 평가로 합치지 않음.
- **논문 내 역할 정답** 길고 복잡한 영화 장면 이해로의 적용 범위를 검사.
- **재현 설정 정답** MoVQA의 multi-scene/full-scene 조건을 보존.

논문 내 역할을 확인할 추가 근거는 PDF p.27 Appendix C.4, Table 26.

평가 문항 `INTERN-FULL-22-R`, `INTERN-FULL-22-S`, `INTERN-FULL-22-L`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `INTERN-02-C01` | INTERN-E01 | K400 top-1은 8→16프레임에서 91.9→92.1%로 상승 | PDF p.7 Table 2의 InternVideo2s1-6B 두 행, K400·Sth-Sthv2 열 |
| 결과 설명 · `INTERN-02-C02` | INTERN-E01 | Something-Something V2는 같은 조건에서 77.5→77.4%로 소폭 감소 | PDF p.7 Table 2의 InternVideo2s1-6B 두 행, K400·Sth-Sthv2 열 |
| 결과 설명 · `INTERN-02-C03` | INTERN-E01 | 두 결과 모두 Stage1 6B, 224 해상도, end-to-end finetuning 범위 | PDF p.7 Table 2의 InternVideo2s1-6B 두 행, K400·Sth-Sthv2 열 |
| 결과 설명 · `INTERN-03-C01` | INTERN-E10, INTERN-E11 | InternVideo2 Stage2 6B의 AudioCaps text-to-audio R@1은 zero-shot 37.1, finetuning 55.2 | PDF p.10 Table 12의 InternVideo2s2-6B 행 및 AudioCaps 열 |
| 결과 설명 · `INTERN-03-C02` | INTERN-E10, INTERN-E11 | 같은 모델·데이터셋의 두 평가 설정이며 점수 차이는 18.1%p | PDF p.10 Table 12의 InternVideo2s2-6B 행 및 AudioCaps 열 |
| 결과 설명 · `INTERN-04-C01` | INTERN-E14 | VideoChat2-HD-F16의 MVBench 67.2, Perception Test 63.4와 EgoSchema 60.0을 구별 | PDF p.11 Table 14의 F16·Gemini 1.5 Pro 행 및 §5.3 |
| 결과 설명 · `INTERN-04-C02` | INTERN-E14 | EgoSchema에서 Gemini 1.5 Pro 72.2가 더 높아 모든 벤치마크 우위를 주장할 수 없음 | PDF p.11 Table 14의 F16·Gemini 1.5 Pro 행 및 §5.3 |
| 재현 설정 · `INTERN-05-C01` | INTERN-E01, INTERN-E03, INTERN-E05, INTERN-E06 | Stage 1: A100 256개, 18일 | PDF p.6 §5 첫 단락의 단계별 compute |
| 재현 설정 · `INTERN-05-C02` | INTERN-E02, INTERN-E03, INTERN-E04, INTERN-E07, INTERN-E08, INTERN-E09, INTERN-E10, INTERN-E11, INTERN-E12, INTERN-E13 | Stage 2: A100 256개, 14일 | PDF p.6 §5 첫 단락의 단계별 compute |
| 재현 설정 · `INTERN-05-C03` | INTERN-E14 | Stage 3: A100 64개, 3일 | PDF p.6 §5 첫 단락의 단계별 compute |
| 재현 설정 · `INTERN-06-C01` | INTERN-E07, INTERN-E08 | 영상당 프레임 8개를 균일 샘플링 | PDF p.9 Tables 9–10의 검색 방향, PDF p.10 §5.2 영상 검색 평가 문단 |
| 재현 설정 · `INTERN-06-C02` | INTERN-E07, INTERN-E08 | text-to-video 및 video-to-text 양방향 R@1을 본문 표에서 보고 | PDF p.9 Tables 9–10의 검색 방향, PDF p.10 §5.2 영상 검색 평가 문단 |
| 재현 설정 · `INTERN-07-C01` | INTERN-E16 | 프레임 8개, 프레임당 224×224 입력 | PDF p.11 Table 16 캡션 |
| 재현 설정 · `INTERN-07-C02` | INTERN-E16 | Table 16의 finetuned action recognition ablation 조건으로 한정 | PDF p.11 Table 16 캡션 |
| 논문 내 역할 · `INTERN-L01-C01` | INTERN-E14 | VideoChat2에 InternVideo2 encoder를 사용하는 결과를 전이 가능한 영상 표현의 유용성과 연결 | PDF p.11 §5.3, Table 14 |
| 논문 내 역할 · `INTERN-L01-C02` | INTERN-E14 | MVBench·Perception Test의 강점과 EgoSchema에서 Gemini 1.5 Pro보다 낮은 결과를 함께 보존 | PDF p.11 §5.3, Table 14 |
| 논문 내 역할 · `INTERN-L01-C03` | INTERN-E14 | 결과만으로 encoder 외 모든 요소를 통제한 인과 효과 또는 world-model 능력 전체를 입증했다고 쓰지 않음 | PDF p.11 §5.3, Table 14 |
| 재현 설정 · `INTERN-FULL-01-S-C01` | INTERN-E01 | Stage1, end-to-end fine-tuning, 해당 6B 비교는 224 해상도. | PDF p.7 §5.1.1, Table 2, PDF p.11 Table 15의 Action Recognition 집계 |
| 논문 내 역할 · `INTERN-FULL-01-L-C01` | INTERN-E01 | video representation의 downstream 성능을 검증하나 프레임 증가가 모든 task에 유리하지 않음. | PDF p.7 §5.1.1, Table 2, PDF p.11 Table 15의 Action Recognition 집계 |
| 결과 설명 · `INTERN-FULL-02-R-C01` | INTERN-E02 | 6B K400 88.8, SSv2 67.7; SSv2 V-JEPA 72.2보다 낮음. | PDF p.7 §5.1.1, Table 3 |
| 재현 설정 · `INTERN-FULL-02-S-C01` | INTERN-E02 | backbone frozen, 추가 attention pooling head 학습. | PDF p.7 §5.1.1, Table 3 |
| 논문 내 역할 · `INTERN-FULL-02-L-C01` | INTERN-E02 | 표현의 전이성을 검증하되 전체 fine-tuning 결과와 같은 절차로 비교하지 않음. | PDF p.7 §5.1.1, Table 3 |
| 결과 설명 · `INTERN-FULL-03-R-C01` | INTERN-E03 | 6B Stage1→2: K400 82.0→84.2, SSv2 47.8→56.7. | PDF p.8 Table 4 |
| 재현 설정 · `INTERN-FULL-03-S-C01` | INTERN-E03 | 16×224 입력, backbone frozen, linear head. | PDF p.8 Table 4 |
| 논문 내 역할 · `INTERN-FULL-03-L-C01` | INTERN-E03 | Stage2 정렬 후에도 행동 정보가 전이됨을 검사. | PDF p.8 Table 4 |
| 결과 설명 · `INTERN-FULL-04-R-C01` | INTERN-E04 | K400 6B 72.7 < 1B 73.1; 모든 규모 증가가 이득은 아님. | PDF p.8 Tables 5–6, PDF p.11 Table 15의 Zero-shot Action Recognition 집계 |
| 재현 설정 · `INTERN-FULL-04-S-C01` | INTERN-E04 | Stage2, zero-shot, 8 frames; downstream classification fine-tuning과 구별. | PDF p.8 Tables 5–6, PDF p.11 Table 15의 Zero-shot Action Recognition 집계 |
| 논문 내 역할 · `INTERN-FULL-04-L-C01` | INTERN-E04 | 언어 정렬 표현의 zero-shot 전이 근거. | PDF p.8 Tables 5–6, PDF p.11 Table 15의 Zero-shot Action Recognition 집계 |
| 결과 설명 · `INTERN-FULL-05-R-C01` | INTERN-E05 | 6B mAP은 THUMOS14 72.0, HACS 43.3, ActivityNet 41.2, FineAction 27.7. | PDF p.8 §5.1.2, PDF p.9 Table 7 |
| 재현 설정 · `INTERN-FULL-05-S-C01` | INTERN-E05 | ActionFormer downstream head; feature-layer 선택은 Table 23 별도 ablation과 연결. | PDF p.8 §5.1.2, PDF p.9 Table 7 |
| 논문 내 역할 · `INTERN-FULL-05-L-C01` | INTERN-E05 | clip-level 표현의 시간 위치 검출 전이를 검증. | PDF p.8 §5.1.2, PDF p.9 Table 7 |
| 결과 설명 · `INTERN-FULL-06-R-C01` | INTERN-E06 | 6B AP 64.2 vs InternViT 63.4, Swin 60.3. | PDF p.9 §5.1.2, Table 8 |
| 재현 설정 · `INTERN-FULL-06-S-C01` | INTERN-E06 | Mask2Former + ViT adapter, YouTube-VIS 2019. | PDF p.9 §5.1.2, Table 8 |
| 논문 내 역할 · `INTERN-FULL-06-L-C01` | INTERN-E06 | 다른 dense prediction task로 표현이 전이되는 근거. | PDF p.9 §5.1.2, Table 8 |
| 결과 설명 · `INTERN-FULL-07-R-C01` | INTERN-E07 | 6B MSRVTT R@1 T2V 55.9, V2T 53.7. 방향과 zero-shot 조건을 구별. | PDF p.9 §5.2.1, Table 9, PDF p.11 Table 15 Retrieval 집계, PDF p.26 Appendix C.2, Table 24 |
| 재현 설정 · `INTERN-FULL-07-S-C01` | INTERN-E07 | 주 비교 8 frames uniform sampling, R@1 양방향; Table 24의 4/8 frames와 R@5/10은 추가 조건/지표. | PDF p.9 §5.2.1, Table 9, PDF p.11 Table 15 Retrieval 집계, PDF p.26 Appendix C.2, Table 24 |
| 논문 내 역할 · `INTERN-FULL-07-L-C01` | INTERN-E07 | video-text alignment의 retrieval 전이 목적을 검증. | PDF p.9 §5.2.1, Table 9, PDF p.11 Table 15 Retrieval 집계, PDF p.26 Appendix C.2, Table 24 |
| 결과 설명 · `INTERN-FULL-08-R-C01` | INTERN-E08 | 6B MSRVTT R@1 T2V 62.8, V2T 60.2. | PDF p.9 §5.2.1, Table 10 |
| 재현 설정 · `INTERN-FULL-08-S-C01` | INTERN-E08 | 8 frames uniform sampling, R@1; dataset별 fine-tuning. | PDF p.9 §5.2.1, Table 10 |
| 논문 내 역할 · `INTERN-FULL-08-L-C01` | INTERN-E08 | 정렬 표현을 task에 적응시켰을 때의 성능 근거. | PDF p.9 §5.2.1, Table 10 |
| 결과 설명 · `INTERN-FULL-09-R-C01` | INTERN-E09 | Charades-STA R1@0.5는 1B 68.36, 6B 70.03. | PDF p.10 §5.2.2, Table 11 |
| 재현 설정 · `INTERN-FULL-09-S-C01` | INTERN-E09 | CG-DETR, QVHighlights와 Charades-STA; metric/threshold 보존. | PDF p.10 §5.2.2, Table 11 |
| 논문 내 역할 · `INTERN-FULL-09-L-C01` | INTERN-E09 | video-language 표현의 시간 구간 정렬 활용성을 검증. | PDF p.10 §5.2.2, Table 11 |
| 결과 설명 · `INTERN-FULL-10-R-C01` | INTERN-E10 | AudioCaps 37.1, Clotho v1/v2 17.4 R@1. | PDF p.10 §5.2.3, Table 12 |
| 재현 설정 · `INTERN-FULL-10-S-C01` | INTERN-E10 | zero-shot 영역과 fine-tuning 영역을 구별. | PDF p.10 §5.2.3, Table 12 |
| 논문 내 역할 · `INTERN-FULL-10-L-C01` | INTERN-E10 | audio까지 포함한 multimodal 정렬의 전이성 근거. | PDF p.10 §5.2.3, Table 12 |
| 결과 설명 · `INTERN-FULL-11-R-C01` | INTERN-E11 | AudioCaps 55.2, Clotho v1 25.3, v2 27.2. | PDF p.10 §5.2.3, Table 12 |
| 재현 설정 · `INTERN-FULL-11-S-C01` | INTERN-E11 | fine-tuning 결과이며 zero-shot 37.1과 조건을 구별. | PDF p.10 §5.2.3, Table 12 |
| 논문 내 역할 · `INTERN-FULL-11-L-C01` | INTERN-E11 | audio retrieval에 적응했을 때 얻는 성능 근거. | PDF p.10 §5.2.3, Table 12 |
| 결과 설명 · `INTERN-FULL-12-R-C01` | INTERN-E12 | Clotho-AQA 30.14, AMAVQA 80.51. | PDF p.10 Table 13(a), §5.2.3 |
| 재현 설정 · `INTERN-FULL-12-S-C01` | INTERN-E12 | fine-tuned audio QA이며 Table 14의 Stage3 video LLM QA와 구별. | PDF p.10 Table 13(a), §5.2.3 |
| 논문 내 역할 · `INTERN-FULL-12-L-C01` | INTERN-E12 | audio representation의 QA 활용을 검증. | PDF p.10 Table 13(a), §5.2.3 |
| 결과 설명 · `INTERN-FULL-13-R-C01` | INTERN-E13 | InternVideo2 98.6 vs BEATs 98.1. | PDF p.10 Table 13(b) |
| 재현 설정 · `INTERN-FULL-13-S-C01` | INTERN-E13 | ESC-50, fine-tuning, accuracy. | PDF p.10 Table 13(b) |
| 논문 내 역할 · `INTERN-FULL-13-L-C01` | INTERN-E13 | audio 표현의 분류 전이 근거. | PDF p.10 Table 13(b) |
| 재현 설정 · `INTERN-FULL-14-S-C01` | INTERN-E14 | Stage3 VideoChat2; F16 condition을 보존. | PDF p.11 §5.3, Table 14 |
| 결과 설명 · `INTERN-FULL-15-R-C01` | INTERN-E15 | 반복 동작 counting 사례에서 InternVideo2는 3회, Gemini는 6회로 답함. 선택 사례만으로 성공률을 계산하지 않음. | PDF p.12 Figs. 4–5, PDF p.13 Figs. 6–7, PDF p.14 Figs. 8–9 |
| 재현 설정 · `INTERN-FULL-15-S-C01` | INTERN-E15 | 논문에 제시된 동일 영상·질문·모델 답변을 비교. benchmark 전체 표본과 동일시하지 않음. | PDF p.12 Figs. 4–5, PDF p.13 Figs. 6–7, PDF p.14 Figs. 8–9 |
| 논문 내 역할 · `INTERN-FULL-15-L-C01` | INTERN-E15 | counting, 동작/사건/공간 이해의 능력과 실패를 정성적으로 보이는 목적. | PDF p.12 Figs. 4–5, PDF p.13 Figs. 6–7, PDF p.14 Figs. 8–9 |
| 결과 설명 · `INTERN-FULL-16-R-C01` | INTERN-E16 | 1B에서 VideoMAE teacher 추가 시 SSv2 76.5→77.1, K400 91.4→91.3. | PDF p.11 Table 16, PDF p.12 §5.4.2 |
| 논문 내 역할 · `INTERN-FULL-16-L-C01` | INTERN-E16 | 다중 teacher의 complementary knowledge 설계 근거이나 모든 task 개선은 아님. | PDF p.11 Table 16, PDF p.12 §5.4.2 |
| 결과 설명 · `INTERN-FULL-17-R-C01` | INTERN-E17 | 24.7→audio-text 24.0, audio-video-text 27.8, speech 추가 25.7. | PDF p.13 §5.4.3 Encoder Alignment, PDF p.15 Table 17 |
| 재현 설정 · `INTERN-FULL-17-S-C01` | INTERN-E17 | ViT-B/BERT-B ablation; 6B 주 모델 수치를 섞지 않음. | PDF p.13 §5.4.3 Encoder Alignment, PDF p.15 Table 17 |
| 재현 설정 · `INTERN-FULL-17-S-C02` | INTERN-E17 | Table 17–18 Stage2 ablation 입력은 8×224×224. | PDF p.13 §5.4.3 Encoder Alignment, PDF p.15 Table 17 |
| 논문 내 역할 · `INTERN-FULL-17-L-C01` | INTERN-E17 | alignment 구성 효과와 일부 modality 추가의 역효과를 검토. | PDF p.13 §5.4.3 Encoder Alignment, PDF p.15 Table 17 |
| 결과 설명 · `INTERN-FULL-18-R-C01` | INTERN-E18 | video 24.7, fused VAS 27.1, AutoShot 34.8 R@1. | PDF p.13 §5.4.3 Caption Fusion, PDF p.15 Table 18 |
| 재현 설정 · `INTERN-FULL-18-S-C01` | INTERN-E18 | ViT-B/BERT-B ablation, row별 caption fusion/segmentation 조건 보존. | PDF p.13 §5.4.3 Caption Fusion, PDF p.15 Table 18 |
| 재현 설정 · `INTERN-FULL-18-S-C02` | INTERN-E18 | Table 17–18 Stage2 ablation 입력은 8×224×224. | PDF p.13 §5.4.3 Caption Fusion, PDF p.15 Table 18 |
| 논문 내 역할 · `INTERN-FULL-18-L-C01` | INTERN-E18 | 풍부한 caption 및 의미적 segment 구성의 training signal 근거. | PDF p.13 §5.4.3 Caption Fusion, PDF p.15 Table 18 |
| 결과 설명 · `INTERN-FULL-19-R-C01` | INTERN-E19 | with:59.9/79.0/52.9, without:60.4/78.6/55.8. NextQA만 방향이 다름. | PDF p.14 §5.4.4, PDF p.15 Table 19 |
| 재현 설정 · `INTERN-FULL-19-S-C01` | INTERN-E19 | NextQA는 instruction training에 포함되었다는 조건을 보존. | PDF p.14 §5.4.4, PDF p.15 Table 19 |
| 논문 내 역할 · `INTERN-FULL-19-L-C01` | INTERN-E19 | instruction conditioning의 일반화 한계를 보이는 설계 선택 근거. | PDF p.14 §5.4.4, PDF p.15 Table 19 |
| 결과 설명 · `INTERN-FULL-20-R-C01` | INTERN-E20 | 6B THUMOS14는 last-1 70.3, last-6 72.0. | PDF p.25 Appendix C.1, PDF p.26 Table 23 |
| 재현 설정 · `INTERN-FULL-20-S-C01` | INTERN-E20 | backbone feature layer를 조작; downstream은 ActionFormer. | PDF p.25 Appendix C.1, PDF p.26 Table 23 |
| 논문 내 역할 · `INTERN-FULL-20-L-C01` | INTERN-E20 | 주 localization에서 feature layer를 선택하는 근거. | PDF p.25 Appendix C.1, PDF p.26 Table 23 |
| 결과 설명 · `INTERN-FULL-21-R-C01` | INTERN-E21 | Table 25의 MSRVTT 94.4, LSMDC 76.9; LSMDC는 InternVideo 77.3보다 낮음. | PDF p.26 Table 25, PDF p.27 Appendix C.3 |
| 결과 설명 · `INTERN-FULL-21-R-C02` | INTERN-E21 | C.3 본문은 VATEX라고 쓰지만 Table 25 열은 LSMDC. 충돌을 보존하고 임의로 동일시하지 않음. | PDF p.26 Table 25, PDF p.27 Appendix C.3 |
| 재현 설정 · `INTERN-FULL-21-S-C01` | INTERN-E21 | Stage2 alignment 방식; Stage3 video LLM과 분리. | PDF p.26 Table 25, PDF p.27 Appendix C.3 |
| 논문 내 역할 · `INTERN-FULL-21-L-C01` | INTERN-E21 | 정렬 기반 표현이 multiple-choice QA로 전이되는 범위를 검토. | PDF p.26 Table 25, PDF p.27 Appendix C.3 |
| 결과 설명 · `INTERN-FULL-22-R-C01` | INTERN-E22 | 6B overall 40.1. 단일 clip QA와 동일 평가로 합치지 않음. | PDF p.27 Appendix C.4, Table 26 |
| 재현 설정 · `INTERN-FULL-22-S-C01` | INTERN-E22 | MoVQA의 multi-scene/full-scene 조건을 보존. | PDF p.27 Appendix C.4, Table 26 |
| 논문 내 역할 · `INTERN-FULL-22-L-C01` | INTERN-E22 | 길고 복잡한 영화 장면 이해로의 적용 범위를 검사. | PDF p.27 Appendix C.4, Table 26 |

## Universal Soccer

[실험 목록](../unisoccer/inventory_reference.json) · [채점 기준 JSONL](../unisoccer/evaluation_draft.jsonl) · [원문 출처와 검토](../unisoccer/review.md) · [PDF](../unisoccer/paper.pdf)

### UNI-E01 MatchVision의 event classification 성능은?

비교 조건은 supervised/contrastive/hybrid, SN/Replay pretraining, baselines. 평가 대상은 SoccerNet-v2 curated test. 24-class 이벤트 분류의 backbone 및 pretraining 조건 비교.

근거는 PDF p.6 §5.1, Table 2, PDF p.7 §5.2, PDF p.17 Fig. 6 training curves. Appendix Fig. 6은 학습 과정 보조자료. Replay test Table 4 ablation과 분리.

- **결과 설명 정답** SoccerNet-only MatchVision 82.5 vs SigLIP 55.9 top-1.
- **논문 내 역할 정답** soccer-specific representation과 대규모 데이터 활용의 전이 근거.
- **재현 설정 정답** SoccerNet-v2 test 100 matches, 24 classes; 사전학습 후 backbone frozen downstream.

논문 내 역할을 확인할 추가 근거는 PDF p.6 §5.1, Table 2, PDF p.7 §5.2, PDF p.17 Fig. 6 training curves.

평가 문항 `UNI-02`, `UNI-05`, `UNI-06`, `UNI-FULL-01-S`, `UNI-FULL-01-L`

### UNI-E02 자동 경기 해설 생성 성능은?

비교 조건은 MatchVision/SigLIP 등, pretraining 조건. 평가 대상은 SoccerNet-Caption aligned test. 영상 feature를 LLM과 연결하여 caption metrics 평가.

근거는 PDF p.6 §5.1, Table 2, PDF p.7 §5.2. 같은 Table 2라도 event classification과 출력/평가 프로토콜이 달라 분리.

- **결과 설명 정답** hybrid SoccerReplay pretraining의 CIDEr 44.18. 이벤트 정확도와 metric을 혼용하지 않음.
- **논문 내 역할 정답** event 정보가 자연어 해설 생성에 쓰이는지 검증.
- **재현 설정 정답** SoccerNet-Caption test와 정렬한 49 matches; caption metrics.

논문 내 역할을 확인할 추가 근거는 PDF p.6 §5.1, Table 2, PDF p.7 §5.2.

평가 문항 `UNI-05`, `UNI-06`, `UNI-FULL-02-R`, `UNI-FULL-02-S`, `UNI-FULL-02-L`

### UNI-E03 foul recognition으로 전이되는가?

비교 조건은 MatchVision, baselines, mean/max pooling. 평가 대상은 SoccerNet-MVFouls. multi-view feature pooling 후 foul type top-1/top-2 및 severity top-1 비교.

근거는 PDF p.7 Table 3, PDF p.18 Appendix Table 10. Appendix Table 10은 동일 benchmark baseline 확장.

- **결과 설명 정답** Mean: foul type top-1 .44/top-2 .53/severity top-1 .58; Max: .35/.70/.46.
- **논문 내 역할 정답** pretrained feature의 multi-view foul 판정 전이성을 검사.
- **재현 설정 정답** MatchVision frozen feature 평가이며 joint-finetuned baselines와 조건 차이를 명시.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Table 3, PDF p.18 Appendix Table 10.

평가 문항 `UNI-03`, `UNI-06`, `UNI-FULL-03-S`, `UNI-FULL-03-L`

### UNI-E04 pretraining 방식과 추가 데이터가 event 분류에 미치는 영향은?

비교 조건은 supervised/contrastive/hybrid, Replay 사용 유무. 평가 대상은 SoccerReplay-1988 test. 별도 Replay test에서 학습 방식×데이터 ablation.

근거는 PDF p.7 Table 4, PDF p.8 Fig. 4 event classification examples. 주 비교와 평가 split/ablation 설계가 다름. 선택 예시는 동일 조건의 supporting views.

- **결과 설명 정답** top-1: supervised 62.67→68.03, contrastive 46.97→57.41, hybrid 56.86→63.59.
- **논문 내 역할 정답** 새 데이터 및 학습 방식 선택을 검토하는 근거.
- **재현 설정 정답** SoccerReplay test 300 matches. 주 Table 2의 SoccerNet test와 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Table 4, PDF p.8 Fig. 4 event examples, PDF p.18 Fig. 7 event examples.

평가 문항 `UNI-FULL-04-R`, `UNI-FULL-04-S`, `UNI-FULL-04-L`

### UNI-E05 해설에서 데이터 및 업데이트 모듈의 영향은?

비교 조건은 MT vs MT+SR, visual/LLM/joint update. 평가 대상은 SoccerReplay commentary test. pretraining 데이터와 downstream module update를 ablate.

근거는 PDF p.8 §5.3, Table 5, PDF p.17 commentary setup, PDF p.19 Fig. 8, PDF p.20 Fig. 9, PDF p.8 Fig. 4 commentary examples, PDF p.18 Fig. 7 commentary examples. 주 caption comparison과 별도 update intervention. Figures 8–9는 예시로 연결.

- **결과 설명 정답** CIDEr visual-only 45.85 > joint 43.18. joint가 모든 지표 최고라는 결론은 성립하지 않음.
- **논문 내 역할 정답** 유연한 downstream adaptation을 검토하나 joint update가 일관되게 더 좋다고 주장하지 않음.
- **재현 설정 정답** LLM LoRA rank16, original weights frozen, 32 queries. visual/LLM 학습 여부는 해당 행에 따라 다름.

논문 내 역할을 확인할 추가 근거는 PDF p.8 §5.3, Table 5, PDF p.17 commentary setup, PDF p.19 Fig. 8, PDF p.20 Fig. 9.

평가 문항 `UNI-04`, `UNI-L01`, `UNI-FULL-05-S`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `UNI-02-C01` | UNI-E01 | MatchVision 82.5%, SigLIP 55.9%, 차이 26.6%p | PDF p.6 Table 2, Supervised Classification의 SN-only 행 |
| 결과 설명 · `UNI-02-C02` | UNI-E01 | Supervised Classification 단락의 SN만 체크된 두 행으로 한정 | PDF p.6 Table 2, Supervised Classification의 SN-only 행 |
| 결과 설명 · `UNI-03-C01` | UNI-E03 | Frozen MatchVision의 foul type top-1은 Mean 0.44, Max 0.35로 Mean이 높음 | PDF p.7 Table 3의 MatchVision Mean·Max 행 |
| 결과 설명 · `UNI-03-C02` | UNI-E03 | Foul type top-2는 Max 0.70, Mean 0.53으로 Max가 높음 | PDF p.7 Table 3의 MatchVision Mean·Max 행 |
| 결과 설명 · `UNI-03-C03` | UNI-E03 | Severity top-1은 Mean 0.58, Max 0.46으로 Mean이 높음 | PDF p.7 Table 3의 MatchVision Mean·Max 행 |
| 결과 설명 · `UNI-04-C01` | UNI-E05 | MatchTime+SoccerReplay-1988 조건에서 시각 인코더만 학습한 CIDEr는 45.85, 둘 다 학습한 값은 43.18 | PDF p.8 Table 5, MatchTime & SoccerReplay-1988의 V-only와 V+L 행 |
| 결과 설명 · `UNI-04-C02` | UNI-E05 | 두 모듈 공동 학습 행은 ROUGE-L 25.54로 시각 인코더만 학습한 25.35보다 높아, 결론이 지표에 따라 달라짐 | PDF p.8 Table 5, MatchTime & SoccerReplay-1988의 V-only와 V+L 행 |
| 재현 설정 · `UNI-05-C01` | UNI-E01, UNI-E02 | 1 FPS, 주석 시점 주변 30초 윈도우 | PDF p.5 §5.1 Implementation Details 첫 문단 |
| 재현 설정 · `UNI-05-C02` | UNI-E01, UNI-E02 | 프레임 해상도 224×224 | PDF p.5 §5.1 Implementation Details 첫 문단 |
| 재현 설정 · `UNI-06-C01` | UNI-E01, UNI-E02, UNI-E03 | 기본은 visual encoder를 고정하고 task-specific head를 학습, 학습률 1e−4로 30 epochs | PDF p.6 §5.1 Downstream Tasks 단락 |
| 재현 설정 · `UNI-06-C02` | UNI-E01, UNI-E02, UNI-E03 | 배치 크기 이벤트 분류 40, 해설 생성 32, 파울 인식 8 | PDF p.6 §5.1 Downstream Tasks 단락 |
| 논문 내 역할 · `UNI-L01-C01` | UNI-E05 | 시각 encoder와 LLM decoder 공동 fine-tuning이 개선에 활용될 수 있다는 설명에 Table 5를 연결 | PDF p.8 Table 5 및 §5.3 이어지는 해석 |
| 논문 내 역할 · `UNI-L01-C02` | UNI-E05 | MatchTime+SoccerReplay-1988에서 V-only CIDEr 45.85와 V+L 43.18을 보존 | PDF p.8 Table 5 및 §5.3 이어지는 해석 |
| 논문 내 역할 · `UNI-L01-C03` | UNI-E05 | 같은 조건 ROUGE-L은 V+L 25.54와 V-only 25.35로 공동 학습의 이득은 지표별이며 항상 최고라는 주장은 지지하지 않음 | PDF p.8 Table 5 및 §5.3 이어지는 해석 |
| 재현 설정 · `UNI-FULL-01-S-C01` | UNI-E01 | SoccerNet-v2 test 100 matches, 24 classes; 사전학습 후 backbone frozen downstream. | PDF p.6 §5.1, Table 2, PDF p.7 §5.2, PDF p.17 Fig. 6 training curves |
| 논문 내 역할 · `UNI-FULL-01-L-C01` | UNI-E01 | soccer-specific representation과 대규모 데이터 활용의 전이 근거. | PDF p.6 §5.1, Table 2, PDF p.7 §5.2, PDF p.17 Fig. 6 training curves |
| 결과 설명 · `UNI-FULL-02-R-C01` | UNI-E02 | hybrid SoccerReplay pretraining의 CIDEr 44.18. 이벤트 정확도와 metric을 혼용하지 않음. | PDF p.6 §5.1, Table 2, PDF p.7 §5.2 |
| 재현 설정 · `UNI-FULL-02-S-C01` | UNI-E02 | SoccerNet-Caption test와 정렬한 49 matches; caption metrics. | PDF p.6 §5.1, Table 2, PDF p.7 §5.2 |
| 논문 내 역할 · `UNI-FULL-02-L-C01` | UNI-E02 | event 정보가 자연어 해설 생성에 쓰이는지 검증. | PDF p.6 §5.1, Table 2, PDF p.7 §5.2 |
| 재현 설정 · `UNI-FULL-03-S-C01` | UNI-E03 | MatchVision frozen feature 평가이며 joint-finetuned baselines와 조건 차이를 명시. | PDF p.7 Table 3, PDF p.18 Appendix Table 10 |
| 논문 내 역할 · `UNI-FULL-03-L-C01` | UNI-E03 | pretrained feature의 multi-view foul 판정 전이성을 검사. | PDF p.7 Table 3, PDF p.18 Appendix Table 10 |
| 결과 설명 · `UNI-FULL-04-R-C01` | UNI-E04 | top-1: supervised 62.67→68.03, contrastive 46.97→57.41, hybrid 56.86→63.59. | PDF p.7 Table 4, PDF p.8 Fig. 4 event classification examples |
| 재현 설정 · `UNI-FULL-04-S-C01` | UNI-E04 | SoccerReplay test 300 matches. 주 Table 2의 SoccerNet test와 구별. | PDF p.7 Table 4, PDF p.8 Fig. 4 event classification examples |
| 논문 내 역할 · `UNI-FULL-04-L-C01` | UNI-E04 | 새 데이터 및 학습 방식 선택을 검토하는 근거. | PDF p.7 Table 4, PDF p.8 Fig. 4 event classification examples, PDF p.8 Fig. 4 event examples, PDF p.18 Fig. 7 event examples |
| 재현 설정 · `UNI-FULL-05-S-C01` | UNI-E05 | LLM LoRA rank16, original weights frozen, 32 queries. visual/LLM 학습 여부는 해당 행에 따라 다름. | PDF p.8 §5.3, Table 5, PDF p.17 commentary setup, PDF p.19 Fig. 8, PDF p.20 Fig. 9, PDF p.8 Fig. 4 commentary examples, PDF p.18 Fig. 7 commentary examples |

## Soccer-CLIP

[실험 목록](../soccerclip/inventory_reference.json) · [채점 기준 JSONL](../soccerclip/evaluation_draft.jsonl) · [원문 출처와 검토](../soccerclip/review.md)

### CLIP-E01 SoccerNet-v2 action spotting에서 성능은?

비교 조건은 Soccer-CLIP, COMEDIAN 등. 평가 대상은 SoccerNet-v2. tight average mAP로 주 baseline 비교, class별 결과 보조 분석.

근거는 PDF p.7 §IV-A, PDF p.8 Table 1, PDF p.9 Fig. 6. Fig. 6 class breakdown은 동일 평가의 supporting view.

- **결과 설명 정답** t-AmAP75.7 vs COMEDIAN73.1;차이2.6%p.
- **논문 내 역할 정답** soccer-specific visual-language representation의 action spotting 활용 근거.
- **재현 설정 정답** train300/val100/test100 matches,17 classes,2fps398×224.

논문 내 역할을 확인할 추가 근거는 PDF p.7 §IV-A, PDF p.8 Table 1, PDF p.9 Fig. 6.

평가 문항 `CLIP-02`, `CLIP-04`, `CLIP-05`, `CLIP-FULL-01-L`

### CLIP-E02 Tennis7에서도 action recognition 성능을 얻는가?

비교 조건은 Soccer-CLIP, baselines. 평가 대상은 Tennis7. tennis action recognition accuracy 비교.

근거는 PDF p.7 §IV-A.1, PDF p.8 Table 2. SoccerNet과 데이터/출력/평가 프로토콜 차이로 분리.

- **결과 설명 정답** Tennis7 accuracy93.8. SoccerNet t-AmAP와 지표를 구별.
- **논문 내 역할 정답** soccer 외 스포츠 task에 대한 제한적 확장성 검증.
- **재현 설정 정답** 5 matches train4592/val1142 clips,4 test matches2509 clips;30fps224×224,32 consecutive frames.

논문 내 역할을 확인할 추가 근거는 PDF p.7 §IV-A.1, PDF p.8 Table 2.

평가 문항 `CLIP-03`, `CLIP-06`, `CLIP-FULL-02-L`

### CLIP-E03 text/visual prompt 구성의 영향은?

비교 조건은 no prompts, manual, LLM, prompt learner, visual prompts. 평가 대상은 SoccerNet-v2. prompt 구성 변형의 action spotting 성능 비교.

근거는 PDF p.5 prompt construction, PDF p.8 Table 3, PDF p.10 Table 5 prompt conditions. Tables 3/5의 반복 prompt 변형은 같은 설계; loss 비교는 별도.

- **결과 설명 정답** LLM refinement+learned prefix+visual prompts 조합을 지지하며 manual prompt만으로 이득이 보장되지 않음.
- **논문 내 역할 정답** 도메인 언어와 영상의 prompt adaptation 설계 근거.
- **재현 설정 정답** LLM label refinement는 GPT-4, text prompt learner와 visual prompts 사용 여부를 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.5 prompt construction, PDF p.8 Table 3, PDF p.10 Table 5 prompt conditions.

평가 문항 `CLIP-FULL-03-R`, `CLIP-FULL-03-S`, `CLIP-FULL-03-L`

### CLIP-E04 augmentation 조합의 영향은?

비교 조건은 none, CutMix, MixUp, temporal masking, combinations. 평가 대상은 SoccerNet-v2. augmentation 조합을 바꾸어 spotting t-AmAP 비교.

근거는 PDF p.8 Table 4, PDF p.9 augmentation discussion, PDF p.10 Table 5 augmentation conditions. Tables 4/5의 중복 조건은 하나의 augmentation intervention.

- **결과 설명 정답** no augmentation74.6;조합 사용이 유리하다는 보고. 세부 unreadable cell을 만들어내지 않음.
- **논문 내 역할 정답** 학습 데이터 변형의 robustness/성능 역할을 검토.
- **재현 설정 정답** CutMix/MixUp/temporal masking 조합 사용 여부를 보존.

논문 내 역할을 확인할 추가 근거는 PDF p.8 Table 4, PDF p.9 augmentation discussion, PDF p.10 Table 5 augmentation conditions.

평가 문항 `CLIP-FULL-04-R`, `CLIP-FULL-04-S`, `CLIP-FULL-04-L`

### CLIP-E05 sequence length가 spotting 성능에 미치는 영향은?

비교 조건은 10/20/30/40 consecutive frames. 평가 대상은 SoccerNet-v2. 2fps에서 sequence length를 바꾼 성능/효율 비교.

근거는 PDF p.9 Fig. 7. 학습 default값을 추출하는 것과 별도 length sweep을 구별.

- **결과 설명 정답** 40 frames까지 증가 시 개선하나 효율을 고려해 기본30을 선택.
- **논문 내 역할 정답** temporal context 길이와 비용 사이 선택의 근거.
- **재현 설정 정답** 2fps,10/20/30/40 frames=5/10/15/20s. 이 실험의 consecutive sampling과 기본 sparse training 설명을 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.9 Fig. 7.

평가 문항 `CLIP-FULL-05-R`, `CLIP-FULL-05-S`, `CLIP-FULL-05-L`

### CLIP-E06 loss function의 영향은?

비교 조건은 cross-entropy, focal, balanced binary cross-entropy. 평가 대상은 SoccerNet-v2. loss를 바꾸어 spotting 성능 비교.

근거는 PDF p.10 Table 5, loss function discussion. 같은 Table 5라도 prompt/augmentation과 조작이 달라 독립 실험.

- **결과 설명 정답** 본문은 cross-entropy가 가장 우수하다고 보고. 확인하지 못한 cell 수치를 요구하지 않음.
- **논문 내 역할 정답** 기본 목적함수 선택 근거. 모든 불균형 데이터에서 CE가 우수하다고 확장하지 않음.
- **재현 설정 정답** cross-entropy/focal/balanced binary cross-entropy 비교.

논문 내 역할을 확인할 추가 근거는 PDF p.10 Table 5, loss function discussion.

평가 문항 `CLIP-FULL-06-R`, `CLIP-FULL-06-S`, `CLIP-FULL-06-L`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `CLIP-02-C01` | CLIP-E01 | Soccer-CLIP 75.7%, COMEDIAN 73.1% | PDF p.8 Table 1 및 §IV-B 첫 단락 |
| 결과 설명 · `CLIP-02-C02` | CLIP-E01 | 지표는 tight Average mAP(t-AmAP), 차이 +2.6%p | PDF p.8 Table 1 및 §IV-B 첫 단락 |
| 결과 설명 · `CLIP-03-C01` | CLIP-E02 | Tennis7 분류 정확도 93.8% | PDF p.8 Table 2 및 §IV-B Tennis7 단락 |
| 결과 설명 · `CLIP-03-C02` | CLIP-E02 | 연속 32프레임 RGB 입력으로 얻은 결과이며 §IV-A의 일반 supervised sparse 30프레임 설정과 구분 | PDF p.8 Table 2 및 §IV-B Tennis7 단락 |
| 재현 설정 · `CLIP-04-C01` | CLIP-E01 | 방송 영상 단위로 train 300개, validation 100개, test 100개 | PDF p.7 §IV-A.1 DATASET, SoccerNet 단락 |
| 재현 설정 · `CLIP-04-C02` | CLIP-E01 | 주석이 있는 행동 분류는 17개 | PDF p.7 §IV-A.1 DATASET, SoccerNet 단락 |
| 재현 설정 · `CLIP-05-C01` | CLIP-E01 | 시퀀스별 sparse 샘플링 30프레임 | PDF p.8 §IV-A.3 TRAINING |
| 재현 설정 · `CLIP-05-C02` | CLIP-E01 | Adam, 30 epochs | PDF p.8 §IV-A.3 TRAINING |
| 재현 설정 · `CLIP-05-C03` | CLIP-E01 | NVIDIA GeForce RTX 4090 1개 | PDF p.8 §IV-A.3 TRAINING |
| 재현 설정 · `CLIP-06-C01` | CLIP-E02 | 5경기에서 train 4,592 및 validation 1,142 샘플 | PDF p.7 §IV-A.1 DATASET, Tennis7 단락 |
| 재현 설정 · `CLIP-06-C02` | CLIP-E02 | 나머지 4경기에서 test 2,509 샘플 | PDF p.7 §IV-A.1 DATASET, Tennis7 단락 |
| 논문 내 역할 · `CLIP-FULL-01-L-C01` | CLIP-E01 | soccer-specific visual-language representation의 action spotting 활용 근거. | PDF p.7 §IV-A, PDF p.8 Table 1, PDF p.9 Fig. 6 |
| 논문 내 역할 · `CLIP-FULL-02-L-C01` | CLIP-E02 | soccer 외 스포츠 task에 대한 제한적 확장성 검증. | PDF p.7 §IV-A.1, PDF p.8 Table 2 |
| 결과 설명 · `CLIP-FULL-03-R-C01` | CLIP-E03 | LLM refinement+learned prefix+visual prompts 조합을 지지하며 manual prompt만으로 이득이 보장되지 않음. | PDF p.5 prompt construction, PDF p.8 Table 3, PDF p.10 Table 5 prompt conditions |
| 재현 설정 · `CLIP-FULL-03-S-C01` | CLIP-E03 | LLM label refinement는 GPT-4, text prompt learner와 visual prompts 사용 여부를 구별. | PDF p.5 prompt construction, PDF p.8 Table 3, PDF p.10 Table 5 prompt conditions |
| 논문 내 역할 · `CLIP-FULL-03-L-C01` | CLIP-E03 | 도메인 언어와 영상의 prompt adaptation 설계 근거. | PDF p.5 prompt construction, PDF p.8 Table 3, PDF p.10 Table 5 prompt conditions |
| 결과 설명 · `CLIP-FULL-04-R-C01` | CLIP-E04 | no augmentation74.6;조합 사용이 유리하다는 보고. 세부 unreadable cell을 만들어내지 않음. | PDF p.8 Table 4, PDF p.9 augmentation discussion, PDF p.10 Table 5 augmentation conditions |
| 재현 설정 · `CLIP-FULL-04-S-C01` | CLIP-E04 | CutMix/MixUp/temporal masking 조합 사용 여부를 보존. | PDF p.8 Table 4, PDF p.9 augmentation discussion, PDF p.10 Table 5 augmentation conditions |
| 논문 내 역할 · `CLIP-FULL-04-L-C01` | CLIP-E04 | 학습 데이터 변형의 robustness/성능 역할을 검토. | PDF p.8 Table 4, PDF p.9 augmentation discussion, PDF p.10 Table 5 augmentation conditions |
| 결과 설명 · `CLIP-FULL-05-R-C01` | CLIP-E05 | 40 frames까지 증가 시 개선하나 효율을 고려해 기본30을 선택. | PDF p.9 Fig. 7 |
| 재현 설정 · `CLIP-FULL-05-S-C01` | CLIP-E05 | 2fps,10/20/30/40 frames=5/10/15/20s. 이 실험의 consecutive sampling과 기본 sparse training 설명을 구별. | PDF p.9 Fig. 7 |
| 논문 내 역할 · `CLIP-FULL-05-L-C01` | CLIP-E05 | temporal context 길이와 비용 사이 선택의 근거. | PDF p.9 Fig. 7 |
| 결과 설명 · `CLIP-FULL-06-R-C01` | CLIP-E06 | 본문은 cross-entropy가 가장 우수하다고 보고. 확인하지 못한 cell 수치를 요구하지 않음. | PDF p.10 Table 5, loss function discussion |
| 재현 설정 · `CLIP-FULL-06-S-C01` | CLIP-E06 | cross-entropy/focal/balanced binary cross-entropy 비교. | PDF p.10 Table 5, loss function discussion |
| 논문 내 역할 · `CLIP-FULL-06-L-C01` | CLIP-E06 | 기본 목적함수 선택 근거. 모든 불균형 데이터에서 CE가 우수하다고 확장하지 않음. | PDF p.10 Table 5, loss function discussion |

## Pixels or Positions

[실험 목록](../pixels/inventory_reference.json) · [채점 기준 JSONL](../pixels/evaluation_draft.jsonl) · [원문 출처와 검토](../pixels/review.md) · [PDF](../pixels/paper.pdf)

### PIXELS-E01 tracking과 video modality 성능·비용은?

비교 조건은 tracking, video, frozen/fine-tuned. 평가 대상은 soccer group activity dataset. 같은 task에서 balanced accuracy/macro F1 및 학습비용 비교.

근거는 PDF p.5 §5.1, PDF p.6 Table 2, PDF p.7 Fig. 4, PDF p.8 Fig. 5. Fig. 4 class breakdown, Fig. 5 전체 구성 요약은 supporting views. 비용의 독립 프로토콜은 없음.

- **결과 설명 정답** tracking은 balanced accuracy/macro F1에서 우수하며 학습시간 약4 vs28 GPU-hours.
- **논문 내 역할 정답** 구조화된 공간 관계가 해당 task에서 유리하다는 주장 근거. 데이터 양을 직접 줄인 실험이라고 쓰지 않음.
- **재현 설정 정답** tracking 5 seeds, video single run; 불확실성 비교 조건이 다름.

논문 내 역할을 확인할 추가 근거는 PDF p.5 §5.1, PDF p.6 Table 2, PDF p.7 Fig. 4, PDF p.8 Fig. 5.

평가 문항 `PIXELS-02`, `PIXELS-05`, `PIXELS-06`, `PIXELS-L01`, `PIXELS-FULL-01-S`

### PIXELS-E02 video backbone과 freezing 효과는?

비교 조건은 VideoMAE-B/VideoMAEv2-B, frozen/fine-tuned. 평가 대상은 같은 group activity test. backbone×update 여부를 바꿔 balanced accuracy 비교.

근거는 PDF p.5 §5.1, PDF p.6 Table 3. 모달리티 간 비교와 별도 video 내부 ablation.

- **결과 설명 정답** VideoMAE-B 34.6→55.2; VideoMAEv2-B 49.3→60.9.
- **논문 내 역할 정답** video representation adaptation의 효과를 검토하나 optimizer 조건 차이도 보존.
- **재현 설정 정답** 일반 fine-tune batch16 lr1e-4, VideoMAEv2-B는 batch8 lr5e-5.

논문 내 역할을 확인할 추가 근거는 PDF p.5 §5.1, PDF p.6 Table 3.

평가 문항 `PIXELS-03`, `PIXELS-05`, `PIXELS-06`, `PIXELS-FULL-02-S`, `PIXELS-FULL-02-L`

### PIXELS-E03 graph convolution 종류의 영향은?

비교 조건은 GraphConv, GIN, GraphSAGE, EdgeConv. 평가 대상은 tracking group activity. graph layer 유형을 바꿔 accuracy/F1과 seed 변동 비교.

근거는 PDF p.7 Table 4. edge definition이나 temporal pooling과 다른 조작.

- **결과 설명 정답** GraphConv 76.3/56.5, GIN 77.8/57.0, GraphSAGE 75.9/56.9. EdgeConv 변동이 큼.
- **논문 내 역할 정답** tracking graph encoder의 선택 근거; 모든 metric에 동일 순위는 아님.
- **재현 설정 정답** 20-layer DeepGCN, residual/LayerNorm, max pooling, positional edges, 5 seeds.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Table 4.

평가 문항 `PIXELS-05`, `PIXELS-FULL-03-R`, `PIXELS-FULL-03-S`, `PIXELS-FULL-03-L`

### PIXELS-E04 graph edge 정의의 영향은?

비교 조건은 no/full, ball radius20, ball KNN8, distance15, KNN8, positional. 평가 대상은 tracking group activity. GIN에서 edge construction만 바꾼 비교.

근거는 PDF p.7 Table 5. 각 edge 방식은 하나의 설계 내 조건.

- **결과 설명 정답** positional 77.8/57.0 vs fully connected 71.4/49.8.
- **논문 내 역할 정답** 선수 간 공간 구조의 명시적 선택을 지지하는 근거.
- **재현 설정 정답** GIN + max temporal pooling, 5 seeds; edge radius와 K 값을 각 조건에 대응.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Table 5.

평가 문항 `PIXELS-05`, `PIXELS-FULL-04-R`, `PIXELS-FULL-04-S`, `PIXELS-FULL-04-L`

### PIXELS-E05 temporal aggregation의 영향은?

비교 조건은 max, mean, TCN, 기타 표의 집계. 평가 대상은 tracking group activity. 고정 graph encoder에서 temporal aggregation 비교.

근거는 PDF p.7 Table 6, PDF p.8 observed window discussion. video backbone ablation과 별도 temporal intervention.

- **결과 설명 정답** max balanced accuracy 77.8, TCN macro F1 58.4로 지표별 최적 방식이 다름.
- **논문 내 역할 정답** 집계 방식 선택과 metric tradeoff를 검토.
- **재현 설정 정답** GIN positional graph, 20 layers, 5 seeds, 관측 window 4.5s.

논문 내 역할을 확인할 추가 근거는 PDF p.7 Table 6, PDF p.8 observed window discussion.

평가 문항 `PIXELS-04`, `PIXELS-05`, `PIXELS-FULL-05-S`, `PIXELS-FULL-05-L`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `PIXELS-02-C01` | PIXELS-E01 | tracking은 balanced accuracy 77.8%, macro F1 57.0% | PDF p.6 Table 2와 §5.2 |
| 결과 설명 · `PIXELS-02-C02` | PIXELS-E01 | best video는 60.9%, 50.1% | PDF p.6 Table 2와 §5.2 |
| 결과 설명 · `PIXELS-02-C03` | PIXELS-E01 | 차이는 각각 +16.9%p, +6.9%p이며 이 SoccerNet-GAR 비교에 적용 | PDF p.6 Table 2와 §5.2 |
| 결과 설명 · `PIXELS-03-C01` | PIXELS-E02 | VideoMAE-B 34.6→55.2%로 +20.6%p | PDF p.6 Table 3과 Video Backbone Variants 단락 |
| 결과 설명 · `PIXELS-03-C02` | PIXELS-E02 | VideoMAEv2-B 49.3→60.9%로 +11.6%p | PDF p.6 Table 3과 Video Backbone Variants 단락 |
| 결과 설명 · `PIXELS-03-C03` | PIXELS-E02 | 최고 balanced accuracy는 finetuned VideoMAEv2-B지만 절대 개선폭은 VideoMAE-B가 큼 | PDF p.6 Table 3과 Video Backbone Variants 단락 |
| 결과 설명 · `PIXELS-04-C01` | PIXELS-E05 | MaxPool이 balanced accuracy 77.8±0.7%로 최고 | PDF p.7 Table 6, Temporal Aggregation Ablation |
| 결과 설명 · `PIXELS-04-C02` | PIXELS-E05 | TCN이 macro F1 58.4±0.6%로 최고. MaxPool F1은 57.0±0.9% | PDF p.7 Table 6, Temporal Aggregation Ablation |
| 결과 설명 · `PIXELS-04-C03` | PIXELS-E05 | 기준은 보고된 평균값의 순위. 통계적 우열로 확대하지 않음 | PDF p.7 Table 6, Temporal Aggregation Ablation |
| 재현 설정 · `PIXELS-05-C01` | PIXELS-E01, PIXELS-E02, PIXELS-E03, PIXELS-E04, PIXELS-E05 | tracking 결과는 5개 random seed의 평균±표준편차 | PDF p.6 §5.2 Main Results의 반복 실행 설명 |
| 재현 설정 · `PIXELS-05-C02` | PIXELS-E01, PIXELS-E02, PIXELS-E03, PIXELS-E04, PIXELS-E05 | video 결과는 계산 제약으로 single run | PDF p.6 §5.2 Main Results의 반복 실행 설명 |
| 재현 설정 · `PIXELS-06-C01` | PIXELS-E01, PIXELS-E02 | 일반 video fine-tuning LR=1e−4, batch size=16 | PDF p.5 §5.1 Training 단락 |
| 재현 설정 · `PIXELS-06-C02` | PIXELS-E01, PIXELS-E02 | VideoMAEv2-B fine-tuning LR=5e−5, batch size=8 | PDF p.5 §5.1 Training 단락 |
| 재현 설정 · `PIXELS-06-C03` | PIXELS-E01, PIXELS-E02 | video에는 AdamW와 weight decay 1e−4를 사용 | PDF p.5 §5.1 Training 단락 |
| 논문 내 역할 · `PIXELS-L01-C01` | PIXELS-E01 | 명시적 선수 공간 관계가 group activity recognition에 유용하다는 해석을 SoccerNet-GAR의 tracking/video 비교 결과에 연결 | PDF p.8 §7 Conclusion, PDF p.6 §5.2, Table 2 |
| 논문 내 역할 · `PIXELS-L01-C02` | PIXELS-E01 | balanced accuracy와 macro F1 이득을 제시하되 영상과 tracking의 입력·모델·학습 조건 차이가 있는 비교임을 보존 | PDF p.8 §7 Conclusion, PDF p.6 §5.2, Table 2 |
| 논문 내 역할 · `PIXELS-L01-C03` | PIXELS-E01 | 제공된 benchmark와 비교군을 넘어 모든 영상 이해 과제에서 tracking이 우월하거나 모델 크기만이 차이 원인이라고 주장하지 않음 | PDF p.8 §7 Conclusion, PDF p.6 §5.2, Table 2 |
| 재현 설정 · `PIXELS-FULL-01-S-C01` | PIXELS-E01 | tracking 5 seeds, video single run; 불확실성 비교 조건이 다름. | PDF p.5 §5.1, PDF p.6 Table 2, PDF p.7 Fig. 4, PDF p.8 Fig. 5 |
| 재현 설정 · `PIXELS-FULL-02-S-C01` | PIXELS-E02 | 일반 fine-tune batch16 lr1e-4, VideoMAEv2-B는 batch8 lr5e-5. | PDF p.5 §5.1, PDF p.6 Table 3 |
| 논문 내 역할 · `PIXELS-FULL-02-L-C01` | PIXELS-E02 | video representation adaptation의 효과를 검토하나 optimizer 조건 차이도 보존. | PDF p.5 §5.1, PDF p.6 Table 3 |
| 결과 설명 · `PIXELS-FULL-03-R-C01` | PIXELS-E03 | GraphConv 76.3/56.5, GIN 77.8/57.0, GraphSAGE 75.9/56.9. EdgeConv 변동이 큼. | PDF p.7 Table 4 |
| 재현 설정 · `PIXELS-FULL-03-S-C01` | PIXELS-E03 | 20-layer DeepGCN, residual/LayerNorm, max pooling, positional edges, 5 seeds. | PDF p.7 Table 4 |
| 논문 내 역할 · `PIXELS-FULL-03-L-C01` | PIXELS-E03 | tracking graph encoder의 선택 근거; 모든 metric에 동일 순위는 아님. | PDF p.7 Table 4 |
| 결과 설명 · `PIXELS-FULL-04-R-C01` | PIXELS-E04 | positional 77.8/57.0 vs fully connected 71.4/49.8. | PDF p.7 Table 5 |
| 재현 설정 · `PIXELS-FULL-04-S-C01` | PIXELS-E04 | GIN + max temporal pooling, 5 seeds; edge radius와 K 값을 각 조건에 대응. | PDF p.7 Table 5 |
| 논문 내 역할 · `PIXELS-FULL-04-L-C01` | PIXELS-E04 | 선수 간 공간 구조의 명시적 선택을 지지하는 근거. | PDF p.7 Table 5 |
| 재현 설정 · `PIXELS-FULL-05-S-C01` | PIXELS-E05 | GIN positional graph, 20 layers, 5 seeds, 관측 window 4.5s. | PDF p.7 Table 6, PDF p.8 observed window discussion |
| 논문 내 역할 · `PIXELS-FULL-05-L-C01` | PIXELS-E05 | 집계 방식 선택과 metric tradeoff를 검토. | PDF p.7 Table 6, PDF p.8 observed window discussion |

## Player-aware EPV

[실험 목록](../epv/inventory_reference.json) · [채점 기준 JSONL](../epv/evaluation_draft.jsonl) · [원문 출처와 검토](../epv/review.md) · [PDF](../epv/paper.pdf)

### EPV-E01 EPV 아키텍처별 예측 품질은?

비교 조건은 MLP/attention, 22/20 features, player tokens. 평가 대상은 30-match state/action dataset. 경기 단위 out-of-fold 비교에서 NLL, correlation, error metrics 평가.

근거는 PDF p.4 §2.3, PDF p.8 Table 1, PDF p.9 Fig. 2, PDF p.7 §2.5 evaluation protocol. Fig. 2는 goal로 이어지는 한 possession의 EPV 시각화이며 같은 모델의 supporting example.

- **결과 설명 정답** 제안 20+player tokens MLP의 Pearson .2370 vs tabular baseline .2173. Action NLL은 20+player tokens attention .5902 < 제안 MLP .5921.
- **논문 내 역할 정답** context-conditioned EPV 기반의 정확성을 검증하나 행동 선택의 인과 효과나 선수 능력 진실값은 아님.
- **재현 설정 정답** 6 folds: train20/val5/test5 matches, 3 seeds, 2,000 bootstrap. scalar branch AdamW lr.001 batch256.

논문 내 역할을 확인할 추가 근거는 PDF p.4 §2.3, PDF p.8 Table 1, PDF p.9 Fig. 2.

평가 문항 `EPV-02`, `EPV-04`, `EPV-05`, `EPV-06`, `EPV-FULL-01-L`

### EPV-E02 pass success CNN은 provider와 비교해 얼마나 정확한가?

비교 조건은 pass-success CNN, provider xPass. 평가 대상은 19,221 passes. 실제 패스 목적지에서 success probability를 산출해 AUC 비교.

근거는 PDF p.9 §3.1 pass-success validation, PDF p.10 AUC comparison. Appendix C.1 frequency baseline component loss와 비교대상/측정이 다름.

- **결과 설명 정답** CNN AUC .9396 vs provider .9178.
- **논문 내 역할 정답** 가상의 pass alternatives 평가에 사용하는 하위 모델의 타당성을 점검. 모든 가상 목적지 정확도가 검증된 것은 아님.
- **재현 설정 정답** 19,221 passes, 실제 destination에서의 success 평가.

논문 내 역할을 확인할 추가 근거는 PDF p.9 §3.1 pass-success validation, PDF p.10 AUC comparison.

평가 문항 `EPV-FULL-02-R`, `EPV-FULL-02-S`, `EPV-FULL-02-L`

### EPV-E03 선수 action tendency는 얼마나 안정적으로 측정되는가?

비교 조건은 pass/drive/shot tendencies, raw/centered. 평가 대상은 player-level action tendency. between-player variation과 match-level sampling noise를 비교하는 reliability를 raw/team-by-role centred 값에 적용. choice value 및 provider/EPV-added reliability도 비교.

근거는 PDF p.7 §2.5 reliability, PDF p.10 §3.2, Table 2. state-level 예측 평가와 평가 단위/분할 절차가 다름.

- **결과 설명 정답** pass/drive raw reliability .719, shot .401; centered pass .457, drive .464, shot 0.
- **논문 내 역할 정답** context를 제거한 개인 경향 측정의 안정성과 shot 한계를 점검.
- **재현 설정 정답** between-player variance 대 match-level noise의 reliability; prediction accuracy 또는 §4의 split-half correlation과 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.7 §2.5 reliability, PDF p.10 §3.2, Table 2.

평가 문항 `EPV-FULL-03-R`, `EPV-FULL-03-S`, `EPV-FULL-03-L`

### EPV-E04 standardized decision value는 held-out 실제 가치와 연결되는가?

비교 조건은 unadjusted, forward adjustment, team/role controls, failed-pass robustness. 평가 대상은 held-out recipient/action outcomes. 선택가치와 실제 결과의 회귀 및 후속 xG 연결을 검증.

근거는 PDF p.10 §3.3, PDF p.11 Table 3. 동일 타당성 질문의 회귀 및 robustness 조건. 미래 xG 연결은 보조 outcome으로 보존.

- **결과 설명 정답** 기본 slope .917 CI [.455,1.387]; team/role controls .562의 CI는 0을 포함.
- **논문 내 역할 정답** standardized choice value의 관측 타당성 근거이나 통제 후 유의성 약화로 인과/skill 단정을 피함.
- **재현 설정 정답** held-out 평가, forward adjustment와 team/role 통제를 구분. failed-pass 변형은 robustness condition.

논문 내 역할을 확인할 추가 근거는 PDF p.10 §3.3, PDF p.11 Table 3.

평가 문항 `EPV-03`, `EPV-L01`, `EPV-FULL-04-S`

### EPV-E05 synthetic policy에서 가치 지향 선택의 방향을 회수하는가?

비교 조건은 본문에 요약 보고된 synthetic policy variants. 평가 대상은 synthetic policy test. 본문은 synthetic tests의 확인 결과를 짧게 보고하며 상세 설계/수치가 부족함.

근거는 PDF p.10 §3.3 synthetic-policy tests 문장. 별도 synthetic protocol이 명시되어 포함. 상세가 부족해 인간 교차 검토 때 독립 항목 경계를 우선 확인.

- **결과 설명 정답** synthetic-policy test가 언급됨을 식별하되 표본수·효과량·세부 조작값을 만들어내지 않음.
- **논문 내 역할 정답** controlled value-oriented choice에 대한 보조 검증이라는 역할과 상세 근거의 한계를 함께 기록.
- **재현 설정 정답** 원문 확인 가능한 범위는 synthetic-policy test라는 요약. 구체 설정 미확인은 이 근거 범위에 한정.

논문 내 역할을 확인할 추가 근거는 PDF p.10 §3.3 synthetic-policy tests 문장.

평가 문항 `EPV-FULL-05-R`, `EPV-FULL-05-S`, `EPV-FULL-05-L`

### EPV-E06 압력과 위치를 통제하면 행동 선택은 어떻게 달라지는가?

비교 조건은 pressure/context, player/position. 평가 대상은 player policy action choices. 다른 context 변수를 고정한 위치·압력 조건별 관측 행동 차이를 비교하고 average-player policy의 예측과 대조. split/team robustness 검사.

근거는 PDF p.6 §2.4.4, PDF p.8 eligibility, PDF p.11 §4.1, Fig. 3, PDF p.12 §4.1 continuation. 위치·압력 조건별 관측/모형 비교를 한 설계로 연결. 실제 선수에게 무작위 intervention을 가한 실험이 아님.

- **결과 설명 정답** pressure별 pass 변화는 CB20.7, DM11.2, FB10.5, CF1.2 percentage points.
- **논문 내 역할 정답** 평균 행동 빈도와 다른 context-conditioned player tendency를 설명.
- **재현 설정 정답** 각 position–context group이 200 states 및10 matches 이상인 비교에 한정.500 random splits 및 leave-one-team robustness.

논문 내 역할을 확인할 추가 근거는 PDF p.6 §2.4.4, PDF p.8 eligibility, PDF p.11 §4.1, Fig. 3, PDF p.12 §4.1 continuation.

평가 문항 `EPV-FULL-06-R`, `EPV-FULL-06-S`, `EPV-FULL-06-L`

### EPV-E07 같은 상황에서 선수의 패스 방향 선택은 어떻게 다른가?

비교 조건은 players, middle/final third, pressure. 평가 대상은 conditional passing distributions. matched context에서 player policy를 바꿔 pass direction 분포를 비교.

근거는 PDF p.12 §4.2, PDF p.13 Fig. 4. action type 선택과 output·조건부 pass-direction protocol 차이로 분리.

- **결과 설명 정답** 중앙 압력에서 backward 증가13/12.9/12.2%p; forward response 비교 Holm p=.80을 차이의 확증으로 쓰지 않음.
- **논문 내 역할 정답** 상황과 분리한 개별 패스 성향을 묘사하되 policy model의 관찰적 해석 한계를 유지.
- **재현 설정 정답** matched context 및 player-policy 교체. 실제 다른 경기의 pass 빈도를 그대로 비교한 것이 아님.

논문 내 역할을 확인할 추가 근거는 PDF p.12 §4.2, PDF p.13 Fig. 4.

평가 문항 `EPV-FULL-07-R`, `EPV-FULL-07-S`, `EPV-FULL-07-L`

### EPV-E08 통합 player profile은 conventional profile과 어떻게 다른가?

비교 조건은 context-conditioned, conventional descriptors. 평가 대상은 player profile neighbourhoods. positioning heatmaps와 decision profiles의 within-position nearest-neighbour overlap 및 pairwise-distance correlation 비교, 사례 선수 해석.

근거는 PDF p.13 §4.3, PDF p.14 Fig. 5. 앞선 context intervention과 달리 profile-level similarity protocol.

- **결과 설명 정답** 3-neighbour overlap .305 CI [.244,.371], chance .290; distance Spearman .091 p=.060.
- **논문 내 역할 정답** 기존 요약과 구별되는 player description의 정보와 불확실성을 검토.
- **재현 설정 정답** 3 nearest neighbours; 같은 position의 illustrative profiles는 supporting examples.

논문 내 역할을 확인할 추가 근거는 PDF p.13 §4.3, PDF p.14 Fig. 5.

평가 문항 `EPV-FULL-08-R`, `EPV-FULL-08-S`, `EPV-FULL-08-L`

### EPV-E09 학습 경기 수에 따른 EPV 성능은?

비교 조건은 5/10/15/20/25 training matches. 평가 대상은 같은 held-out EPV folds. CNN은 고정하고 scalar model을 nested training subsets로 재학습.

근거는 PDF p.16 Appendix A protocol, PDF p.17 Table A.1 and Fig. A.1. 주 architecture 비교와 별도 학습량 intervention.

- **결과 설명 정답** non-shot correlation .216→.237(20 matches)→.240(25), NLL .608→.578.
- **논문 내 역할 정답** 제한된 경기 데이터 규모와 추가 데이터 이득을 검토.
- **재현 설정 정답** 6 folds×3 seeds, nested subsets;25 matches는 validation 포함, 20-match stopping epoch 사용.

논문 내 역할을 확인할 추가 근거는 PDF p.16 Appendix A, Table A1, PDF p.17 Fig. A1.

평가 문항 `EPV-FULL-09-R`, `EPV-FULL-09-S`, `EPV-FULL-09-L`

### EPV-E10 각 EPV component는 단순 baseline보다 나은가?

비교 조건은 learned components, fold-fit frequency/radial baselines. 평가 대상은 out-of-fold success/value components. component별 held-out loss와 baseline 대비 감소율 비교.

근거는 PDF p.21 Appendix C.1, PDF p.22 Table C1. provider AUC comparison과 baseline 및 metric 차이.

- **결과 설명 정답** failed drive −8.3%, failed pass −5.9% loss reduction은 악화; drive success30.2%, shot40.2%는 개선.
- **논문 내 역할 정답** EPV component의 유용성과 실패를 점검하는 보조 검증.
- **재현 설정 정답** 6 folds,3 seeds,2,000 bootstrap;component별 loss 종류를 다른 행과 직접 동일시하지 않음.

논문 내 역할을 확인할 추가 근거는 PDF p.21 Appendix C.1, PDF p.22 Table C1.

평가 문항 `EPV-FULL-10-R`, `EPV-FULL-10-S`, `EPV-FULL-10-L`

### EPV-E11 EPV와 provider OBV는 얼마나 일치하는가?

비교 조건은 EPV, OBV, position adjustment. 평가 대상은 17,412 actions, 63 outfield players. action values 및 player rankings의 상관을 비교.

근거는 PDF p.22 Appendix C.2, PDF p.23 Tables C2–C3, PDF p.24 Table C4. 단위별 상관은 같은 외부지표 검증의 outcomes.

- **결과 설명 정답** action Pearson .487 CI [.425,.547]; player Spearman .417, position-demeaned .358.
- **논문 내 역할 정답** 외부 가치 지표와의 수렴성을 검토하되 스케일/개념 일치나 ground truth로 동일시하지 않음.
- **재현 설정 정답** shot-ending 제외, gap≤15s, players≥450min;action-level과 player-level 분모 구별.

논문 내 역할을 확인할 추가 근거는 PDF p.22 Appendix C.2, PDF p.23 Tables C2–C3, PDF p.24 Table C4.

평가 문항 `EPV-FULL-11-R`, `EPV-FULL-11-S`, `EPV-FULL-11-L`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `EPV-02-C01` | EPV-E01 | 제안 20+player tokens MLP는 non-shot EPV Pearson r 0.2370으로 최고이며 tabular baseline은 0.2173 | PDF p.8 Table 1, Non-shot corr. 및 Action NLL 열 |
| 결과 설명 · `EPV-02-C02` | EPV-E01 | Action NLL은 20+player tokens attention의 0.5902가 제안 MLP의 0.5921보다 낮음 | PDF p.8 Table 1, Non-shot corr. 및 Action NLL 열 |
| 결과 설명 · `EPV-02-C03` | EPV-E01 | 상관과 NLL에서 우수한 모델이 달라 모든 지표 최고라고 결론내리지 않음 | PDF p.8 Table 1, Non-shot corr. 및 Action NLL 열 |
| 결과 설명 · `EPV-03-C01` | EPV-E04 | 기본 held-out slope 0.917, 95% CI [0.455, 1.387] | PDF p.10 §3.3 결과 해석, PDF p.11 Table 3의 기본 및 team-by-role control 행 |
| 결과 설명 · `EPV-03-C02` | EPV-E04 | team-by-role control 후 slope 0.562, CI [−0.137, 1.282] | PDF p.10 §3.3 결과 해석, PDF p.11 Table 3의 기본 및 team-by-role control 행 |
| 결과 설명 · `EPV-03-C03` | EPV-E04 | 통제 후 점추정은 양수이나 CI가 0을 포함해 관계를 확정할 수 없음 | PDF p.10 §3.3 결과 해석, PDF p.11 Table 3의 기본 및 team-by-role control 행 |
| 재현 설정 · `EPV-04-C01` | EPV-E01 | 30경기에서 5경기씩 6 fold | PDF p.7 §2.5 Evaluation Protocol 첫 단락 |
| 재현 설정 · `EPV-04-C02` | EPV-E01 | 한 fold당 train 20경기, validation 5경기, test 5경기 | PDF p.7 §2.5 Evaluation Protocol 첫 단락 |
| 재현 설정 · `EPV-04-C03` | EPV-E01 | 각 모델 3개 random seed | PDF p.7 §2.5 Evaluation Protocol 첫 단락 |
| 재현 설정 · `EPV-05-C01` | EPV-E01 | shared player-token encoder와 scalar heads를 AdamW, LR=0.001, batch size=256으로 공동 최적화 | PDF p.4 Figure 1 하단의 scalar heads 및 separate pass network 설명 |
| 재현 설정 · `EPV-05-C02` | EPV-E01 | validation 기준 early stopping. 별도로 학습한 pass CNN의 하이퍼파라미터로 일반화하지 않음 | PDF p.4 Figure 1 하단의 scalar heads 및 separate pass network 설명 |
| 재현 설정 · `EPV-06-C01` | EPV-E01 | 기본 불확실성 추정은 경기 단위 match-cluster bootstrap 리샘플 2,000회 | PDF p.7 §2.5 Evaluation Protocol, PDF p.8 Table 1 Note |
| 재현 설정 · `EPV-06-C02` | EPV-E01 | Table 1의 표기는 95% CI. 시드 수 3개, bootstrap 횟수 2,000회를 구별 | PDF p.7 §2.5 Evaluation Protocol, PDF p.8 Table 1 Note |
| 논문 내 역할 · `EPV-L01-C01` | EPV-E04 | 선수별 pass-recipient preference가 held-out decision value를 설명한다는 목적에 기본 slope 0.917와 CI [0.455,1.387]을 연결 | PDF p.10 §3.3, PDF p.11 Table 3 |
| 논문 내 역할 · `EPV-L01-C02` | EPV-E04 | team-by-role control 후 slope 0.562의 CI [−0.137,1.282]가 0을 포함해 해당 통제 결과는 불확정 | PDF p.10 §3.3, PDF p.11 Table 3 |
| 논문 내 역할 · `EPV-L01-C03` | EPV-E04 | 팀·역할 영향을 완전히 제거한 순수한 skill의 인과 효과로 확대하지 않음 | PDF p.10 §3.3, PDF p.11 Table 3 |
| 논문 내 역할 · `EPV-FULL-01-L-C01` | EPV-E01 | context-conditioned EPV 기반의 정확성을 검증하나 행동 선택의 인과 효과나 선수 능력 진실값은 아님. | PDF p.4 §2.3, PDF p.8 Table 1, PDF p.9 Fig. 2, PDF p.7 §2.5 evaluation protocol |
| 결과 설명 · `EPV-FULL-02-R-C01` | EPV-E02 | CNN AUC .9396 vs provider .9178. | PDF p.9 §3.1 pass-success validation, PDF p.10 AUC comparison |
| 재현 설정 · `EPV-FULL-02-S-C01` | EPV-E02 | 19,221 passes, 실제 destination에서의 success 평가. | PDF p.9 §3.1 pass-success validation, PDF p.10 AUC comparison |
| 논문 내 역할 · `EPV-FULL-02-L-C01` | EPV-E02 | 가상의 pass alternatives 평가에 사용하는 하위 모델의 타당성을 점검. 모든 가상 목적지 정확도가 검증된 것은 아님. | PDF p.9 §3.1 pass-success validation, PDF p.10 AUC comparison |
| 결과 설명 · `EPV-FULL-03-R-C01` | EPV-E03 | pass/drive raw reliability .719, shot .401; centered pass .457, drive .464, shot 0. | PDF p.7 §2.5 reliability, PDF p.10 §3.2, Table 2 |
| 재현 설정 · `EPV-FULL-03-S-C01` | EPV-E03 | between-player variance 대 match-level noise의 reliability; prediction accuracy 또는 §4의 split-half correlation과 구별. | PDF p.7 §2.5 reliability, PDF p.10 §3.2, Table 2 |
| 논문 내 역할 · `EPV-FULL-03-L-C01` | EPV-E03 | context를 제거한 개인 경향 측정의 안정성과 shot 한계를 점검. | PDF p.7 §2.5 reliability, PDF p.10 §3.2, Table 2 |
| 재현 설정 · `EPV-FULL-04-S-C01` | EPV-E04 | held-out 평가, forward adjustment와 team/role 통제를 구분. failed-pass 변형은 robustness condition. | PDF p.10 §3.3, PDF p.11 Table 3 |
| 결과 설명 · `EPV-FULL-05-R-C01` | EPV-E05 | synthetic-policy test가 언급됨을 식별하되 표본수·효과량·세부 조작값을 만들어내지 않음. | PDF p.10 §3.3 synthetic-policy tests 문장 |
| 재현 설정 · `EPV-FULL-05-S-C01` | EPV-E05 | 원문 확인 가능한 범위는 synthetic-policy test라는 요약. 구체 설정 미확인은 이 근거 범위에 한정. | PDF p.10 §3.3 synthetic-policy tests 문장 |
| 논문 내 역할 · `EPV-FULL-05-L-C01` | EPV-E05 | controlled value-oriented choice에 대한 보조 검증이라는 역할과 상세 근거의 한계를 함께 기록. | PDF p.10 §3.3 synthetic-policy tests 문장 |
| 결과 설명 · `EPV-FULL-06-R-C01` | EPV-E06 | pressure별 pass 변화는 CB20.7, DM11.2, FB10.5, CF1.2 percentage points. | PDF p.6 §2.4.4, PDF p.8 eligibility, PDF p.11 §4.1, Fig. 3, PDF p.12 §4.1 continuation |
| 재현 설정 · `EPV-FULL-06-S-C01` | EPV-E06 | 각 position–context group이 200 states 및10 matches 이상인 비교에 한정.500 random splits 및 leave-one-team robustness. | PDF p.6 §2.4.4, PDF p.8 eligibility, PDF p.11 §4.1, Fig. 3, PDF p.12 §4.1 continuation |
| 논문 내 역할 · `EPV-FULL-06-L-C01` | EPV-E06 | 평균 행동 빈도와 다른 context-conditioned player tendency를 설명. | PDF p.6 §2.4.4, PDF p.8 eligibility, PDF p.11 §4.1, Fig. 3, PDF p.12 §4.1 continuation |
| 결과 설명 · `EPV-FULL-07-R-C01` | EPV-E07 | 중앙 압력에서 backward 증가13/12.9/12.2%p; forward response 비교 Holm p=.80을 차이의 확증으로 쓰지 않음. | PDF p.12 §4.2, PDF p.13 Fig. 4 |
| 재현 설정 · `EPV-FULL-07-S-C01` | EPV-E07 | matched context 및 player-policy 교체. 실제 다른 경기의 pass 빈도를 그대로 비교한 것이 아님. | PDF p.12 §4.2, PDF p.13 Fig. 4 |
| 논문 내 역할 · `EPV-FULL-07-L-C01` | EPV-E07 | 상황과 분리한 개별 패스 성향을 묘사하되 policy model의 관찰적 해석 한계를 유지. | PDF p.12 §4.2, PDF p.13 Fig. 4 |
| 결과 설명 · `EPV-FULL-08-R-C01` | EPV-E08 | 3-neighbour overlap .305 CI [.244,.371], chance .290; distance Spearman .091 p=.060. | PDF p.13 §4.3, PDF p.14 Fig. 5 |
| 재현 설정 · `EPV-FULL-08-S-C01` | EPV-E08 | 3 nearest neighbours; 같은 position의 illustrative profiles는 supporting examples. | PDF p.13 §4.3, PDF p.14 Fig. 5 |
| 논문 내 역할 · `EPV-FULL-08-L-C01` | EPV-E08 | 기존 요약과 구별되는 player description의 정보와 불확실성을 검토. | PDF p.13 §4.3, PDF p.14 Fig. 5 |
| 결과 설명 · `EPV-FULL-09-R-C01` | EPV-E09 | non-shot correlation .216→.237(20 matches)→.240(25), NLL .608→.578. | PDF p.16 Appendix A protocol, PDF p.17 Table A.1 and Fig. A.1 |
| 재현 설정 · `EPV-FULL-09-S-C01` | EPV-E09 | 6 folds×3 seeds, nested subsets;25 matches는 validation 포함, 20-match stopping epoch 사용. | PDF p.16 Appendix A protocol, PDF p.17 Table A.1 and Fig. A.1 |
| 논문 내 역할 · `EPV-FULL-09-L-C01` | EPV-E09 | 제한된 경기 데이터 규모와 추가 데이터 이득을 검토. | PDF p.16 Appendix A protocol, PDF p.17 Table A.1 and Fig. A.1, PDF p.16 Appendix A, Table A1, PDF p.17 Fig. A1 |
| 결과 설명 · `EPV-FULL-10-R-C01` | EPV-E10 | failed drive −8.3%, failed pass −5.9% loss reduction은 악화; drive success30.2%, shot40.2%는 개선. | PDF p.21 Appendix C.1, PDF p.22 Table C1 |
| 재현 설정 · `EPV-FULL-10-S-C01` | EPV-E10 | 6 folds,3 seeds,2,000 bootstrap;component별 loss 종류를 다른 행과 직접 동일시하지 않음. | PDF p.21 Appendix C.1, PDF p.22 Table C1 |
| 논문 내 역할 · `EPV-FULL-10-L-C01` | EPV-E10 | EPV component의 유용성과 실패를 점검하는 보조 검증. | PDF p.21 Appendix C.1, PDF p.22 Table C1 |
| 결과 설명 · `EPV-FULL-11-R-C01` | EPV-E11 | action Pearson .487 CI [.425,.547]; player Spearman .417, position-demeaned .358. | PDF p.22 Appendix C.2, PDF p.23 Tables C2–C3, PDF p.24 Table C4 |
| 재현 설정 · `EPV-FULL-11-S-C01` | EPV-E11 | shot-ending 제외, gap≤15s, players≥450min;action-level과 player-level 분모 구별. | PDF p.22 Appendix C.2, PDF p.23 Tables C2–C3, PDF p.24 Table C4 |
| 논문 내 역할 · `EPV-FULL-11-L-C01` | EPV-E11 | 외부 가치 지표와의 수렴성을 검토하되 스케일/개념 일치나 ground truth로 동일시하지 않음. | PDF p.22 Appendix C.2, PDF p.23 Tables C2–C3, PDF p.24 Table C4 |

## HLAS

[실험 목록](../hlas/inventory_reference.json) · [채점 기준 JSONL](../hlas/evaluation_draft.jsonl) · [원문 출처와 검토](../hlas/review.md)

### HLAS-E01 장거리 재진입에서 HLAS 궤적은 NLP 해와 얼마나 가까운가?

비교 조건은 HLAS-Output, HLAS-Control, NLP (Pyomo/IPOPT). 평가 대상은 명목 초기조건의 shuttle latitude maximization. 훈련된 정책으로 생성한 궤적과 NLP 해의 도달 위도·종단 오차를 비교. 정책 호출 시간과 NLP 전체 풀이 시간의 보고 단위를 구별한다.

근거는 PDF p.11 §V.C.1, Fig. 6, PDF p.12 Fig. 7. Fig. 6 궤적과 Fig. 7 각도·행동 지속시간은 같은 비교의 결과. 실행시간 서술에 별도 측정 설계가 없으므로 이 비교의 속성으로 포함.

평가 문항 `HLAS-R01`, `HLAS-S01`, `HLAS-L01`

### HLAS-E02 HLAS의 표현·가변 행동 지속시간·anti-windup이 PPO 학습과 최종 결과에 어떤 차이를 만드는가?

비교 조건은 HLAS-Output, HLAS-Control, HLAS-Output-Fixed-τ, HLAS-Output-NoAntiWindUp, Baseline PPO. 평가 대상은 동일 장거리 shuttle 문제의 다섯 PPO 변형. Fig. 8 학습 추이와 Table II 사후 평가를 연결. 위도·terminal miss distance는 명목값, return은 평균, terminal miss는 1,000회 중 건수.

근거는 PDF p.12 §V.C.2, Fig. 8, PDF p.13 Tables I–II. 여러 변형의 동일 비교 설계를 한 항목으로 주석. Fixed-τ와 NoAntiWindUp은 비교 조건. Fig. 8을 독립 실험으로 중복 추출하지 않는다.

평가 문항 `HLAS-02`, `HLAS-04`, `HLAS-05`, `HLAS-06`, `HLAS-R02`, `HLAS-L02`

### HLAS-E03 고정 장애물 지도의 다양한 초기조건에서 HLAS-Control은 목표에 도달하며 NLP는 어떻게 작동하는가?

비교 조건은 HLAS-Control planner, NLP 및 warm-start 시도, 초기조건 변화. 평가 대상은 고정 debris map과 고정 목표, 무작위 초기조건 100개. 정책은 동일 고정 지도에서 100개 초기조건으로 평가. NLP의 수렴 어려움과 한 초기조건의 warm-start 실패 예시도 같은 문제의 비교 근거로 연결.

근거는 PDF p.13 §V.D.1, PDF p.14 Figs. 9–10 및 본문. 100개 궤적을 100개 실험으로 세지 않는다. Fig. 10은 비교 사례로 연결. 임의 지도·동적 장애물 일반화 실험으로 바꾸지 않는다.

평가 문항 `HLAS-03`, `HLAS-R03`, `HLAS-S02`, `HLAS-L03`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `HLAS-02-C01` | HLAS-E02 | HLAS-Fixed-τ 955건, HLAS-Output 0건, HLAS-Control 0건 | PDF p.13 Table II의 # Terminal Misses 열 |
| 결과 설명 · `HLAS-02-C02` | HLAS-E02 | 각 건수의 분모는 초기조건 섭동 1,000개 | PDF p.13 Table II의 # Terminal Misses 열 |
| 결과 설명 · `HLAS-03-C01` | HLAS-E03 | 평가한 100개 초기조건에서 장애물과 교차하지 않고 허용오차 범위 내에 도달했다고 보고 | PDF p.13 §V.D.1의 quasi-static map과 향후 연구 설명, PDF p.14 Fig. 9 및 100개 초기조건 결과 본문 |
| 결과 설명 · `HLAS-03-C02` | HLAS-E03 | 변한 것은 초기조건이며 장애물 배치와 목표 상태는 준정적이다. 임의의 새 지도에서도 같은 결과라고 일반화할 수 없다 | PDF p.13 §V.D.1의 quasi-static map과 향후 연구 설명, PDF p.14 Fig. 9 및 100개 초기조건 결과 본문 |
| 재현 설정 · `HLAS-04-C01` | HLAS-E02 | HLAS-Output은 steps per process 4,096과 batch size 128 | PDF p.13 Table I의 HLAS-Output·Baseline 행 |
| 재현 설정 · `HLAS-04-C02` | HLAS-E02 | Baseline은 steps per process 8,192와 batch size 256 | PDF p.13 Table I의 HLAS-Output·Baseline 행 |
| 재현 설정 · `HLAS-05-C01` | HLAS-E02 | 다섯 PPO 방법에 1,000개 무작위 초기조건을 평가 | PDF p.11 §V.C 훈련 초기조건 Δx 정의, PDF p.12 §V.C.2의 1,000 randomized initial conditions 설명, PDF p.13 Table II 캡션 |
| 재현 설정 · `HLAS-05-C02` | HLAS-E02 | 초기 상태는 x*=nominal 기준 ±0.5×Δx, 훈련에서 정의한 섭동 범위의 절반 | PDF p.11 §V.C 훈련 초기조건 Δx 정의, PDF p.12 §V.C.2의 1,000 randomized initial conditions 설명, PDF p.13 Table II 캡션 |
| 재현 설정 · `HLAS-06-C01` | HLAS-E02 | 최근 100 훈련 에피소드의 비할인 return 이동평균을 추적 | PDF p.12 §V.C.2 Figure 8 뒤의 model checkpoint 설명 |
| 재현 설정 · `HLAS-06-C02` | HLAS-E02 | 이 값이 종전 최고를 갱신할 때 네트워크 파라미터를 저장 | PDF p.12 §V.C.2 Figure 8 뒤의 model checkpoint 설명 |
| 결과 설명 · `HLAS-R01-C01` | HLAS-E01 | NLP 32.19°, HLAS-Control 31.05°, HLAS-Output 29.96°의 최종 위도를 조건에 맞게 대응 | PDF p.11 §V.C.1 및 Fig. 6 |
| 결과 설명 · `HLAS-R01-C02` | HLAS-E01 | HLAS-Control은 NLP 위도의 약 96%이며 NLP를 위도에서 능가했다고 쓰지 않음 | PDF p.11 §V.C.1 및 Fig. 6 |
| 결과 설명 · `HLAS-R01-C03` | HLAS-E01 | 약 0.001초는 policy network 입력 1회 평가이고 약 30초는 NLP 전체 궤적 풀이. 전체 궤적 30,000배 가속으로 단정하지 않음 | PDF p.11 §V.C.1 및 Fig. 6 |
| 결과 설명 · `HLAS-R02-C01` | HLAS-E02 | Table II 위도와 terminal miss distance는 nominal 초기조건, return은 1,000 초기조건 평균, misses는 1,000회 중 건수 | PDF p.12 §V.C.2, Fig. 8, PDF p.13 Table II |
| 결과 설명 · `HLAS-R02-C02` | HLAS-E02 | HLAS-Output 평균 return 34.67과 NoAntiWindUp 28.65를 연결. terminal miss는 각각 0과 7 | PDF p.12 §V.C.2, Fig. 8, PDF p.13 Table II |
| 결과 설명 · `HLAS-R02-C03` | HLAS-E02 | Fig. 8은 학습 return 추이이며 최종 사후 평가와 연결하되 동일 지표로 바꾸지 않음 | PDF p.12 §V.C.2, Fig. 8, PDF p.13 Table II |
| 결과 설명 · `HLAS-R03-C01` | HLAS-E03 | 장애물 없는 해를 초기값으로 제공한 NLP warm-start가 일부 초기조건에서 장애물 사이에 갇힌 사례를 제시 | PDF p.14 Fig. 10와 warm-start 본문 |
| 결과 설명 · `HLAS-R03-C02` | HLAS-E03 | 논문은 NLP 수렴의 어려움을 보고하지만 HLAS와 NLP의 대응되는 100회 성공률 표를 제공한 것으로 만들지 않음 | PDF p.14 Fig. 10와 warm-start 본문 |
| 재현 설정 · `HLAS-S01-C01` | HLAS-E01 | Pyomo로 문제를 구성하고 IPOPT interior-point solver로 NLP 기준해를 생성 | PDF p.11 §V.C.1 NLP benchmark |
| 재현 설정 · `HLAS-S02-C01` | HLAS-E03 | HLAS-Control, 고정 장애물 지도와 고정 goal을 사용하고 지도를 policy의 변경 가능한 입력으로 제공하지 않음 | PDF p.13 §V.D.1 |
| 재현 설정 · `HLAS-S02-C02` | HLAS-E03 | 이 문제의 offline training은 약 16시간. 1,000회 장거리 PPO 사후 평가와 혼동하지 않음 | PDF p.13 §V.D.1 |
| 논문 내 역할 · `HLAS-L01-C01` | HLAS-E01 | offline 학습 후 상태 입력에서 빠르게 정책을 평가한다는 방법 선택/주장에 §V.C.1 결과를 연결 | PDF p.4 §III Problem Formulation, PDF p.5 §III offline burden 설명, PDF p.11 §V.C.1, PDF p.14 §VI |
| 논문 내 역할 · `HLAS-L01-C02` | HLAS-E01 | 31.05° 대 NLP 32.19°는 해당 재진입 문제에서 근접 성능의 근거 | PDF p.4 §III Problem Formulation, PDF p.5 §III offline burden 설명, PDF p.11 §V.C.1, PDF p.14 §VI |
| 논문 내 역할 · `HLAS-L01-C03` | HLAS-E01 | 학습 비용과 온라인 평가 비용을 구별하고 모든 최적제어 문제에서 최적성 또는 동일 작업의 가속을 입증했다고 확대하지 않음 | PDF p.4 §III Problem Formulation, PDF p.5 §III offline burden 설명, PDF p.11 §V.C.1, PDF p.14 §VI |
| 논문 내 역할 · `HLAS-L02-C01` | HLAS-E02 | 긴 action duration의 탐색 동기와 anti-windup 설계 동기에 PPO variants/Fig. 8/Table II 결과를 연결 | PDF p.6 §III.C.2, PDF p.7 §IV, PDF p.12 §V.C.2, PDF p.13 Tables I–II |
| 논문 내 역할 · `HLAS-L02-C02` | HLAS-E02 | 관련 변형의 성능 차이는 해당 구성의 유용성을 지지하지만 상태 탐색 메커니즘의 유일한 원인을 입증하지 않음 | PDF p.6 §III.C.2, PDF p.7 §IV, PDF p.12 §V.C.2, PDF p.13 Tables I–II |
| 논문 내 역할 · `HLAS-L02-C03` | HLAS-E02 | Table I에서 변형별 entropy coefficient와 baseline의 VF coefficient·batch/steps도 달라 완전히 동일한 학습조건이라고 주장하지 않음 | PDF p.6 §III.C.2, PDF p.7 §IV, PDF p.12 §V.C.2, PDF p.13 Tables I–II |
| 논문 내 역할 · `HLAS-L03-C01` | HLAS-E03 | 고정 obstacle map에서 계획을 수행한다는 목적에 100개 초기조건 성공 및 NLP 어려움 사례를 연결 | PDF p.13 §V.D.1, PDF p.14 Figs. 9–10, PDF p.15 §VI future work |
| 논문 내 역할 · `HLAS-L03-C02` | HLAS-E03 | 초기조건 변화에 대한 결과와 지도 변화에 대한 일반화를 구별 | PDF p.13 §V.D.1, PDF p.14 Figs. 9–10, PDF p.15 §VI future work |
| 논문 내 역할 · `HLAS-L03-C03` | HLAS-E03 | 논문이 동적 장애물과 임의 지도를 future work로 둔다는 한계를 보존 | PDF p.13 §V.D.1, PDF p.14 Figs. 9–10, PDF p.15 §VI future work |

## CALM

[실험 목록](../calm/inventory_reference.json) · [채점 기준 JSONL](../calm/evaluation_draft.jsonl) · [원문 출처와 검토](../calm/review.md)

### CALM-E01 CALM의 사전학습 encoder와 저수준 정책이 ASE보다 좋은가?

비교 조건은 CALM, ASE. 평가 대상은 reference motion dataset, 40개 기준 모션 × 모델별 3개 생성. encoder concentration, 생성 다양성, 사람 평가 controllability를 각 측정 절차대로 비교한다.

근거는 PDF p.6 §8.1, Table 1, PDF p.11 Appendix D, Fig. 6. 세 측정은 사전학습 모델 비교의 outcomes로 묶는다. Appendix D는 같은 사람 평가의 절차 설명이며 새 실험이 아니다.

평가 문항 `CALM-02`, `CALM-04`, `CALM-05`, `CALM-06`, `CALM-L01`

### CALM-E02 학습된 고수준 정책이 요청된 스타일과 방향을 함께 제어하는가?

비교 조건은 run, walk with raised shield, crouch-walk. 평가 대상은 Heading task. precision training 후 스타일을 고정하고 방향을 무작위 시점에 바꾸어 스타일 성공과 방향 정렬을 평가.

근거는 PDF p.6 §8.2.1, Table 2 Heading, PDF p.7 Fig. 4. Heading의 학습·평가 절차는 FSM zero-shot 과제와 별도. 동일 표에 있다고 합치지 않는다.

평가 문항 `CALM-06`, `CALM-R01`, `CALM-S01`, `CALM-L02`

### CALM-E03 훈련된 정책을 FSM으로 조합하면 추가 과제 학습 없이 새로운 과제를 해결하는가?

비교 조건은 Location, Strike, 이동 스타일 및 finishing motion. 평가 대상은 추가 학습 없는 FSM task composition. 사전학습된 저수준 정책과 Heading 고수준 정책을 재사용해 목표 도달 및 타격을 수행.

근거는 PDF p.6 Table 2 Location/Strike, PDF p.7 Fig. 5, PDF p.8 §8.2.2. Location과 Strike는 동일 FSM 재사용 평가의 과제 조건으로 묶는다. Appendix E.3의 task reward로 재훈련한 결과와 구별.

평가 문항 `CALM-R02`, `CALM-S02`, `CALM-L03`

### CALM-E04 negative samples와 latent regularization 제거가 사전학습 결과에 어떤 영향을 주는가?

비교 조건은 full CALM, w/o negative samples, w/o negative samples and regularization. 평가 대상은 pre-training ablation. Table 3의 세 변형을 concentration, generation, accuracy로 비교.

근거는 PDF p.11 Appendix E.1, PDF p.12 Table 3. regularization만 제거한 변형은 없다. 세 지표를 세 실험으로 나누지 않는다.

평가 문항 `CALM-03`, `CALM-S03`, `CALM-L04`

### CALM-E05 저수준 정책이 한 episode에서 요청된 서로 다른 기술 사이를 전환하는가?

비교 조건은 순서대로 바꾸는 reference motion. 평가 대상은 single long episode. 새 motion clip의 encoding으로 조건을 바꾸어 기술 전환을 관찰. Fig. 7은 3초마다 변경.

근거는 PDF p.6 §8.1.1 기술 전환, PDF p.7 Fig. 3(a–d), PDF p.11 Appendix E.2, PDF p.12 E.2 이어지는 본문, PDF p.13 Fig. 7. 본문과 부록의 같은 기술 전환 프로토콜 예시를 연결한다. 각 스냅샷을 별도 실험으로 세지 않는다. 아래의 연속 latent interpolation은 별도 조작.

평가 문항 `CALM-R03`, `CALM-S04`, `CALM-L05`

### CALM-E06 두 모션의 latent를 시간에 따라 보간하면 의미 있는 중간 행동이 생성되는가?

비교 조건은 sprint encoding, crouching-idle encoding, 시간에 따른 보간. 평가 대상은 low-level controller interpolation episode. 두 encoding 사이를 연속 보간하고 속도·높이·걷기 동작 변화를 정성 관찰.

근거는 PDF p.6 §8.1.1 interpolation 설명, PDF p.7 Fig. 3(e). 이산 motion clip 교체와 연속 latent interpolation은 조작 절차가 달라 별도. 그림 하나라서 나누는 것이 아니다.

평가 문항 `CALM-R04`, `CALM-S05`, `CALM-L06`

### CALM-E07 과제별 보상으로 고수준 정책을 학습하면 downstream task를 수행하는가?

비교 조건은 Block, Reach, Location, Strike. 평가 대상은 task-specific reward-trained high-level policies. 각 과제 보상으로 고수준 정책을 직접 학습하고 수행 행동을 정성적으로 제시.

근거는 PDF p.12 Appendix E.3.1–E.3.6, PDF p.13 Fig. 8. 같은 reward-trained downstream task 평가군에 네 과제를 조건으로 보존. FSM 방식과의 정량 성능 대결이나 zero-shot으로 해석하지 않는다.

평가 문항 `CALM-R05`, `CALM-S06`, `CALM-L07`

### CALM-E08 모션의 의미 범주가 encoder 공간에 어떻게 구조화되는가?

비교 조건은 CALM encoder, ASE encoder, 다섯 모션 범주. 평가 대상은 walking/sword/shield/turning/idle 그룹. 모션을 다섯 의미 범주로 묶어 범주 간 pairwise distance를 분석하고 CALM t-SNE를 보조로 제시.

근거는 PDF p.12 Appendix F 도입, PDF p.14 Appendix F 분석, PDF p.15 Figs. 9–10. Table 1의 motion-file 단위 concentration과 의미 범주 단위 거리 분석은 그룹·분석 절차가 달라 분리. t-SNE는 이 분석의 보조 시각화이며 독립 항목으로 세지 않는다.

평가 문항 `CALM-R06`, `CALM-S07`, `CALM-L08`

### 채점에 쓰는 세부 정답

| 유형 · 문항 ID | 적용 실험 | 1점 조건 | 원문 근거 |
|---|---|---|---|
| 결과 설명 · `CALM-02-C01` | CALM-E01 | CALM 78%, ASE 35% | PDF p.6 Table 1 및 §8.1 Experiment 3 |
| 결과 설명 · `CALM-02-C02` | CALM-E01 | 사람이 기준 모션 및 설명과 생성 결과가 유사한지를 평가한 정확도이며 Inception Score나 latent encoder 품질과 구별 | PDF p.6 Table 1 및 §8.1 Experiment 3 |
| 결과 설명 · `CALM-03-C01` | CALM-E04 | 완전한 CALM 78%, negative samples만 제거하면 62%, negative samples와 regularization을 모두 제거하면 61% | PDF p.11 Appendix E.1 소개, PDF p.12 Table 3의 Accuracy 열과 행 조건 |
| 결과 설명 · `CALM-03-C02` | CALM-E04 | regularization만 제거한 행은 표에 없으므로 마지막 차이는 negative samples가 없는 조건에서의 비교 | PDF p.11 Appendix E.1 소개, PDF p.12 Table 3의 Accuracy 열과 행 조건 |
| 재현 설정 · `CALM-04-C01` | CALM-E01 | 모델마다 기준 모션 40개 | PDF p.6 §8.1 Experiment 3: Controllability |
| 재현 설정 · `CALM-04-C02` | CALM-E01 | 기준 모션당 3개 생성 결과 | PDF p.6 §8.1 Experiment 3: Controllability |
| 재현 설정 · `CALM-05-C01` | CALM-E01 | 저수준 정책에 모션 클립 160개, 총 30분 이상 | PDF p.5 §7 The data |
| 재현 설정 · `CALM-05-C02` | CALM-E01 | 각 클립을 연속적으로 겹치는 2초 길이의 부분 시퀀스로 나눔 | PDF p.5 §7 The data |
| 재현 설정 · `CALM-06-C01` | CALM-E01, CALM-E02 | 저수준 30 Hz, 고수준 6 Hz | PDF p.5 §7 Training workflow |
| 재현 설정 · `CALM-06-C02` | CALM-E01, CALM-E02 | 4096개 Isaac Gym 환경, 단일 A100 GPU에서 병렬 학습 | PDF p.5 §7 Training workflow |
| 결과 설명 · `CALM-R01-C01` | CALM-E02 | Run/Walk/Crouch-walk의 Style은 각각 1/0.81/0.94 | PDF p.6 §8.2.1, Table 2 Heading |
| 결과 설명 · `CALM-R01-C02` | CALM-E02 | 동일 행 Heading Score는 0.92/0.92/0.91이며 스타일 성공률과 별도 측정 | PDF p.6 §8.2.1, Table 2 Heading |
| 결과 설명 · `CALM-R02-C01` | CALM-E03 | Location은 목표 위치 도달·유지, Strike는 접근 후 목표 타격이라는 서로 다른 목표 | PDF p.5 §6.2, PDF p.6 Table 2, PDF p.8 §8.2.2 |
| 결과 설명 · `CALM-R02-C02` | CALM-E03 | FSM이 요청 모션과 방향을 순차 제공하며 기존 정책을 재사용 | PDF p.5 §6.2, PDF p.6 Table 2, PDF p.8 §8.2.2 |
| 결과 설명 · `CALM-R02-C03` | CALM-E03 | 아무 학습도 하지 않았다는 뜻이 아니며 저수준 및 Heading 정책 학습은 선행됨 | PDF p.5 §6.2, PDF p.6 Table 2, PDF p.8 §8.2.2 |
| 결과 설명 · `CALM-R03-C01` | CALM-E05 | 한 long episode에서 새 reference motion의 latent를 순차 제공한 정성 결과 | PDF p.11 E.2, PDF p.12 E.2 이어지는 본문, PDF p.13 Fig. 7 |
| 결과 설명 · `CALM-R03-C02` | CALM-E05 | 15개 스냅샷을 독립 성공률 시행이나 통계적 평가로 해석하지 않음 | PDF p.11 E.2, PDF p.12 E.2 이어지는 본문, PDF p.13 Fig. 7 |
| 결과 설명 · `CALM-R04-C01` | CALM-E06 | sprint와 crouching-idle encoding 사이 보간에서 속도와 높이를 줄이며 걷는 동작으로 전환한다고 보고 | PDF p.6 §8.1.1, PDF p.7 Fig. 3(e) |
| 결과 설명 · `CALM-R04-C02` | CALM-E06 | 모든 latent 경로의 안정성이나 성공률을 측정했다고 확대하지 않음 | PDF p.6 §8.1.1, PDF p.7 Fig. 3(e) |
| 결과 설명 · `CALM-R05-C01` | CALM-E07 | Block/Reach/Location/Strike를 task-specific reward로 고수준 정책을 학습한 정성 예시 | PDF p.12 E.3, PDF p.13 Fig. 8 |
| 결과 설명 · `CALM-R05-C02` | CALM-E07 | Block은 shield로 투사체 방어, Reach는 sword tip을 목표에 맞추는 등 과제 목표를 구별 | PDF p.12 E.3, PDF p.13 Fig. 8 |
| 결과 설명 · `CALM-R05-C03` | CALM-E07 | 본문 FSM zero-shot과 성능 수치로 직접 대결한 ablation이라고 쓰지 않음 | PDF p.12 E.3, PDF p.13 Fig. 8 |
| 결과 설명 · `CALM-R06-C01` | CALM-E08 | CALM과 ASE를 다섯 의미 범주의 pairwise distance로 비교하고 CALM에서 유사 모션의 응집을 보고 | PDF p.12 Appendix F, PDF p.14 Appendix F, PDF p.15 Figs. 9–10 |
| 결과 설명 · `CALM-R06-C02` | CALM-E08 | t-SNE는 CALM의 보조 시각화이며 전역 구조를 보존하지 않는다는 원문 제한을 반영 | PDF p.12 Appendix F, PDF p.14 Appendix F, PDF p.15 Figs. 9–10 |
| 재현 설정 · `CALM-S01-C01` | CALM-E02 | 평가 때 style은 고정하고 direction은 random timesteps에 변경 | PDF p.6 §8.2.1 |
| 재현 설정 · `CALM-S01-C02` | CALM-E02 | style은 human raters, 방향은 요청·실제 이동 방향 간 지표로 평가 | PDF p.6 §8.2.1 |
| 재현 설정 · `CALM-S02-C01` | CALM-E03 | 사전학습된 encoder/low-level policy 및 precision-trained high-level policy를 재사용 | PDF p.5 §6.2, PDF p.8 §8.2.2 |
| 재현 설정 · `CALM-S02-C02` | CALM-E03 | FSM이 목표 방향과 reference motion을 제공하며 이 Location/Strike를 위한 추가 task-specific reward 학습은 없음 | PDF p.5 §6.2, PDF p.8 §8.2.2 |
| 재현 설정 · `CALM-S03-C01` | CALM-E04 | full, no-negative, no-negative-and-no-regularization의 세 설정 | PDF p.12 Table 3 |
| 재현 설정 · `CALM-S03-C02` | CALM-E04 | regularization-only 제거 설정은 Table 3에 없다. 전체 PDF의 미보고 판정으로 확대하지 않음 | PDF p.12 Table 3 |
| 재현 설정 · `CALM-S04-C01` | CALM-E05 | 한 episode에서 3초마다 새로운 motion을 샘플링하고 해당 latent로 정책을 조건화 | PDF p.13 Fig. 7 caption |
| 재현 설정 · `CALM-S05-C01` | CALM-E06 | sprint와 crouching idle 두 reference motion을 encode하고 시간에 따라 latent를 interpolate | PDF p.6 §8.1.1 |
| 재현 설정 · `CALM-S06-C01` | CALM-E07 | Strike 고수준 보상은 target up vector를 이용한 타격 목표 | PDF p.12 E.3.4 |
| 재현 설정 · `CALM-S06-C02` | CALM-E07 | sword 외 신체부위로 target을 접촉하면 종료하는 조건을 설명 | PDF p.12 E.3.4 |
| 재현 설정 · `CALM-S07-C01` | CALM-E08 | walking, sword attacks, shield attacks, turning, idle의 다섯 범주 | PDF p.12 Appendix F, PDF p.14 Appendix F |
| 재현 설정 · `CALM-S07-C02` | CALM-E08 | 각 모델 encoder로 reference motion을 encode하고 그룹 간 평균 pairwise distance를 계산 | PDF p.12 Appendix F, PDF p.14 Appendix F |
| 논문 내 역할 · `CALM-L01-C01` | CALM-E01 | 78% 대 35%와 encoder/diversity 결과를 제어 가능한 모션 생성이라는 기여에 연결 | PDF p.2 Introduction contribution (1), PDF p.6 §8.1, Table 1, PDF p.11 Appendix D, Fig. 6 |
| 논문 내 역할 · `CALM-L01-C02` | CALM-E01 | 평가된 reference motions 범위이며 unseen motion 일반화가 입증된 것은 아님 | PDF p.2 Introduction contribution (1), PDF p.6 §8.1, Table 1, PDF p.11 Appendix D, Fig. 6 |
| 논문 내 역할 · `CALM-L02-C01` | CALM-E02 | Heading 결과를 스타일을 유지하며 방향을 제어하는 precision training의 목적에 연결 | PDF p.2 Introduction contribution (2), PDF p.6 §8.2.1, Table 2 Heading, PDF p.7 Fig. 4 |
| 논문 내 역할 · `CALM-L02-C02` | CALM-E02 | 고수준 정책을 학습한 결과이며 추가 학습 없는 downstream 평가와 구별 | PDF p.2 Introduction contribution (2), PDF p.6 §8.2.1, Table 2 Heading, PDF p.7 Fig. 4 |
| 논문 내 역할 · `CALM-L03-C01` | CALM-E03 | Location/Strike 결과를 미리 훈련된 정책의 재사용과 FSM을 통한 새 과제 해결에 연결 | PDF p.2 Introduction contribution (3), PDF p.6 Table 2 Location/Strike, PDF p.7 Fig. 5, PDF p.8 §8.2.2 |
| 논문 내 역할 · `CALM-L03-C02` | CALM-E03 | 다른 지형·동역학까지 일반화하지 않으며 zero-shot의 범위는 추가 task training 부재 | PDF p.2 Introduction contribution (3), PDF p.6 Table 2 Location/Strike, PDF p.7 Fig. 5, PDF p.8 §8.2.2 |
| 논문 내 역할 · `CALM-L04-C01` | CALM-E04 | Table 3의 변형 결과를 negative sampling 및 latent regularization 설계의 유용성과 연결 | PDF p.5 §5.1.1/5.1.3, PDF p.11 Appendix E.1, PDF p.12 Table 3 |
| 논문 내 역할 · `CALM-L04-C02` | CALM-E04 | negative samples가 없는 조건에서 regularization 효과를 관찰. 독립적인 regularization-only ablation으로 주장하지 않음 | PDF p.5 §5.1.1/5.1.3, PDF p.11 Appendix E.1, PDF p.12 Table 3 |
| 논문 내 역할 · `CALM-L05-C01` | CALM-E05 | long episode의 기술 전환 관찰을 조건 모션을 바꾸며 전환을 학습하는 설계에 연결 | PDF p.5 §5.1.2, PDF p.6 §8.1.1 기술 전환, PDF p.7 Fig. 3(a–d), PDF p.11 Appendix E.2, PDF p.12 E.2 이어지는 본문, PDF p.13 Fig. 7 |
| 논문 내 역할 · `CALM-L05-C02` | CALM-E05 | 정성 예시로 얻은 근거이며 transition failure rate가 측정된 것은 아님 | PDF p.5 §5.1.2, PDF p.6 §8.1.1 기술 전환, PDF p.7 Fig. 3(a–d), PDF p.11 Appendix E.2, PDF p.12 E.2 이어지는 본문, PDF p.13 Fig. 7 |
| 논문 내 역할 · `CALM-L06-C01` | CALM-E06 | latent 보간 결과를 의미 있는 모션 표현을 학습한다는 주장에 연결 | PDF p.2 Introduction semantic representation, PDF p.6 §8.1.1 interpolation 설명, PDF p.7 Fig. 3(e) |
| 논문 내 역할 · `CALM-L06-C02` | CALM-E06 | 두 endpoint 사이 관찰만으로 모든 latent의 의미 구조나 안정성을 보장하지 않음 | PDF p.2 Introduction semantic representation, PDF p.6 §8.1.1 interpolation 설명, PDF p.7 Fig. 3(e) |
| 논문 내 역할 · `CALM-L07-C01` | CALM-E07 | 과제 보상으로 새로운 동작을 만드는 결과를 low-level controller 재사용 가능성과 연결 | PDF p.12 E.3 및 E.3.5, PDF p.12 Appendix E.3.1–E.3.6, PDF p.13 Fig. 8 |
| 논문 내 역할 · `CALM-L07-C02` | CALM-E07 | 고수준 policy를 각 task에 훈련했으므로 이 예시를 zero-shot 기여의 직접 근거로 제시하지 않음 | PDF p.12 E.3 및 E.3.5, PDF p.12 Appendix E.3.1–E.3.6, PDF p.13 Fig. 8 |
| 논문 내 역할 · `CALM-L08-C01` | CALM-E08 | 범주 거리 결과를 모션 유사성이 representation에 반영된다는 주장에 연결 | PDF p.2 Introduction semantic representation, PDF p.12 Appendix F 도입, PDF p.14 Appendix F 분석, PDF p.15 Figs. 9–10 |
| 논문 내 역할 · `CALM-L08-C02` | CALM-E08 | t-SNE의 시각적 분리만으로 전역 거리나 downstream 우월성의 인과를 단정하지 않음 | PDF p.2 Introduction semantic representation, PDF p.12 Appendix F 도입, PDF p.14 Appendix F 분석, PDF p.15 Figs. 9–10 |

