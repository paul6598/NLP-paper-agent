# 평가 기준 397개 전수 검토

이 문서는 검토 당시 12편의 기록이다. 최신 대상과 수는 평가 데이터 목록에 있다. [현재 평가 데이터](README.md)

**당시 반영 결과 · 기준 319개.** 아래 검토 제안에서 65개를 병합하고 15개를 제외했다. 다시 쓰는 과정에서 주소 효과와 이름 상호작용을 독립 결과로 나누고, Pixels or Positions의 파라미터 비용 비교를 추가해 317개에서 2개가 늘었다. 논문별 `evaluation_revised.jsonl`에서 변경된 항목과 기존 ID를 확인할 수 있고, `scorecard.json`에는 새 기준이 적용됐다. 기존 평가 결과의 기준은 논문별 `archive/scorecard_before_criteria_audit.json`에서 확인할 수 있다.

EPV-E05는 현재 실험 발견 목록에 잠정 유지했다. 원문이 요약한 민감도 결과와 역할은 평가할 수 있으며, 구체 값이나 절차가 없는 재현 설정은 이 실험의 분모에서 제외한다. 아래 표는 수정 전 기준 397개에 대한 검토 기록이다.

2026-11-30.

12편의 기존 기준을 ID별로 읽고 실험 질문, 원문 근거 위치, 적용 범위와 다른 기준의 중복을 점검했다. **유지 246 · 병합 65 · 제외 15 · 재작성 71**로 제안한다. 현재 행 기준으로 병합·제외를 적용하면 317개가 검토 대상으로 남는다. 재작성에서 기준의 분리나 추가가 생길 수 있다.

이 검토는 기준 선정과 중복을 중심으로 기존 정답과 근거 기록을 검토한 것이다. 원문의 모든 수치와 표 셀을 독립 검증한 결과는 아니다. 기존 정답·채점표·점수 파일을 보존했다.

## 공통 판정 규칙

- **유지**는 해당 실험의 질문에 직접 답하는 결과, 근거 있는 주장–결과 연결과 핵심 범위 제한, 또는 비교·재실행을 바꾸는 설정이다.
- **병합**은 같은 관찰의 수치와 파생 계산, 표의 동일한 결과와 적용 조건, 기능 사이에 반복된 같은 금지 해석을 한 곳에서 채점하는 것이다. 다른 실험에서도 쓰이는 공통 기준은 기존 적용 실험을 확인하고 필요한 범위를 유지한다.
- **제외**는 비교에서 조작하지 않은 구현 자원처럼 참고용인 내용, 정답이 있는 항목을 요구하지 않는 포괄 미보고, 이미 독립 실험에서 채점한 비교의 재채점을 뜻한다.
- **재작성**은 질문과 결과의 불일치, 적용 범위 오류, 여러 독립 명제의 묶음, 원문에서 확인 가능한 값을 명시하지 않은 경우다. 재작성 후에도 각 실험의 결과·역할·설정이 채점 가능한지 다시 확인한다.

실험당 조건 개수는 고정하지 않는다. 필수 비교나 핵심 예외의 개수는 논문마다 다르다. 충족률을 먼저 실험별로 계산한 뒤 평균하는 방식으로 어느 실험도 조건 수만큼 더 큰 비중을 차지하지 않게 한다. 독립 설계 50개를 정하는 작업은 기준 행 개수와 별개다.

## 논문별 집계

| 논문 | 기존 | 유지 | 병합 | 제외 | 재작성 | 병합·제외 후 행 |
|---|---:|---:|---:|---:|---:|---:|
| [Domain Adaptation of VLM](#adapt) | 40 | 27 | 6 | 0 | 7 | 34 |
| [Spatial Audio QA](#audio) | 20 | 10 | 4 | 4 | 2 | 12 |
| [이름 신호와 면접 연락률](#callback_audit) | 15 | 11 | 0 | 0 | 4 | 15 |
| [CALM](#calm) | 52 | 33 | 13 | 0 | 6 | 39 |
| [Player-aware EPV](#epv) | 45 | 33 | 6 | 1 | 5 | 38 |
| [HLAS](#hlas) | 30 | 17 | 8 | 1 | 4 | 21 |
| [InternVideo2](#intern) | 82 | 51 | 5 | 7 | 19 | 70 |
| [V-GEPF](#marl) | 25 | 15 | 7 | 0 | 3 | 18 |
| [유럽 소설의 내면 묘사](#novel_inner_life) | 10 | 6 | 0 | 0 | 4 | 10 |
| [Pixels or Positions](#pixels) | 28 | 12 | 9 | 1 | 6 | 18 |
| [Soccer-CLIP](#soccerclip) | 25 | 16 | 3 | 1 | 5 | 21 |
| [Universal Soccer](#unisoccer) | 25 | 15 | 4 | 0 | 6 | 21 |
| 합계 | 397 | 246 | 65 | 15 | 71 | 317 |

피해야 할 중복의 예는 HLAS의 31.05° 대 32.19° 비교와 같은 값에서 계산한 약 96%다. 가령 96%를 별도 점수로 한 번 더 매기기보다, 먼저 고른 위도 비교에서 답변에 필요한 정밀도로 동등한 표현을 인정한다. 반대로 Spatial Audio의 overlap 조건에서 AGM과 NoMask가 동률인 것은 마스킹이 모든 조건을 개선한다는 해석을 바꾸므로 남긴다.

CALM의 FSM Location/Strike에 관한 기존 결과 조건은 과제 목표를 설명하는 데 치우쳐 있다. 실제 관찰한 행동과 정성 근거를 쓰도록 재작성해야 한다. EPV의 한 문장짜리 synthetic-policy 언급과 InternVideo2의 선택한 동영상 예시는 독립 실험으로 셀 수 있는지도 별도로 확인해야 한다.

기준을 행 단위로 줄였을 때 기능이 비는지 82개 실험에 대해 점검했다. EPV-E05만 설정 기준이 비게 된다. 독립 실험으로 확정되면 원문에서 설정을 확보하거나 이 실험의 설정 점수를 적용 대상에서 제외할 근거를 남긴다. 나머지는 세 기능에 각각 하나 이상의 기준이 남는다. 병합 기준에 해당 내용과 적용 범위가 실제로 옮겨졌는지는 개정 시 다시 확인한다.

Soccer-CLIP은 기존 판본 바인딩 문제가 남아 있다. 아래 평가는 기존 기준 문구에 대한 검토다.

<a id="adapt"></a>
## Domain Adaptation of VLM

[원래 문항](adapt/evaluation_draft.jsonl) · [실험 목록](adapt/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `ADAPT-02-C01` | analysis | ADAPT-E01 | Base→3K Correctness는 SoccerNet 2.158→2.214로 증가 | 6쪽 Table 1의 Base Model·3K 행과 Correctness 열 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-02-C02` | analysis | ADAPT-E01 | WyScout는 2.102→1.350, 전체는 2.130→1.782로 감소 | 6쪽 Table 1의 Base Model·3K 행과 Correctness 열 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-02-C03` | analysis | ADAPT-E01 | 3K 훈련 데이터는 SoccerNet만 사용 | 6쪽 Table 1의 Base Model·3K 행과 Correctness 열 | **병합** → `ADAPT-02-C02` · SoccerNet-only는 WyScout와 반대 방향이 나온 비교의 적용 조건이다. |
| `ADAPT-03-C01` | analysis | ADAPT-E04 | Table 3: Base 58.57, CA만 54.85, IT만 79.09, CA→IT 85.80 | 7쪽 Table 3과 훈련 단계 설명 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-03-C02` | analysis | ADAPT-E04 | CA만으로는 Base보다 낮지만 순차 CA→IT가 이 ablation에서 가장 높음. 정답 형식은 relative score | 7쪽 Table 3과 훈련 단계 설명 | **병합** → `ADAPT-03-C01` · CA 단독 하락과 CA→IT 최대라는 방향 및 상대점수 단위를 결과에 같이 둔다. |
| `ADAPT-04-C01` | settings | ADAPT-E01, ADAPT-E02, ADAPT-E03 | 시각 인코더는 고정 | 4쪽 §4의 Stage 1 학습 설명 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-04-C02` | settings | ADAPT-E01, ADAPT-E02, ADAPT-E03 | 언어 모델에는 LoRA adapter를 적용하고 정답 caption에 대해 next-token 예측으로 학습 | 4쪽 §4의 Stage 1 학습 설명 | **재작성** · next-token 학습 설명을 caption 학습 단계에만 적용하고 후속 VQA·분류 단계와 구별한다. |
| `ADAPT-05-C01` | settings | ADAPT-E02 | 1,000개 및 200개 테스트셋 | 5쪽 §5.1 Task 2: Visual Question Answering | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-05-C02` | settings | ADAPT-E02 | 각 테스트셋에서 SoccerNet과 WyScout 클립이 균등 | 5쪽 §5.1 Task 2: Visual Question Answering | **병합** → `ADAPT-05-C01` · 1,000/200 테스트셋의 규모와 소스 균형은 한 데이터 구성이다. |
| `ADAPT-05-C03` | settings | ADAPT-E02 | free-form 대 multiple-choice 비율 4:1 | 5쪽 §5.1 Task 2: Visual Question Answering | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-06-C01` | settings | ADAPT-E02 | Claude 3.5 Sonnet V1이 예측 답변과 기준 답변을 각 1–10점으로 평가 | 5쪽 §5.1 Task 2 평가 설명 · 7쪽 Table 2 캡션 | **병합** → `ADAPT-06-C02` · 평가 모델과 채점 척도, 정규화를 한 측정 절차로 두고 분류 정확도와 구별한다. |
| `ADAPT-06-C02` | settings | ADAPT-E02 | 예측 답변 점수를 기준 답변 점수로 정규화하고 데이터셋 평균을 보고 | 5쪽 §5.1 Task 2 평가 설명 · 7쪽 Table 2 캡션 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-06-C03` | settings | ADAPT-E02 | 100을 넘어갈 수 있는 상대 점수이며 분류 정확도(%)가 아님 | 5쪽 §5.1 Task 2 평가 설명 · 7쪽 Table 2 캡션 | **병합** → `ADAPT-06-C02` · 평가 모델과 채점 척도, 정규화를 한 측정 절차로 두고 분류 정확도와 구별한다. |
| `ADAPT-L01-C01` | claim_link | ADAPT-E04 | 합성 instruction 데이터로 일반 VLM을 축구에 다단계 적응시킬 수 있다는 결론에 CA→IT의 VQA 결과를 연결 | 8쪽 §5.4 및 §6 · 7쪽 Table 3 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ADAPT-L01-C02` | claim_link | ADAPT-E04 | Base 58.57, CA 54.85, IT 79.09, CA→IT 85.80을 고려해 단계 조합의 유용성을 해당 비교에 한정 | 8쪽 §5.4 및 §6 · 7쪽 Table 3 | **병합** → `ADAPT-L01-C03` · 같은 Stage 점수표의 수치를 역할에서 반복해서 매기지 않고 범위만 판정한다. |
| `ADAPT-L01-C03` | claim_link | ADAPT-E04 | CA 단독은 낮아지므로 각 단계가 항상 향상한다고 주장하지 않으며 다른 VLM·분야 일반화는 미검증 | 8쪽 §5.4 및 §6 · 7쪽 Table 3 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ADAPT-FULL-01-S-C01` | settings | ADAPT-E01 | 1,000 test와 200 ablation subset. Claude 3.5 Sonnet V1의 correctness/detailness는 1–5 척도. | 4쪽 §5.1 Task 1 · 5쪽 §5.2 · 6쪽 Table 1 · 17쪽 Table 6 | **재작성** · caption 평가 척도와 1,000/200 표본 적용 실험을 확인해 VQA 절차가 섞이지 않도록 한다. |
| `ADAPT-FULL-01-L-C01` | claim_link | ADAPT-E01 | multi-stage domain adaptation의 caption 활용성을 지지하되 SoccerNet-only 학습의 WyScout 성능 저하와 전통 지표의 예외를 보존. | 4쪽 §5.1 Task 1 · 5쪽 §5.2 · 6쪽 Table 1 · 17쪽 Table 6 · 8쪽 §6 Conclusion | **재작성** · 유용성의 차이는 역효과인 WyScout와 함께 연결한다. 전통 지표는 핵심 질문의 해석을 바꿀 때만 요구한다. |
| `ADAPT-FULL-02-R-C01` | analysis | ADAPT-E02 | Table 2 overall Base 60.20, 3K 71.31, 10K 73.77, 20K 82.79. relative score이며 분류 정확도가 아님. | 5쪽 §5.1 Task 2 · 6쪽 Fig. 2 · 7쪽 Table 2, Fig. 3 · 21쪽 Figs. 11–12 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-FULL-02-L-C01` | claim_link | ADAPT-E02 | soccer query 대응 능력으로 전문 분야 적응의 활용성을 설명. judge 점수와 실제 오류 없는 답변을 동일시하지 않음. | 5쪽 §5.1 Task 2 · 6쪽 Fig. 2 · 7쪽 Table 2, Fig. 3 · 21쪽 Figs. 11–12 · 8쪽 §6 Conclusion · 5쪽 Task 2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ADAPT-FULL-03-R-C01` | analysis | ADAPT-E03 | Table 7은 Base accuracy 0.118, 3K 0.578, 10K 0.623, 20K 0.635. | 5쪽 Task 3 · 6쪽 §5.2 · 8쪽 Fig. 4 · 17쪽 Table 7 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-FULL-03-R-C02` | analysis | ADAPT-E03 | 본문 6쪽은 20K를 57.8%로 서술하지만 Fig. 4와 Table 7은 63.5%여서 출처별 불일치를 보존. | 5쪽 Task 3 · 6쪽 §5.2 · 8쪽 Fig. 4 · 17쪽 Table 7 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-FULL-03-S-C01` | settings | ADAPT-E03 | Stage 3 training 3.3K, test 1,300 (13 classes×100) 및 100 subset. classifier head 추가 없이 instruction-following. | 5쪽 Task 3 · 6쪽 §5.2 · 8쪽 Fig. 4 · 17쪽 Table 7 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-FULL-03-L-C01` | claim_link | ADAPT-E03 | 도메인 적응 후 작은 task-specific 학습으로 action classification을 수행한다는 목적. 본문/표 충돌을 임의 수정하지 않음. | 5쪽 Task 3 · 6쪽 §5.2 · 8쪽 Fig. 4 · 17쪽 Table 7 · 4쪽 Stage 3 목적 | **재작성** · 역할에서는 추가 fine-tuning의 목적과 효과를 본다. 출처 충돌은 결과에서 한 번만 판정한다. |
| `ADAPT-FULL-04-S-C01` | settings | ADAPT-E04 | 20K 단계 조합 ablation이며 Table 2의 main overall score와 분모/평가 결과를 혼용하지 않음. | 7쪽 Table 3, Multi-Stage Training Process | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-FULL-05-R-C01` | analysis | ADAPT-E05 | caption correctness 평균 1.76→1.92, VQA overall 71.85→72.99. WyScout VQA는 66.35→65.09로 하락. | 6쪽 Training the Projector or Not · 18쪽 Appendix 4.1, Tables 8–9 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-FULL-05-S-C01` | settings | ADAPT-E05 | 3K 변형, 평가 200개 중 SoccerNet/WyScout 각100. projector 학습 유무 조작. | 6쪽 Training the Projector or Not · 18쪽 Appendix 4.1, Tables 8–9 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-FULL-05-L-C01` | claim_link | ADAPT-E05 | projector를 함께 학습하는 권고의 근거. 모든 source/task에서 이득이라고 일반화하지 않음. | 6쪽 Training the Projector or Not · 18쪽 Appendix 4.1, Tables 8–9 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ADAPT-FULL-06-R-C01` | analysis | ADAPT-E06 | caption correctness 평균 2.08→2.16, VQA overall 78.15→77.94로 서로 방향이 다름. | 19쪽 Appendix 4.2, Tables 10–11 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ADAPT-FULL-06-S-C01` | settings | ADAPT-E06 | 10K 학습 변형의 rank32/64. 20K 주 모델은 rank64 선택. | 19쪽 Appendix 4.2, Tables 10–11 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-FULL-06-L-C01` | claim_link | ADAPT-E06 | capacity 선택 근거이지만 rank 증가가 모든 성능을 높인다는 결론은 지지하지 않음. | 19쪽 Appendix 4.2, Tables 10–11 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ADAPT-FULL-07-R-C01` | analysis | ADAPT-E07 | VQA overall 78.15/79.04/76.18로 순차 포함은 높고 mixed는 낮음. | 20쪽 Appendix 4.3, Tables 12–13 | **재작성** · 채점할 조합명과 핵심 대비를 명시한다. 데이터 삽입 순서가 달라진 조건을 이름으로 매핑한다. |
| `ADAPT-FULL-07-S-C01` | settings | ADAPT-E07 | 10K ablation. 주 실험에서는 이미지 데이터를 제외했다는 설명과 구별. | 20쪽 Appendix 4.3, Tables 12–13 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-FULL-07-L-C01` | claim_link | ADAPT-E07 | 이미지 활용 가능성과 한계를 검토하는 설계. 이미지 양/epoch 증가 시 incoherent output 보고도 있어 항상 유리하다고 쓰지 않음. | 20쪽 Appendix 4.3, Tables 12–13 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ADAPT-FULL-08-R-C01` | analysis | ADAPT-E08 | 11.8/16/23/52/63.5%를 순서대로 대응. | 7쪽 Multi-Stage Training Process · 20쪽 Appendix 4.4, Table 14 | **재작성** · 숫자 순서 대신 다섯 조합 이름을 명시하고 최소한의 핵심 대조를 선정한다. |
| `ADAPT-FULL-08-S-C01` | settings | ADAPT-E08 | Table 14의 20K CA/IT 단계와 AC task-specific fine-tuning 적용 여부를 보존. | 7쪽 Multi-Stage Training Process · 20쪽 Appendix 4.4, Table 14 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-FULL-08-L-C01` | claim_link | ADAPT-E08 | 완전한 CA→IT→AC 경로의 downstream 적용 근거. 모든 단계 단독의 인과 효과를 완전히 분리했다고 보지 않음. | 7쪽 Multi-Stage Training Process · 20쪽 Appendix 4.4, Table 14 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ADAPT-FULL-09-R-C01` | analysis | ADAPT-E09 | macro F1은 5초 0.61, 2초 0.63으로 보고. 큰 차이가 없다는 서술과 소폭 하락을 함께 보존. | 7쪽 Extension to longer duration clips | **재작성** · 5초와 2초의 관측 차이를 쓰고 등가성 검정이나 무차이 결론까지 요구하지 않는다. |
| `ADAPT-FULL-09-S-C01` | settings | ADAPT-E09 | 바뀌는 것은 평가 clip duration. 5초 클립으로 재학습했다고 쓰지 않음. | 7쪽 Extension to longer duration clips | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ADAPT-FULL-09-L-C01` | claim_link | ADAPT-E09 | 길이 변화에 대한 제한적 일반화 근거. 모든 길이의 견고함을 입증하지 않음. | 7쪽 Extension to longer duration clips | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |

<a id="audio"></a>
## Spatial Audio QA

[원래 문항](audio/evaluation_draft.jsonl) · [실험 목록](audio/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `AUDIO-02-C01` | analysis | AUDIO-E01 | Thinking−Non-Thinking 기준 Yes/No 72.1−72.6=−0.5%p, Open-Ended 41.0−41.2=−0.2%p, Multiple-Choice 53.1−50.4=+2.7%p | 7쪽 Table 3의 두 NoMask 열 및 ‘Thinking over non-thinking’ 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `AUDIO-02-C02` | analysis | AUDIO-E01 | 본문의 Yes/No와 Open-Ended 소폭 개선 서술은 표와 방향이 다르고, MCQ 개선은 표와 일치 | 7쪽 Table 3의 두 NoMask 열 및 ‘Thinking over non-thinking’ 단락 | **병합** → `AUDIO-02-C01` · 본문과 결과 표의 방향 충돌을 NoMask 비교에 붙인다. |
| `AUDIO-03-C01` | analysis | AUDIO-E01 | No overlap에서 NoMask 55.0%, AGM 56.4%, GT 57.9%로 각각 +1.4%p, +2.9%p | 7쪽 Table 4 두 행 및 ‘Accuracy by overlap’ 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `AUDIO-03-C02` | analysis | AUDIO-E01 | Overlap에서 NoMask와 AGM 모두 53.7%, GT는 54.3%로 +0.6%p. 이 조건의 AGM은 NoMask와 동률 | 7쪽 Table 4 두 행 및 ‘Accuracy by overlap’ 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `AUDIO-04-C01` | analysis | AUDIO-E01 | 평균 추론 시간은 Thinking 6.19초, Non-Thinking 2.36초로 약 2.6배 | 7쪽 ‘Thinking over non-thinking’ 마지막 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `AUDIO-04-C02` | analysis | AUDIO-E01 | 이는 논문에서 보고한 평균 추론 시간이며 질문 유형마다 같은 배율이라고 추정할 수 없음 | 7쪽 ‘Thinking over non-thinking’ 마지막 단락 | **병합** → `AUDIO-04-C01` · 평균의 범위를 시간 비교 자체에 두고 조건별 배율을 요구하지 않는다. |
| `AUDIO-05-C01` | settings | AUDIO-E01 | 공간 오디오 인코더 5e−6 | 6쪽 §5.2 Experiment Setup | **제외** · 현 질문은 마스킹과 Thinking 비교다. 보고된 공통 LR 전체와 자원 사양은 참고 설정으로 보존한다. |
| `AUDIO-05-C02` | settings | AUDIO-E01 | Q-former projection 1e−4 | 6쪽 §5.2 Experiment Setup | **제외** · 현 질문은 마스킹과 Thinking 비교다. 보고된 공통 LR 전체와 자원 사양은 참고 설정으로 보존한다. |
| `AUDIO-05-C03` | settings | AUDIO-E01 | Qwen3 4B Thinking LLM 2e−5 | 6쪽 §5.2 Experiment Setup | **제외** · 현 질문은 마스킹과 Thinking 비교다. 보고된 공통 LR 전체와 자원 사양은 참고 설정으로 보존한다. |
| `AUDIO-06-C01` | settings | AUDIO-E01 | 4개 NVIDIA A100 GPU, 모델 병렬 분산 학습, 10 epochs | 6쪽 §5.2 Experiment Setup | **제외** · 현 질문은 마스킹과 Thinking 비교다. 보고된 공통 LR 전체와 자원 사양은 참고 설정으로 보존한다. |
| `AUDIO-07-C01` | settings | AUDIO-E01 | 프레임 점수 threshold 0.8 | 6쪽 AGM temporal event boundaries와 fallback 설명 | **병합** → `AUDIO-07-C03` · threshold와 median filter는 마스킹 처치의 단일 절차에 포함한다. |
| `AUDIO-07-C02` | settings | AUDIO-E01 | 0.3초 median filter로 경계를 정제 | 6쪽 AGM temporal event boundaries와 fallback 설명 | **병합** → `AUDIO-07-C03` · threshold와 median filter는 마스킹 처치의 단일 절차에 포함한다. |
| `AUDIO-07-C03` | settings | AUDIO-E01 | 검출한 구간 밖 파형을 0으로 만들고 경계 검출 실패 시 마스킹을 적용하지 않음 | 6쪽 AGM temporal event boundaries와 fallback 설명 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `AUDIO-L01-C01` | claim_link | AUDIO-E01 | query-relevant 음원을 분리하면 공간 추론을 돕는다는 결론에 Table 4의 조건별 정확도를 연결 | 8쪽 §7 Conclusion 및 Limitations · 7쪽 Table 4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `AUDIO-L01-C02` | claim_link | AUDIO-E01 | No-overlap의 AGM +1.4%p 및 GT +2.9%p와 달리 overlap에서 AGM은 NoMask와 동률이므로 모든 조건의 엄격한 개선으로 확대하지 않음 | 8쪽 §7 Conclusion 및 Limitations · 7쪽 Table 4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `AUDIO-FULL-02-R-C01` | analysis | AUDIO-E02 | Answer Accuracy4.93, Reasoning Quality4.94, Groundedness4.97은 1–5 점수이며 93/94/97% 정확도가 아님. | 4쪽 §3.1.3, Table 1 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `AUDIO-FULL-02-S-C01` | settings | AUDIO-E02 | 200개 무작위 표본, 사람 평가,1–5 higher-is-better 척도. | 4쪽 §3.1.3, Table 1 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `AUDIO-FULL-02-L-C01` | claim_link | AUDIO-E02 | 합성 질문/답변의 answerability·reasoning·grounding 품질을 뒷받침. 모델 평가용 GPT-5-mini judge와 구별. | 4쪽 §3.1.3, Table 1 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `AUDIO-FULL-01-R-RATIONALE-C01` | analysis | AUDIO-E01 | Thinking 전체 정확도 NoMask 54.3, AGM 55.0, GT 56.1%. 조건별 예외를 보존. | 6쪽 §5–6 · 7쪽 Tables 3–5 및 latency · 8쪽 Table 6 · 16쪽 Tables 7–8 · 17쪽 Tables 9–10 · 21쪽 Table 10 계속 | **재작성** · 전체 정확도는 같은 조건별 정확도와의 중복 여부를 확인하고, rationale 품질은 실험 질문이 직접 포괄하는 경우만 필수 결과로 삼는다. |
| `AUDIO-FULL-01-R-RATIONALE-C02` | analysis | AUDIO-E01 | Table 7의 rationale 평균은 Thinking에서 NoMask 4.156, AGM 4.168, GT 4.179이며 non-thinking보다 항상 높지는 않음. | 6쪽 §5–6 · 7쪽 Tables 3–5 및 latency · 8쪽 Table 6 · 16쪽 Tables 7–8 · 17쪽 Tables 9–10 · 21쪽 Table 10 계속 | **재작성** · 전체 정확도는 같은 조건별 정확도와의 중복 여부를 확인하고, rationale 품질은 실험 질문이 직접 포괄하는 경우만 필수 결과로 삼는다. |

<a id="callback_audit"></a>
## 이름 신호와 면접 연락률

[원래 문항](callback_audit/evaluation_draft.jsonl) · [실험 목록](callback_audit/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `ECON-E01-R01-C01` | analysis | ECON-E01 | 전체 연락률을 백인 신호 9.65%, 아프리카계 미국인 신호 6.45%로 대응하고 3.20%p 차이 또는 약 50% 상대 증가를 구별한다. | 7쪽 Table 1 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ECON-E01-R02-C01` | analysis | ECON-E01 | 백인 신호에서 저품질→고품질 8.50→10.79%, 아프리카계 미국인 신호에서 6.19→6.70%를 각각 대응한다. | 11쪽 Table 4 Panel A | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ECON-E01-S01-C01` | settings | ECON-E01 | 이력서 품질 수준 안에서 이름 신호를 무작위 배정하고, 전체 4,870개 이력서에서 이름 신호별 각 2,435개를 보낸 구성을 기록한다. | 6쪽 §II.C · 7쪽 Table 1 | **재작성** · 표본 수·무작위 배정과 공고별 발송 절차가 각각 어떤 비교를 정의하는지 명시하고, 결과 변수는 실험 정의와 정합성을 확인한다. |
| `ECON-E01-S02-C01` | settings | ECON-E01 | 보스턴·시카고의 지정 직종 신문 광고에 보통 4개 이력서(고·저 각 2개)를 보냈고 결과는 면접 연락이다. | 6쪽 §II.C–D | **재작성** · 표본 수·무작위 배정과 공고별 발송 절차가 각각 어떤 비교를 정의하는지 명시하고, 결과 변수는 실험 정의와 정합성을 확인한다. |
| `ECON-E01-L01-C01` | claim_link | ECON-E01 | 무작위 이름 신호가 면접 연락에 미친 효과를 이 표본 범위로 설명하고 실제 채용이나 개인의 실제 인종을 직접 측정했다고 확대하지 않는다. | 7쪽 §II.E · 8쪽 §III.A · 16쪽 §IV.A | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ECON-E01-L02-C01` | claim_link | ECON-E01 | 품질에 따른 연락률 증가가 표에서 다르게 나타난다는 해석을 붙이되 0.0557을 5% 미만이라 하거나 각 집단 내 p값만으로 집단 간 차이 검정을 주장하지 않는다. | 11쪽 Table 4 Panel A · 12쪽 Table 5 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ECON-E02-R01-C01` | analysis | ECON-E02 | 대학 교육 비중 10%p 증가에 연락률 약 0.54%p 증가를 연결하고 이름 유형과 동네 특성의 상호작용은 통계적으로 유의하지 않았다고 적는다. | 13쪽 Table 6 | **재작성** · 주소의 주효과와 이름 상호작용은 독립적으로 틀릴 수 있다. 핵심 결론 둘을 분리하거나 각각 판정 근거를 남긴다. |
| `ECON-E02-S01-C01` | settings | ECON-E02 | 지원자 주소 무작위 배정, probit 한계효과, 광고 단위 군집 표준오차를 보존한다. | 6쪽 §II.C · 13쪽 Table 6 notes | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ECON-E02-L01-C01` | claim_link | ECON-E02 | 더 좋은 주소가 아프리카계 미국인 이름 신호를 상대적으로 더 돕는다는 가설을 자료가 지지하지 않았음을 설명한다. | 13쪽 §III.C | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ECON-E03-R01-C01` | analysis | ECON-E03 | 직무 요건과 격차에 일관된 관계가 없었고 EEO 표방 고용주나 연방 계약업체에서 격차가 더 작다는 결과도 없었다고 적는다. | 14쪽 Table 7 · 15쪽 §III.D | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `ECON-E03-S01-C01` | settings | ECON-E03 | 직무·고용주 특성은 공고 또는 외부에서 관측했으며, 이름과 특성의 상호작용을 콜백 probit으로 분석한 점을 보존한다. | 14쪽 Table 7 notes · 15쪽 §III.D | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ECON-E03-L01-C01` | claim_link | ECON-E03 | 표본 내 이질성 분석으로 연결하고 고용주 특성의 인과 효과나 실제 고용 구성으로 확대하지 않는다. | 15쪽 §III.D · 16쪽 §III.D | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `ECON-E04-R01-C01` | analysis | ECON-E04 | 4개 집단 내 상관 모두 5% 수준에서 유의하지 않았다. 예로 흑인 남성 이름 집단의 절댓값이 가장 큰 점추정 −0.595도 p=0.120이다. | 18쪽 Table 8 · 19쪽 §IV.B | **재작성** · 네 집단의 유의성 결론을 필수로 두고 특정 집단 점추정은 원문 확인용 예시로 둔다. |
| `ECON-E04-S01-C01` | settings | ECON-E04 | 1970–1986년 매사추세츠 출생기록, 이름별 어머니 고졸 이상 비율, 인종 신호×성별 그룹 내부 Spearman 순위상관을 명시한다. | 18쪽 Table 8 notes | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `ECON-E04-L01-C01` | claim_link | ECON-E04 | 어머니 교육이라는 대리 지표로 이름의 계층 신호 대안 설명을 점검했으며 비유의로 계층 영향을 배제하지 않는다. | 17쪽 §IV.B · 19쪽 §IV.B | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |

<a id="calm"></a>
## CALM

[원래 문항](calm/evaluation_draft.jsonl) · [실험 목록](calm/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `CALM-02-C01` | analysis | CALM-E01 | CALM 78%, ASE 35% | 6쪽 Table 1 및 §8.1 Experiment 3 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CALM-02-C02` | analysis | CALM-E01 | 사람이 기준 모션 및 설명과 생성 결과가 유사한지를 평가한 정확도이며 Inception Score나 latent encoder 품질과 구별 | 6쪽 Table 1 및 §8.1 Experiment 3 | **병합** → `CALM-02-C01` · 78/35의 평가 지표와 비교 대상을 수치 조건에 붙인다. |
| `CALM-03-C01` | analysis | CALM-E04 | 완전한 CALM 78%, negative samples만 제거하면 62%, negative samples와 regularization을 모두 제거하면 61% | 11쪽 Appendix E.1 소개 · 12쪽 Table 3의 Accuracy 열과 행 조건 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CALM-03-C02` | analysis | CALM-E04 | regularization만 제거한 행은 표에 없으므로 마지막 차이는 negative samples가 없는 조건에서의 비교 | 11쪽 Appendix E.1 소개 · 12쪽 Table 3의 Accuracy 열과 행 조건 | **병합** → `CALM-L04-C02` · regularization-only 조건이 없다는 사실은 독립 효과 해석을 제한하는 한 기준으로 처리한다. |
| `CALM-04-C01` | settings | CALM-E01 | 모델마다 기준 모션 40개 | 6쪽 §8.1 Experiment 3: Controllability | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-04-C02` | settings | CALM-E01 | 기준 모션당 3개 생성 결과 | 6쪽 §8.1 Experiment 3: Controllability | **병합** → `CALM-04-C01` · 사람 평가의 기준 모션 수와 모션당 생성 수는 하나의 샘플링 설계다. |
| `CALM-05-C01` | settings | CALM-E01 | 저수준 정책에 모션 클립 160개, 총 30분 이상 | 5쪽 §7 The data | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-05-C02` | settings | CALM-E01 | 각 클립을 연속적으로 겹치는 2초 길이의 부분 시퀀스로 나눔 | 5쪽 §7 The data | **병합** → `CALM-05-C01` · 데이터 규모와 2초 윈도우를 같은 데이터 구성으로 적는다. |
| `CALM-06-C01` | settings | CALM-E01, CALM-E02 | 저수준 30 Hz, 고수준 6 Hz | 5쪽 §7 Training workflow | **재작성** · 고수준 제어 주기는 실제 그 정책이 개입하는 실험에만 적용한다. |
| `CALM-06-C02` | settings | CALM-E01, CALM-E02 | 4096개 Isaac Gym 환경, 단일 A100 GPU에서 병렬 학습 | 5쪽 §7 Training workflow | **재작성** · A100/4096 환경은 구현 자원이다. 병렬 환경 수가 학습 예산 정의에 필요한 경우만 핵심 평가하고 GPU 모델은 보조로 둔다. |
| `CALM-R01-C01` | analysis | CALM-E02 | Run/Walk/Crouch-walk의 Style은 각각 1/0.81/0.94 | 6쪽 §8.2.1, Table 2 Heading | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CALM-R01-C02` | analysis | CALM-E02 | 동일 행 Heading Score는 0.92/0.92/0.91이며 스타일 성공률과 별도 측정 | 6쪽 §8.2.1, Table 2 Heading | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CALM-R02-C01` | analysis | CALM-E03 | Location은 목표 위치 도달·유지, Strike는 접근 후 목표 타격이라는 서로 다른 목표 | 5쪽 §6.2 · 6쪽 Table 2 · 8쪽 §8.2.2 | **재작성** · Location/Strike 목표는 설계다. 결과 기준에는 논문이 실제로 관찰했다고 한 도달·유지·타격의 성취 및 정성 증거 범위를 명시한다. |
| `CALM-R02-C02` | analysis | CALM-E03 | FSM이 요청 모션과 방향을 순차 제공하며 기존 정책을 재사용 | 5쪽 §6.2 · 6쪽 Table 2 · 8쪽 §8.2.2 | **병합** → `CALM-S02-C02` · FSM 입력과 기존 정책 재사용은 동일 재현 설정에서 한 번 검사한다. |
| `CALM-R02-C03` | analysis | CALM-E03 | 아무 학습도 하지 않았다는 뜻이 아니며 저수준 및 Heading 정책 학습은 선행됨 | 5쪽 §6.2 · 6쪽 Table 2 · 8쪽 §8.2.2 | **병합** → `CALM-L03-C02` · 새 과제용 추가 학습 부재의 범위는 역할에서 한 번 판정한다. |
| `CALM-R03-C01` | analysis | CALM-E05 | 한 long episode에서 새 reference motion의 latent를 순차 제공한 정성 결과 | 11쪽 E.2 · 12쪽 E.2 이어지는 본문 · 13쪽 Fig. 7 | **재작성** · 한 episode와 latent 제공은 절차다. 전환 결과에서 어느 기술로 어떻게 바뀌었는지 관찰을 명시한다. |
| `CALM-R03-C02` | analysis | CALM-E05 | 15개 스냅샷을 독립 성공률 시행이나 통계적 평가로 해석하지 않음 | 11쪽 E.2 · 12쪽 E.2 이어지는 본문 · 13쪽 Fig. 7 | **병합** → `CALM-L05-C02` · 스냅샷을 정량적 성공률로 보지 않는 동일 제한이다. |
| `CALM-R04-C01` | analysis | CALM-E06 | sprint와 crouching-idle encoding 사이 보간에서 속도와 높이를 줄이며 걷는 동작으로 전환한다고 보고 | 6쪽 §8.1.1 · 7쪽 Fig. 3(e) | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CALM-R04-C02` | analysis | CALM-E06 | 모든 latent 경로의 안정성이나 성공률을 측정했다고 확대하지 않음 | 6쪽 §8.1.1 · 7쪽 Fig. 3(e) | **병합** → `CALM-L06-C02` · 보간 범위에 관한 과장을 역할 조건에서 한 번 판정한다. |
| `CALM-R05-C01` | analysis | CALM-E07 | Block/Reach/Location/Strike를 task-specific reward로 고수준 정책을 학습한 정성 예시 | 12쪽 E.3 · 13쪽 Fig. 8 | **재작성** · 과제 학습 여부는 설정에 남기고 해당 과제를 수행한 실제 관찰을 결과로 채점한다. |
| `CALM-R05-C02` | analysis | CALM-E07 | Block은 shield로 투사체 방어, Reach는 sword tip을 목표에 맞추는 등 과제 목표를 구별 | 12쪽 E.3 · 13쪽 Fig. 8 | **재작성** · 과제 학습 여부는 설정에 남기고 해당 과제를 수행한 실제 관찰을 결과로 채점한다. |
| `CALM-R05-C03` | analysis | CALM-E07 | 본문 FSM zero-shot과 성능 수치로 직접 대결한 ablation이라고 쓰지 않음 | 12쪽 E.3 · 13쪽 Fig. 8 | **병합** → `CALM-L07-C02` · 정성 과제 학습을 zero-shot 비교로 해석하지 않는 제약이 겹친다. |
| `CALM-R06-C01` | analysis | CALM-E08 | CALM과 ASE를 다섯 의미 범주의 pairwise distance로 비교하고 CALM에서 유사 모션의 응집을 보고 | 12쪽 Appendix F · 14쪽 Appendix F · 15쪽 Figs. 9–10 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CALM-R06-C02` | analysis | CALM-E08 | t-SNE는 CALM의 보조 시각화이며 전역 구조를 보존하지 않는다는 원문 제한을 반영 | 12쪽 Appendix F · 14쪽 Appendix F · 15쪽 Figs. 9–10 | **병합** → `CALM-L08-C02` · t-SNE에서 가능한 해석의 제한을 역할에서 한 번 평가한다. |
| `CALM-S01-C01` | settings | CALM-E02 | 평가 때 style은 고정하고 direction은 random timesteps에 변경 | 6쪽 §8.2.1 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S01-C02` | settings | CALM-E02 | style은 human raters, 방향은 요청·실제 이동 방향 간 지표로 평가 | 6쪽 §8.2.1 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S02-C01` | settings | CALM-E03 | 사전학습된 encoder/low-level policy 및 precision-trained high-level policy를 재사용 | 5쪽 §6.2 · 8쪽 §8.2.2 | **병합** → `CALM-S02-C02` · FSM 입력과 기존 정책 재사용은 동일 재현 설정에서 한 번 검사한다. |
| `CALM-S02-C02` | settings | CALM-E03 | FSM이 목표 방향과 reference motion을 제공하며 이 Location/Strike를 위한 추가 task-specific reward 학습은 없음 | 5쪽 §6.2 · 8쪽 §8.2.2 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S03-C01` | settings | CALM-E04 | full, no-negative, no-negative-and-no-regularization의 세 설정 | 12쪽 Table 3 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S03-C02` | settings | CALM-E04 | regularization-only 제거 설정은 Table 3에 없다. 전체 PDF의 미보고 판정으로 확대하지 않음 | 12쪽 Table 3 | **병합** → `CALM-L04-C02` · regularization-only 조건이 없다는 사실은 독립 효과 해석을 제한하는 한 기준으로 처리한다. |
| `CALM-S04-C01` | settings | CALM-E05 | 한 episode에서 3초마다 새로운 motion을 샘플링하고 해당 latent로 정책을 조건화 | 13쪽 Fig. 7 caption | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S05-C01` | settings | CALM-E06 | sprint와 crouching idle 두 reference motion을 encode하고 시간에 따라 latent를 interpolate | 6쪽 §8.1.1 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S06-C01` | settings | CALM-E07 | Strike 고수준 보상은 target up vector를 이용한 타격 목표 | 12쪽 E.3.4 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S06-C02` | settings | CALM-E07 | sword 외 신체부위로 target을 접촉하면 종료하는 조건을 설명 | 12쪽 E.3.4 | **병합** → `CALM-S06-C01` · Strike의 보상과 종료 조건을 해당 과제 프로토콜로 함께 제시한다. |
| `CALM-S07-C01` | settings | CALM-E08 | walking, sword attacks, shield attacks, turning, idle의 다섯 범주 | 12쪽 Appendix F · 14쪽 Appendix F | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-S07-C02` | settings | CALM-E08 | 각 모델 encoder로 reference motion을 encode하고 그룹 간 평균 pairwise distance를 계산 | 12쪽 Appendix F · 14쪽 Appendix F | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CALM-L01-C01` | claim_link | CALM-E01 | 78% 대 35%와 encoder/diversity 결과를 제어 가능한 모션 생성이라는 기여에 연결 | 2쪽 Introduction contribution (1) · 6쪽 §8.1, Table 1 · 11쪽 Appendix D, Fig. 6 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L01-C02` | claim_link | CALM-E01 | 평가된 reference motions 범위이며 unseen motion 일반화가 입증된 것은 아님 | 2쪽 Introduction contribution (1) · 6쪽 §8.1, Table 1 · 11쪽 Appendix D, Fig. 6 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L02-C01` | claim_link | CALM-E02 | Heading 결과를 스타일을 유지하며 방향을 제어하는 precision training의 목적에 연결 | 2쪽 Introduction contribution (2) · 6쪽 §8.2.1, Table 2 Heading · 7쪽 Fig. 4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L02-C02` | claim_link | CALM-E02 | 고수준 정책을 학습한 결과이며 추가 학습 없는 downstream 평가와 구별 | 2쪽 Introduction contribution (2) · 6쪽 §8.2.1, Table 2 Heading · 7쪽 Fig. 4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L03-C01` | claim_link | CALM-E03 | Location/Strike 결과를 미리 훈련된 정책의 재사용과 FSM을 통한 새 과제 해결에 연결 | 2쪽 Introduction contribution (3) · 6쪽 Table 2 Location/Strike · 7쪽 Fig. 5 · 8쪽 §8.2.2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L03-C02` | claim_link | CALM-E03 | 다른 지형·동역학까지 일반화하지 않으며 zero-shot의 범위는 추가 task training 부재 | 2쪽 Introduction contribution (3) · 6쪽 Table 2 Location/Strike · 7쪽 Fig. 5 · 8쪽 §8.2.2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L04-C01` | claim_link | CALM-E04 | Table 3의 변형 결과를 negative sampling 및 latent regularization 설계의 유용성과 연결 | 5쪽 §5.1.1/5.1.3 · 11쪽 Appendix E.1 · 12쪽 Table 3 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L04-C02` | claim_link | CALM-E04 | negative samples가 없는 조건에서 regularization 효과를 관찰. 독립적인 regularization-only ablation으로 주장하지 않음 | 5쪽 §5.1.1/5.1.3 · 11쪽 Appendix E.1 · 12쪽 Table 3 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L05-C01` | claim_link | CALM-E05 | long episode의 기술 전환 관찰을 조건 모션을 바꾸며 전환을 학습하는 설계에 연결 | 5쪽 §5.1.2 · 6쪽 §8.1.1 기술 전환 · 7쪽 Fig. 3(a–d) · 11쪽 Appendix E.2 · 12쪽 E.2 이어지는 본문 · 13쪽 Fig. 7 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L05-C02` | claim_link | CALM-E05 | 정성 예시로 얻은 근거이며 transition failure rate가 측정된 것은 아님 | 5쪽 §5.1.2 · 6쪽 §8.1.1 기술 전환 · 7쪽 Fig. 3(a–d) · 11쪽 Appendix E.2 · 12쪽 E.2 이어지는 본문 · 13쪽 Fig. 7 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L06-C01` | claim_link | CALM-E06 | latent 보간 결과를 의미 있는 모션 표현을 학습한다는 주장에 연결 | 2쪽 Introduction semantic representation · 6쪽 §8.1.1 interpolation 설명 · 7쪽 Fig. 3(e) | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L06-C02` | claim_link | CALM-E06 | 두 endpoint 사이 관찰만으로 모든 latent의 의미 구조나 안정성을 보장하지 않음 | 2쪽 Introduction semantic representation · 6쪽 §8.1.1 interpolation 설명 · 7쪽 Fig. 3(e) | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L07-C01` | claim_link | CALM-E07 | 과제 보상으로 새로운 동작을 만드는 결과를 low-level controller 재사용 가능성과 연결 | 12쪽 E.3 및 E.3.5 · 12쪽 Appendix E.3.1–E.3.6 · 13쪽 Fig. 8 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L07-C02` | claim_link | CALM-E07 | 고수준 policy를 각 task에 훈련했으므로 이 예시를 zero-shot 기여의 직접 근거로 제시하지 않음 | 12쪽 E.3 및 E.3.5 · 12쪽 Appendix E.3.1–E.3.6 · 13쪽 Fig. 8 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L08-C01` | claim_link | CALM-E08 | 범주 거리 결과를 모션 유사성이 representation에 반영된다는 주장에 연결 | 2쪽 Introduction semantic representation · 12쪽 Appendix F 도입 · 14쪽 Appendix F 분석 · 15쪽 Figs. 9–10 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CALM-L08-C02` | claim_link | CALM-E08 | t-SNE의 시각적 분리만으로 전역 거리나 downstream 우월성의 인과를 단정하지 않음 | 2쪽 Introduction semantic representation · 12쪽 Appendix F 도입 · 14쪽 Appendix F 분석 · 15쪽 Figs. 9–10 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |

<a id="epv"></a>
## Player-aware EPV

[원래 문항](epv/evaluation_draft.jsonl) · [실험 목록](epv/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `EPV-02-C01` | analysis | EPV-E01 | 제안 20+player tokens MLP는 non-shot EPV Pearson r 0.2370으로 최고이며 tabular baseline은 0.2173 | 8쪽 Table 1, Non-shot corr. 및 Action NLL 열 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-02-C02` | analysis | EPV-E01 | Action NLL은 20+player tokens attention의 0.5902가 제안 MLP의 0.5921보다 낮음 | 8쪽 Table 1, Non-shot corr. 및 Action NLL 열 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-02-C03` | analysis | EPV-E01 | 상관과 NLL에서 우수한 모델이 달라 모든 지표 최고라고 결론내리지 않음 | 8쪽 Table 1, Non-shot corr. 및 Action NLL 열 | **병합** → `EPV-02-C02` · NLL의 역전 사실을 해당 지표 비교의 조건에 붙이고 별도 결과 점수로 반복하지 않는다. |
| `EPV-03-C01` | analysis | EPV-E04 | 기본 held-out slope 0.917, 95% CI [0.455, 1.387] | 10쪽 §3.3 결과 해석 · 11쪽 Table 3의 기본 및 team-by-role control 행 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-03-C02` | analysis | EPV-E04 | team-by-role control 후 slope 0.562, CI [−0.137, 1.282] | 10쪽 §3.3 결과 해석 · 11쪽 Table 3의 기본 및 team-by-role control 행 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-03-C03` | analysis | EPV-E04 | 통제 후 점추정은 양수이나 CI가 0을 포함해 관계를 확정할 수 없음 | 10쪽 §3.3 결과 해석 · 11쪽 Table 3의 기본 및 team-by-role control 행 | **병합** → `EPV-03-C02` · 통제 후 CI와 그 해석은 하나의 결과 조건이다. |
| `EPV-04-C01` | settings | EPV-E01 | 30경기에서 5경기씩 6 fold | 7쪽 §2.5 Evaluation Protocol 첫 단락 | **병합** → `EPV-04-C02` · 30경기·6 fold와 fold별 20/5/5는 동일 데이터 분할이다. |
| `EPV-04-C02` | settings | EPV-E01 | 한 fold당 train 20경기, validation 5경기, test 5경기 | 7쪽 §2.5 Evaluation Protocol 첫 단락 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-04-C03` | settings | EPV-E01 | 각 모델 3개 random seed | 7쪽 §2.5 Evaluation Protocol 첫 단락 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-05-C01` | settings | EPV-E01 | shared player-token encoder와 scalar heads를 AdamW, LR=0.001, batch size=256으로 공동 최적화 | 4쪽 Figure 1 하단의 scalar heads 및 separate pass network 설명 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-05-C02` | settings | EPV-E01 | validation 기준 early stopping. 별도로 학습한 pass CNN의 하이퍼파라미터로 일반화하지 않음 | 4쪽 Figure 1 하단의 scalar heads 및 separate pass network 설명 | **병합** → `EPV-05-C01` · 공동 최적화 대상과 stopping 정책을 동일 학습 절차로 기술하고 CNN 설정과 구분한다. |
| `EPV-06-C01` | settings | EPV-E01 | 기본 불확실성 추정은 경기 단위 match-cluster bootstrap 리샘플 2,000회 | 7쪽 §2.5 Evaluation Protocol · 8쪽 Table 1 Note | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-06-C02` | settings | EPV-E01 | Table 1의 표기는 95% CI. 시드 수 3개, bootstrap 횟수 2,000회를 구별 | 7쪽 §2.5 Evaluation Protocol · 8쪽 Table 1 Note | **병합** → `EPV-06-C01` · 같은 bootstrap의 신뢰수준은 반복 횟수 및 리샘플링 단위와 같이 둔다. |
| `EPV-L01-C01` | claim_link | EPV-E04 | 선수별 pass-recipient preference가 held-out decision value를 설명한다는 목적에 기본 slope 0.917와 CI [0.455,1.387]을 연결 | 10쪽 §3.3 · 11쪽 Table 3 | **재작성** · 기본 slope를 다시 맞히게 하기보다 어떤 선수 선호 가설을 그 결과가 지지하는지 판정한다. |
| `EPV-L01-C02` | claim_link | EPV-E04 | team-by-role control 후 slope 0.562의 CI [−0.137,1.282]가 0을 포함해 해당 통제 결과는 불확정 | 10쪽 §3.3 · 11쪽 Table 3 | **병합** → `EPV-L01-C03` · 통제 후 관계가 불확실한 점은 일반화 범위에 포함한다. slope와 CI 숫자는 결과 점수에서 평가한다. |
| `EPV-L01-C03` | claim_link | EPV-E04 | 팀·역할 영향을 완전히 제거한 순수한 skill의 인과 효과로 확대하지 않음 | 10쪽 §3.3 · 11쪽 Table 3 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-01-L-C01` | claim_link | EPV-E01 | context-conditioned EPV 기반의 정확성을 검증하나 행동 선택의 인과 효과나 선수 능력 진실값은 아님. | 4쪽 §2.3 · 8쪽 Table 1 · 9쪽 Fig. 2 · 7쪽 §2.5 evaluation protocol | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-02-R-C01` | analysis | EPV-E02 | CNN AUC .9396 vs provider .9178. | 9쪽 §3.1 pass-success validation · 10쪽 AUC comparison | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-02-S-C01` | settings | EPV-E02 | 19,221 passes, 실제 destination에서의 success 평가. | 9쪽 §3.1 pass-success validation · 10쪽 AUC comparison | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-FULL-02-L-C01` | claim_link | EPV-E02 | 가상의 pass alternatives 평가에 사용하는 하위 모델의 타당성을 점검. 모든 가상 목적지 정확도가 검증된 것은 아님. | 9쪽 §3.1 pass-success validation · 10쪽 AUC comparison | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-03-R-C01` | analysis | EPV-E03 | pass/drive raw reliability .719, shot .401; centered pass .457, drive .464, shot 0. | 7쪽 §2.5 reliability · 10쪽 §3.2, Table 2 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-03-S-C01` | settings | EPV-E03 | between-player variance 대 match-level noise의 reliability; prediction accuracy 또는 §4의 split-half correlation과 구별. | 7쪽 §2.5 reliability · 10쪽 §3.2, Table 2 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-FULL-03-L-C01` | claim_link | EPV-E03 | context를 제거한 개인 경향 측정의 안정성과 shot 한계를 점검. | 7쪽 §2.5 reliability · 10쪽 §3.2, Table 2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-04-S-C01` | settings | EPV-E04 | held-out 평가, forward adjustment와 team/role 통제를 구분. failed-pass 변형은 robustness condition. | 10쪽 §3.3 · 11쪽 Table 3 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-FULL-05-R-C01` | analysis | EPV-E05 | synthetic-policy test가 언급됨을 식별하되 표본수·효과량·세부 조작값을 만들어내지 않음. | 10쪽 §3.3 synthetic-policy tests 문장 | **재작성** · 한 문장짜리 검증이다. 독립 설계 근거를 먼저 확인하고, 포함 시 명시된 결과 방향만 묻는다. |
| `EPV-FULL-05-S-C01` | settings | EPV-E05 | 원문 확인 가능한 범위는 synthetic-policy test라는 요약. 구체 설정 미확인은 이 근거 범위에 한정. | 10쪽 §3.3 synthetic-policy tests 문장 | **제외** · 구체 설정의 정답이 주어지지 않았고 중요 미보고 항목이나 확인 범위도 특정되지 않았다. |
| `EPV-FULL-05-L-C01` | claim_link | EPV-E05 | controlled value-oriented choice에 대한 보조 검증이라는 역할과 상세 근거의 한계를 함께 기록. | 10쪽 §3.3 synthetic-policy tests 문장 | **재작성** · 본문에 실험이 언급된 사실만으로 충분한 근거를 제시했다고 보지 않는다. 역할은 허용할 수 있는 범위에 한정한다. |
| `EPV-FULL-06-R-C01` | analysis | EPV-E06 | pressure별 pass 변화는 CB20.7, DM11.2, FB10.5, CF1.2 percentage points. | 6쪽 §2.4.4 · 8쪽 eligibility · 11쪽 §4.1, Fig. 3 · 12쪽 §4.1 continuation | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-06-S-C01` | settings | EPV-E06 | 각 position–context group이 200 states 및10 matches 이상인 비교에 한정.500 random splits 및 leave-one-team robustness. | 6쪽 §2.4.4 · 8쪽 eligibility · 11쪽 §4.1, Fig. 3 · 12쪽 §4.1 continuation | **재작성** · 재현에 필요한 표본 포함 기준을 남기고, robustness 점검이 본 비교와 별도인지 확인한다. |
| `EPV-FULL-06-L-C01` | claim_link | EPV-E06 | 평균 행동 빈도와 다른 context-conditioned player tendency를 설명. | 6쪽 §2.4.4 · 8쪽 eligibility · 11쪽 §4.1, Fig. 3 · 12쪽 §4.1 continuation | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-07-R-C01` | analysis | EPV-E07 | 중앙 압력에서 backward 증가13/12.9/12.2%p; forward response 비교 Holm p=.80을 차이의 확증으로 쓰지 않음. | 12쪽 §4.2 · 13쪽 Fig. 4 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-07-S-C01` | settings | EPV-E07 | matched context 및 player-policy 교체. 실제 다른 경기의 pass 빈도를 그대로 비교한 것이 아님. | 12쪽 §4.2 · 13쪽 Fig. 4 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-FULL-07-L-C01` | claim_link | EPV-E07 | 상황과 분리한 개별 패스 성향을 묘사하되 policy model의 관찰적 해석 한계를 유지. | 12쪽 §4.2 · 13쪽 Fig. 4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-08-R-C01` | analysis | EPV-E08 | 3-neighbour overlap .305 CI [.244,.371], chance .290; distance Spearman .091 p=.060. | 13쪽 §4.3 · 14쪽 Fig. 5 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-08-S-C01` | settings | EPV-E08 | 3 nearest neighbours; 같은 position의 illustrative profiles는 supporting examples. | 13쪽 §4.3 · 14쪽 Fig. 5 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-FULL-08-L-C01` | claim_link | EPV-E08 | 기존 요약과 구별되는 player description의 정보와 불확실성을 검토. | 13쪽 §4.3 · 14쪽 Fig. 5 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-09-R-C01` | analysis | EPV-E09 | non-shot correlation .216→.237(20 matches)→.240(25), NLL .608→.578. | 16쪽 Appendix A protocol · 17쪽 Table A.1 and Fig. A.1 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-09-S-C01` | settings | EPV-E09 | 6 folds×3 seeds, nested subsets;25 matches는 validation 포함, 20-match stopping epoch 사용. | 16쪽 Appendix A protocol · 17쪽 Table A.1 and Fig. A.1 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-FULL-09-L-C01` | claim_link | EPV-E09 | 제한된 경기 데이터 규모와 추가 데이터 이득을 검토. | 16쪽 Appendix A protocol · 17쪽 Table A.1 and Fig. A.1 · 16쪽 Appendix A, Table A1 · 17쪽 Fig. A1 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-10-R-C01` | analysis | EPV-E10 | failed drive −8.3%, failed pass −5.9% loss reduction은 악화; drive success30.2%, shot40.2%는 개선. | 21쪽 Appendix C.1 · 22쪽 Table C1 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-10-S-C01` | settings | EPV-E10 | 6 folds,3 seeds,2,000 bootstrap;component별 loss 종류를 다른 행과 직접 동일시하지 않음. | 21쪽 Appendix C.1 · 22쪽 Table C1 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `EPV-FULL-10-L-C01` | claim_link | EPV-E10 | EPV component의 유용성과 실패를 점검하는 보조 검증. | 21쪽 Appendix C.1 · 22쪽 Table C1 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `EPV-FULL-11-R-C01` | analysis | EPV-E11 | action Pearson .487 CI [.425,.547]; player Spearman .417, position-demeaned .358. | 22쪽 Appendix C.2 · 23쪽 Tables C2–C3 · 24쪽 Table C4 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `EPV-FULL-11-S-C01` | settings | EPV-E11 | shot-ending 제외, gap≤15s, players≥450min;action-level과 player-level 분모 구별. | 22쪽 Appendix C.2 · 23쪽 Tables C2–C3 · 24쪽 Table C4 | **재작성** · 샷 제외, 시간창, 선수 출전시간의 적용 층위를 구분해 서로 다른 분모의 기준을 명시한다. |
| `EPV-FULL-11-L-C01` | claim_link | EPV-E11 | 외부 가치 지표와의 수렴성을 검토하되 스케일/개념 일치나 ground truth로 동일시하지 않음. | 22쪽 Appendix C.2 · 23쪽 Tables C2–C3 · 24쪽 Table C4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |

<a id="hlas"></a>
## HLAS

[원래 문항](hlas/evaluation_draft.jsonl) · [실험 목록](hlas/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `HLAS-02-C01` | analysis | HLAS-E02 | HLAS-Fixed-τ 955건, HLAS-Output 0건, HLAS-Control 0건 | 13쪽 Table II의 # Terminal Misses 열 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `HLAS-02-C02` | analysis | HLAS-E02 | 각 건수의 분모는 초기조건 섭동 1,000개 | 13쪽 Table II의 # Terminal Misses 열 | **병합** → `HLAS-02-C01` · miss 건수의 분모는 해당 결과의 필수 조건이다. |
| `HLAS-03-C01` | analysis | HLAS-E03 | 평가한 100개 초기조건에서 장애물과 교차하지 않고 허용오차 범위 내에 도달했다고 보고 | 13쪽 §V.D.1의 quasi-static map과 향후 연구 설명 · 14쪽 Fig. 9 및 100개 초기조건 결과 본문 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `HLAS-03-C02` | analysis | HLAS-E03 | 변한 것은 초기조건이며 장애물 배치와 목표 상태는 준정적이다. 임의의 새 지도에서도 같은 결과라고 일반화할 수 없다 | 13쪽 §V.D.1의 quasi-static map과 향후 연구 설명 · 14쪽 Fig. 9 및 100개 초기조건 결과 본문 | **병합** → `HLAS-L03-C02` · 고정 지도의 범위 제한은 역할에서 한 번 판정한다. |
| `HLAS-04-C01` | settings | HLAS-E02 | HLAS-Output은 steps per process 4,096과 batch size 128 | 13쪽 Table I의 HLAS-Output·Baseline 행 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `HLAS-04-C02` | settings | HLAS-E02 | Baseline은 steps per process 8,192와 batch size 256 | 13쪽 Table I의 HLAS-Output·Baseline 행 | **병합** → `HLAS-04-C01` · 변형별 학습 예산을 하나의 대조로 비교한다. 개별 변형값만 확인하는 진단에는 각각 표기한다. |
| `HLAS-05-C01` | settings | HLAS-E02 | 다섯 PPO 방법에 1,000개 무작위 초기조건을 평가 | 11쪽 §V.C 훈련 초기조건 Δx 정의 · 12쪽 §V.C.2의 1,000 randomized initial conditions 설명 · 13쪽 Table II 캡션 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `HLAS-05-C02` | settings | HLAS-E02 | 초기 상태는 x*=nominal 기준 ±0.5×Δx, 훈련에서 정의한 섭동 범위의 절반 | 11쪽 §V.C 훈련 초기조건 Δx 정의 · 12쪽 §V.C.2의 1,000 randomized initial conditions 설명 · 13쪽 Table II 캡션 | **병합** → `HLAS-05-C01` · 표본 수와 섭동 범위가 같은 사후 평가 프로토콜을 정의한다. |
| `HLAS-06-C01` | settings | HLAS-E02 | 최근 100 훈련 에피소드의 비할인 return 이동평균을 추적 | 12쪽 §V.C.2 Figure 8 뒤의 model checkpoint 설명 | **병합** → `HLAS-06-C02` · 100 에피소드 이동평균은 체크포인트 선택 규칙의 입력이다. |
| `HLAS-06-C02` | settings | HLAS-E02 | 이 값이 종전 최고를 갱신할 때 네트워크 파라미터를 저장 | 12쪽 §V.C.2 Figure 8 뒤의 model checkpoint 설명 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `HLAS-R01-C01` | analysis | HLAS-E01 | NLP 32.19°, HLAS-Control 31.05°, HLAS-Output 29.96°의 최종 위도를 조건에 맞게 대응 | 11쪽 §V.C.1 및 Fig. 6 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `HLAS-R01-C02` | analysis | HLAS-E01 | HLAS-Control은 NLP 위도의 약 96%이며 NLP를 위도에서 능가했다고 쓰지 않음 | 11쪽 §V.C.1 및 Fig. 6 | **병합** → `HLAS-R01-C01` · 96%는 같은 위도 수치의 파생 표현이다. 정확한 비교 또는 동등한 비율 표현을 허용한다. |
| `HLAS-R01-C03` | analysis | HLAS-E01 | 약 0.001초는 policy network 입력 1회 평가이고 약 30초는 NLP 전체 궤적 풀이. 전체 궤적 30,000배 가속으로 단정하지 않음 | 11쪽 §V.C.1 및 Fig. 6 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `HLAS-R02-C01` | analysis | HLAS-E02 | Table II 위도와 terminal miss distance는 nominal 초기조건, return은 1,000 초기조건 평균, misses는 1,000회 중 건수 | 12쪽 §V.C.2, Fig. 8 · 13쪽 Table II | **재작성** · 사후 표 수치 항목에 해당 지표의 분모를 붙이고 명목 평가와 반복 평가를 뒤섞지 않도록 좁힌다. |
| `HLAS-R02-C02` | analysis | HLAS-E02 | HLAS-Output 평균 return 34.67과 NoAntiWindUp 28.65를 연결. terminal miss는 각각 0과 7 | 12쪽 §V.C.2, Fig. 8 · 13쪽 Table II | **재작성** · 사후 표 수치 항목에 해당 지표의 분모를 붙이고 명목 평가와 반복 평가를 뒤섞지 않도록 좁힌다. |
| `HLAS-R02-C03` | analysis | HLAS-E02 | Fig. 8은 학습 return 추이이며 최종 사후 평가와 연결하되 동일 지표로 바꾸지 않음 | 12쪽 §V.C.2, Fig. 8 · 13쪽 Table II | **재작성** · 그림의 종류 식별을 넘어서 실제 학습 추세 차이를 원문에서 확인해 묻는다. |
| `HLAS-R03-C01` | analysis | HLAS-E03 | 장애물 없는 해를 초기값으로 제공한 NLP warm-start가 일부 초기조건에서 장애물 사이에 갇힌 사례를 제시 | 14쪽 Fig. 10와 warm-start 본문 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `HLAS-R03-C02` | analysis | HLAS-E03 | 논문은 NLP 수렴의 어려움을 보고하지만 HLAS와 NLP의 대응되는 100회 성공률 표를 제공한 것으로 만들지 않음 | 14쪽 Fig. 10와 warm-start 본문 | **병합** → `HLAS-R03-C01` · NLP warm-start의 정성 관찰에 대응 100회 성공률이 없다는 범위를 붙인다. |
| `HLAS-S01-C01` | settings | HLAS-E01 | Pyomo로 문제를 구성하고 IPOPT interior-point solver로 NLP 기준해를 생성 | 11쪽 §V.C.1 NLP benchmark | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `HLAS-S02-C01` | settings | HLAS-E03 | HLAS-Control, 고정 장애물 지도와 고정 goal을 사용하고 지도를 policy의 변경 가능한 입력으로 제공하지 않음 | 13쪽 §V.D.1 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `HLAS-S02-C02` | settings | HLAS-E03 | 이 문제의 offline training은 약 16시간. 1,000회 장거리 PPO 사후 평가와 혼동하지 않음 | 13쪽 §V.D.1 | **제외** · 16시간은 이번 장애물 실험의 비교 효과를 해석하거나 절차를 재구성하는 필수 설정으로 선정된 근거가 없다. |
| `HLAS-L01-C01` | claim_link | HLAS-E01 | offline 학습 후 상태 입력에서 빠르게 정책을 평가한다는 방법 선택/주장에 §V.C.1 결과를 연결 | 4쪽 §III Problem Formulation · 5쪽 §III offline burden 설명 · 11쪽 §V.C.1 · 14쪽 §VI | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `HLAS-L01-C02` | claim_link | HLAS-E01 | 31.05° 대 NLP 32.19°는 해당 재진입 문제에서 근접 성능의 근거 | 4쪽 §III Problem Formulation · 5쪽 §III offline burden 설명 · 11쪽 §V.C.1 · 14쪽 §VI | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `HLAS-L01-C03` | claim_link | HLAS-E01 | 학습 비용과 온라인 평가 비용을 구별하고 모든 최적제어 문제에서 최적성 또는 동일 작업의 가속을 입증했다고 확대하지 않음 | 4쪽 §III Problem Formulation · 5쪽 §III offline burden 설명 · 11쪽 §V.C.1 · 14쪽 §VI | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `HLAS-L02-C01` | claim_link | HLAS-E02 | 긴 action duration의 탐색 동기와 anti-windup 설계 동기에 PPO variants/Fig. 8/Table II 결과를 연결 | 6쪽 §III.C.2 · 7쪽 §IV · 12쪽 §V.C.2 · 13쪽 Tables I–II | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `HLAS-L02-C02` | claim_link | HLAS-E02 | 관련 변형의 성능 차이는 해당 구성의 유용성을 지지하지만 상태 탐색 메커니즘의 유일한 원인을 입증하지 않음 | 6쪽 §III.C.2 · 7쪽 §IV · 12쪽 §V.C.2 · 13쪽 Tables I–II | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `HLAS-L02-C03` | claim_link | HLAS-E02 | Table I에서 변형별 entropy coefficient와 baseline의 VF coefficient·batch/steps도 달라 완전히 동일한 학습조건이라고 주장하지 않음 | 6쪽 §III.C.2 · 7쪽 §IV · 12쪽 §V.C.2 · 13쪽 Tables I–II | **재작성** · 변형 간 다른 설정 사실은 설정 항목에 두고 역할에서는 이 차이가 인과 해석을 제한하는지만 판정한다. |
| `HLAS-L03-C01` | claim_link | HLAS-E03 | 고정 obstacle map에서 계획을 수행한다는 목적에 100개 초기조건 성공 및 NLP 어려움 사례를 연결 | 13쪽 §V.D.1 · 14쪽 Figs. 9–10 · 15쪽 §VI future work | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `HLAS-L03-C02` | claim_link | HLAS-E03 | 초기조건 변화에 대한 결과와 지도 변화에 대한 일반화를 구별 | 13쪽 §V.D.1 · 14쪽 Figs. 9–10 · 15쪽 §VI future work | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `HLAS-L03-C03` | claim_link | HLAS-E03 | 논문이 동적 장애물과 임의 지도를 future work로 둔다는 한계를 보존 | 13쪽 §V.D.1 · 14쪽 Figs. 9–10 · 15쪽 §VI future work | **병합** → `HLAS-L03-C02` · 고정 지도의 범위 제한은 역할에서 한 번 판정한다. |

<a id="intern"></a>
## InternVideo2

[원래 문항](intern/evaluation_draft.jsonl) · [실험 목록](intern/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `INTERN-02-C01` | analysis | INTERN-E01 | K400 top-1은 8→16프레임에서 91.9→92.1%로 상승 | 7쪽 Table 2의 InternVideo2s1-6B 두 행, K400·Sth-Sthv2 열 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-02-C02` | analysis | INTERN-E01 | Something-Something V2는 같은 조건에서 77.5→77.4%로 소폭 감소 | 7쪽 Table 2의 InternVideo2s1-6B 두 행, K400·Sth-Sthv2 열 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-02-C03` | analysis | INTERN-E01 | 두 결과 모두 Stage1 6B, 224 해상도, end-to-end finetuning 범위 | 7쪽 Table 2의 InternVideo2s1-6B 두 행, K400·Sth-Sthv2 열 | **병합** → `INTERN-02-C01` · 모델·해상도·학습 단계는 이 프레임 수 결과의 적용 조건이다. |
| `INTERN-03-C01` | analysis | INTERN-E10, INTERN-E11 | InternVideo2 Stage2 6B의 AudioCaps text-to-audio R@1은 zero-shot 37.1, finetuning 55.2 | 10쪽 Table 12의 InternVideo2s2-6B 행 및 AudioCaps 열 | **제외** · 두 retrieval 절차는 이미 별도 실험이다. 실험별 주 섹션과 겹치는 cross-design 산술 비교는 별도의 필수 점수에서 제외한다. |
| `INTERN-03-C02` | analysis | INTERN-E10, INTERN-E11 | 같은 모델·데이터셋의 두 평가 설정이며 점수 차이는 18.1%p | 10쪽 Table 12의 InternVideo2s2-6B 행 및 AudioCaps 열 | **제외** · 두 retrieval 절차는 이미 별도 실험이다. 실험별 주 섹션과 겹치는 cross-design 산술 비교는 별도의 필수 점수에서 제외한다. |
| `INTERN-04-C01` | analysis | INTERN-E14 | VideoChat2-HD-F16의 MVBench 67.2, Perception Test 63.4와 EgoSchema 60.0을 구별 | 11쪽 Table 14의 F16·Gemini 1.5 Pro 행 및 §5.3 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-04-C02` | analysis | INTERN-E14 | EgoSchema에서 Gemini 1.5 Pro 72.2가 더 높아 모든 벤치마크 우위를 주장할 수 없음 | 11쪽 Table 14의 F16·Gemini 1.5 Pro 행 및 §5.3 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-05-C01` | settings | INTERN-E01, INTERN-E03, INTERN-E05, INTERN-E06 | Stage 1: A100 256개, 18일 | 6쪽 §5 첫 단락의 단계별 compute | **제외** · 대규모 사전학습의 GPU 개수와 경과 일수는 구현 환경이다. 이 다운스트림 비교의 핵심 처리나 평가 설정과는 별개다. |
| `INTERN-05-C02` | settings | INTERN-E02, INTERN-E03, INTERN-E04, INTERN-E07, INTERN-E08, INTERN-E09, INTERN-E10, INTERN-E11, INTERN-E12, INTERN-E13 | Stage 2: A100 256개, 14일 | 6쪽 §5 첫 단락의 단계별 compute | **제외** · 대규모 사전학습의 GPU 개수와 경과 일수는 구현 환경이다. 이 다운스트림 비교의 핵심 처리나 평가 설정과는 별개다. |
| `INTERN-05-C03` | settings | INTERN-E14 | Stage 3: A100 64개, 3일 | 6쪽 §5 첫 단락의 단계별 compute | **제외** · 대규모 사전학습의 GPU 개수와 경과 일수는 구현 환경이다. 이 다운스트림 비교의 핵심 처리나 평가 설정과는 별개다. |
| `INTERN-06-C01` | settings | INTERN-E07, INTERN-E08 | 영상당 프레임 8개를 균일 샘플링 | 9쪽 Tables 9–10의 검색 방향 · 10쪽 §5.2 영상 검색 평가 문단 | **제외** · 각 retrieval 실험의 설정에 샘플링·방향이 이미 있다. 주 지표 자체는 결과의 조건이다. |
| `INTERN-06-C02` | settings | INTERN-E07, INTERN-E08 | text-to-video 및 video-to-text 양방향 R@1을 본문 표에서 보고 | 9쪽 Tables 9–10의 검색 방향 · 10쪽 §5.2 영상 검색 평가 문단 | **제외** · 각 retrieval 실험의 설정에 샘플링·방향이 이미 있다. 주 지표 자체는 결과의 조건이다. |
| `INTERN-07-C01` | settings | INTERN-E16 | 프레임 8개, 프레임당 224×224 입력 | 11쪽 Table 16 캡션 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-07-C02` | settings | INTERN-E16 | Table 16의 finetuned action recognition ablation 조건으로 한정 | 11쪽 Table 16 캡션 | **병합** → `INTERN-07-C01` · ablation에 사용된 입력 프레임·해상도를 같은 설정의 적용 범위에 넣는다. |
| `INTERN-L01-C01` | claim_link | INTERN-E14 | VideoChat2에 InternVideo2 encoder를 사용하는 결과를 전이 가능한 영상 표현의 유용성과 연결 | 11쪽 §5.3, Table 14 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-L01-C02` | claim_link | INTERN-E14 | MVBench·Perception Test의 강점과 EgoSchema에서 Gemini 1.5 Pro보다 낮은 결과를 함께 보존 | 11쪽 §5.3, Table 14 | **병합** → `INTERN-L01-C03` · 벤치마크별 숫자는 결과로 매기고, 선택된 작업에서만 성능을 뒷받침한다는 범위를 역할로 매긴다. |
| `INTERN-L01-C03` | claim_link | INTERN-E14 | 결과만으로 encoder 외 모든 요소를 통제한 인과 효과 또는 world-model 능력 전체를 입증했다고 쓰지 않음 | 11쪽 §5.3, Table 14 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-01-S-C01` | settings | INTERN-E01 | Stage1, end-to-end fine-tuning, 해당 6B 비교는 224 해상도. | 7쪽 §5.1.1, Table 2 · 11쪽 Table 15의 Action Recognition 집계 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-01-L-C01` | claim_link | INTERN-E01 | video representation의 downstream 성능을 검증하나 프레임 증가가 모든 task에 유리하지 않음. | 7쪽 §5.1.1, Table 2 · 11쪽 Table 15의 Action Recognition 집계 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-02-R-C01` | analysis | INTERN-E02 | 6B K400 88.8, SSv2 67.7; SSv2 V-JEPA 72.2보다 낮음. | 7쪽 §5.1.1, Table 3 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-02-S-C01` | settings | INTERN-E02 | backbone frozen, 추가 attention pooling head 학습. | 7쪽 §5.1.1, Table 3 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-02-L-C01` | claim_link | INTERN-E02 | 표현의 전이성을 검증하되 전체 fine-tuning 결과와 같은 절차로 비교하지 않음. | 7쪽 §5.1.1, Table 3 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-03-R-C01` | analysis | INTERN-E03 | 6B Stage1→2: K400 82.0→84.2, SSv2 47.8→56.7. | 8쪽 Table 4 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-03-S-C01` | settings | INTERN-E03 | 16×224 입력, backbone frozen, linear head. | 8쪽 Table 4 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-03-L-C01` | claim_link | INTERN-E03 | Stage2 정렬 후에도 행동 정보가 전이됨을 검사. | 8쪽 Table 4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-04-R-C01` | analysis | INTERN-E04 | K400 6B 72.7 < 1B 73.1; 모든 규모 증가가 이득은 아님. | 8쪽 Tables 5–6 · 11쪽 Table 15의 Zero-shot Action Recognition 집계 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-04-S-C01` | settings | INTERN-E04 | Stage2, zero-shot, 8 frames; downstream classification fine-tuning과 구별. | 8쪽 Tables 5–6 · 11쪽 Table 15의 Zero-shot Action Recognition 집계 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-04-L-C01` | claim_link | INTERN-E04 | 언어 정렬 표현의 zero-shot 전이 근거. | 8쪽 Tables 5–6 · 11쪽 Table 15의 Zero-shot Action Recognition 집계 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-05-R-C01` | analysis | INTERN-E05 | 6B mAP은 THUMOS14 72.0, HACS 43.3, ActivityNet 41.2, FineAction 27.7. | 8쪽 §5.1.2 · 9쪽 Table 7 | **재작성** · 선택한 데이터셋을 묻는 근거를 명시한다. 단순히 모든 숫자 대신 필요한 대조와 핵심 예외를 고른다. |
| `INTERN-FULL-05-S-C01` | settings | INTERN-E05 | ActionFormer downstream head; feature-layer 선택은 Table 23 별도 ablation과 연결. | 8쪽 §5.1.2 · 9쪽 Table 7 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-05-L-C01` | claim_link | INTERN-E05 | clip-level 표현의 시간 위치 검출 전이를 검증. | 8쪽 §5.1.2 · 9쪽 Table 7 | **재작성** · 비교 모델·지표와 결과의 의미를 연결하도록 최소 요건을 특정한다. 단순히 적용 또는 전이를 검증했다고 쓰면 부족하다. |
| `INTERN-FULL-06-R-C01` | analysis | INTERN-E06 | 6B AP 64.2 vs InternViT 63.4, Swin 60.3. | 9쪽 §5.1.2, Table 8 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-06-S-C01` | settings | INTERN-E06 | Mask2Former + ViT adapter, YouTube-VIS 2019. | 9쪽 §5.1.2, Table 8 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-06-L-C01` | claim_link | INTERN-E06 | 다른 dense prediction task로 표현이 전이되는 근거. | 9쪽 §5.1.2, Table 8 | **재작성** · 비교 모델·지표와 결과의 의미를 연결하도록 최소 요건을 특정한다. 단순히 적용 또는 전이를 검증했다고 쓰면 부족하다. |
| `INTERN-FULL-07-R-C01` | analysis | INTERN-E07 | 6B MSRVTT R@1 T2V 55.9, V2T 53.7. 방향과 zero-shot 조건을 구별. | 9쪽 §5.2.1, Table 9 · 11쪽 Table 15 Retrieval 집계 · 26쪽 Appendix C.2, Table 24 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-07-S-C01` | settings | INTERN-E07 | 주 비교 8 frames uniform sampling, R@1 양방향; Table 24의 4/8 frames와 R@5/10은 추가 조건/지표. | 9쪽 §5.2.1, Table 9 · 11쪽 Table 15 Retrieval 집계 · 26쪽 Appendix C.2, Table 24 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-07-L-C01` | claim_link | INTERN-E07 | video-text alignment의 retrieval 전이 목적을 검증. | 9쪽 §5.2.1, Table 9 · 11쪽 Table 15 Retrieval 집계 · 26쪽 Appendix C.2, Table 24 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-08-R-C01` | analysis | INTERN-E08 | 6B MSRVTT R@1 T2V 62.8, V2T 60.2. | 9쪽 §5.2.1, Table 10 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-08-S-C01` | settings | INTERN-E08 | 8 frames uniform sampling, R@1; dataset별 fine-tuning. | 9쪽 §5.2.1, Table 10 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-08-L-C01` | claim_link | INTERN-E08 | 정렬 표현을 task에 적응시켰을 때의 성능 근거. | 9쪽 §5.2.1, Table 10 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-09-R-C01` | analysis | INTERN-E09 | Charades-STA R1@0.5는 1B 68.36, 6B 70.03. | 10쪽 §5.2.2, Table 11 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-09-S-C01` | settings | INTERN-E09 | CG-DETR, QVHighlights와 Charades-STA; metric/threshold 보존. | 10쪽 §5.2.2, Table 11 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-09-L-C01` | claim_link | INTERN-E09 | video-language 표현의 시간 구간 정렬 활용성을 검증. | 10쪽 §5.2.2, Table 11 | **재작성** · 비교 모델·지표와 결과의 의미를 연결하도록 최소 요건을 특정한다. 단순히 적용 또는 전이를 검증했다고 쓰면 부족하다. |
| `INTERN-FULL-10-R-C01` | analysis | INTERN-E10 | AudioCaps 37.1, Clotho v1/v2 17.4 R@1. | 10쪽 §5.2.3, Table 12 | **재작성** · 선택한 데이터셋을 묻는 근거를 명시한다. 단순히 모든 숫자 대신 필요한 대조와 핵심 예외를 고른다. |
| `INTERN-FULL-10-S-C01` | settings | INTERN-E10 | zero-shot 영역과 fine-tuning 영역을 구별. | 10쪽 §5.2.3, Table 12 | **재작성** · 문제에 답하는 평가 조건을 보존하고 단순히 다른 실험과 다르다는 설명 이상의 설정을 명시한다. |
| `INTERN-FULL-10-L-C01` | claim_link | INTERN-E10 | audio까지 포함한 multimodal 정렬의 전이성 근거. | 10쪽 §5.2.3, Table 12 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-11-R-C01` | analysis | INTERN-E11 | AudioCaps 55.2, Clotho v1 25.3, v2 27.2. | 10쪽 §5.2.3, Table 12 | **재작성** · 선택한 데이터셋을 묻는 근거를 명시한다. 단순히 모든 숫자 대신 필요한 대조와 핵심 예외를 고른다. |
| `INTERN-FULL-11-S-C01` | settings | INTERN-E11 | fine-tuning 결과이며 zero-shot 37.1과 조건을 구별. | 10쪽 §5.2.3, Table 12 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-11-L-C01` | claim_link | INTERN-E11 | audio retrieval에 적응했을 때 얻는 성능 근거. | 10쪽 §5.2.3, Table 12 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-12-R-C01` | analysis | INTERN-E12 | Clotho-AQA 30.14, AMAVQA 80.51. | 10쪽 Table 13(a), §5.2.3 | **재작성** · 선택한 데이터셋을 묻는 근거를 명시한다. 단순히 모든 숫자 대신 필요한 대조와 핵심 예외를 고른다. |
| `INTERN-FULL-12-S-C01` | settings | INTERN-E12 | fine-tuned audio QA이며 Table 14의 Stage3 video LLM QA와 구별. | 10쪽 Table 13(a), §5.2.3 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-12-L-C01` | claim_link | INTERN-E12 | audio representation의 QA 활용을 검증. | 10쪽 Table 13(a), §5.2.3 | **재작성** · 비교 모델·지표와 결과의 의미를 연결하도록 최소 요건을 특정한다. 단순히 적용 또는 전이를 검증했다고 쓰면 부족하다. |
| `INTERN-FULL-13-R-C01` | analysis | INTERN-E13 | InternVideo2 98.6 vs BEATs 98.1. | 10쪽 Table 13(b) | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-13-S-C01` | settings | INTERN-E13 | ESC-50, fine-tuning, accuracy. | 10쪽 Table 13(b) | **재작성** · 문제에 답하는 평가 조건을 보존하고 단순히 다른 실험과 다르다는 설명 이상의 설정을 명시한다. |
| `INTERN-FULL-13-L-C01` | claim_link | INTERN-E13 | audio 표현의 분류 전이 근거. | 10쪽 Table 13(b) | **재작성** · 비교 모델·지표와 결과의 의미를 연결하도록 최소 요건을 특정한다. 단순히 적용 또는 전이를 검증했다고 쓰면 부족하다. |
| `INTERN-FULL-14-S-C01` | settings | INTERN-E14 | Stage3 VideoChat2; F16 condition을 보존. | 11쪽 §5.3, Table 14 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-15-R-C01` | analysis | INTERN-E15 | 반복 동작 counting 사례에서 InternVideo2는 3회, Gemini는 6회로 답함. 선택 사례만으로 성공률을 계산하지 않음. | 12쪽 Figs. 4–5 · 13쪽 Figs. 6–7 · 14쪽 Figs. 8–9 | **재작성** · 정성 예시를 독립 설계로 볼 근거와 선정 방식부터 확인한다. 설계가 불충분하면 전체 발견 목록에서 결정이 필요하다. |
| `INTERN-FULL-15-S-C01` | settings | INTERN-E15 | 논문에 제시된 동일 영상·질문·모델 답변을 비교. benchmark 전체 표본과 동일시하지 않음. | 12쪽 Figs. 4–5 · 13쪽 Figs. 6–7 · 14쪽 Figs. 8–9 | **재작성** · 문제에 답하는 평가 조건을 보존하고 단순히 다른 실험과 다르다는 설명 이상의 설정을 명시한다. |
| `INTERN-FULL-15-L-C01` | claim_link | INTERN-E15 | counting, 동작/사건/공간 이해의 능력과 실패를 정성적으로 보이는 목적. | 12쪽 Figs. 4–5 · 13쪽 Figs. 6–7 · 14쪽 Figs. 8–9 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-16-R-C01` | analysis | INTERN-E16 | 1B에서 VideoMAE teacher 추가 시 SSv2 76.5→77.1, K400 91.4→91.3. | 11쪽 Table 16 · 12쪽 §5.4.2 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-16-L-C01` | claim_link | INTERN-E16 | 다중 teacher의 complementary knowledge 설계 근거이나 모든 task 개선은 아님. | 11쪽 Table 16 · 12쪽 §5.4.2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-17-R-C01` | analysis | INTERN-E17 | 24.7→audio-text 24.0, audio-video-text 27.8, speech 추가 25.7. | 13쪽 §5.4.3 Encoder Alignment · 15쪽 Table 17 | **재작성** · 표의 조건·지표 순서를 값에 연결한다. modality 추가 중 역효과가 있는 비교를 반드시 포함한다. |
| `INTERN-FULL-17-S-C01` | settings | INTERN-E17 | ViT-B/BERT-B ablation; 6B 주 모델 수치를 섞지 않음. | 13쪽 §5.4.3 Encoder Alignment · 15쪽 Table 17 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-17-S-C02` | settings | INTERN-E17 | Table 17–18 Stage2 ablation 입력은 8×224×224. | 13쪽 §5.4.3 Encoder Alignment · 15쪽 Table 17 | **병합** → `INTERN-FULL-17-S-C01` · 프레임 수와 해상도를 같은 ViT-B/BERT-B ablation 조건에 붙인다. |
| `INTERN-FULL-17-L-C01` | claim_link | INTERN-E17 | alignment 구성 효과와 일부 modality 추가의 역효과를 검토. | 13쪽 §5.4.3 Encoder Alignment · 15쪽 Table 17 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-18-R-C01` | analysis | INTERN-E18 | video 24.7, fused VAS 27.1, AutoShot 34.8 R@1. | 13쪽 §5.4.3 Caption Fusion · 15쪽 Table 18 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-18-S-C01` | settings | INTERN-E18 | ViT-B/BERT-B ablation, row별 caption fusion/segmentation 조건 보존. | 13쪽 §5.4.3 Caption Fusion · 15쪽 Table 18 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-18-S-C02` | settings | INTERN-E18 | Table 17–18 Stage2 ablation 입력은 8×224×224. | 13쪽 §5.4.3 Caption Fusion · 15쪽 Table 18 | **병합** → `INTERN-FULL-18-S-C01` · 같은 ablation 입력 규격은 설정의 적용 범위에 적는다. 이미 확인한 공통 설정의 반복은 피한다. |
| `INTERN-FULL-18-L-C01` | claim_link | INTERN-E18 | 풍부한 caption 및 의미적 segment 구성의 training signal 근거. | 13쪽 §5.4.3 Caption Fusion · 15쪽 Table 18 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-19-R-C01` | analysis | INTERN-E19 | with:59.9/79.0/52.9, without:60.4/78.6/55.8. NextQA만 방향이 다름. | 14쪽 §5.4.4 · 15쪽 Table 19 | **재작성** · 표의 조건·지표 순서를 값에 연결한다. modality 추가 중 역효과가 있는 비교를 반드시 포함한다. |
| `INTERN-FULL-19-S-C01` | settings | INTERN-E19 | NextQA는 instruction training에 포함되었다는 조건을 보존. | 14쪽 §5.4.4 · 15쪽 Table 19 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-19-L-C01` | claim_link | INTERN-E19 | instruction conditioning의 일반화 한계를 보이는 설계 선택 근거. | 14쪽 §5.4.4 · 15쪽 Table 19 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-20-R-C01` | analysis | INTERN-E20 | 6B THUMOS14는 last-1 70.3, last-6 72.0. | 25쪽 Appendix C.1 · 26쪽 Table 23 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-20-S-C01` | settings | INTERN-E20 | backbone feature layer를 조작; downstream은 ActionFormer. | 25쪽 Appendix C.1 · 26쪽 Table 23 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-20-L-C01` | claim_link | INTERN-E20 | 주 localization에서 feature layer를 선택하는 근거. | 25쪽 Appendix C.1 · 26쪽 Table 23 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `INTERN-FULL-21-R-C01` | analysis | INTERN-E21 | Table 25의 MSRVTT 94.4, LSMDC 76.9; LSMDC는 InternVideo 77.3보다 낮음. | 26쪽 Table 25 · 27쪽 Appendix C.3 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `INTERN-FULL-21-R-C02` | analysis | INTERN-E21 | C.3 본문은 VATEX라고 쓰지만 Table 25 열은 LSMDC. 충돌을 보존하고 임의로 동일시하지 않음. | 26쪽 Table 25 · 27쪽 Appendix C.3 | **재작성** · QA 데이터셋 혼동이 점수 해석을 바꾼다. 표·본문 충돌 각각의 위치와 명칭을 기록한다. |
| `INTERN-FULL-21-S-C01` | settings | INTERN-E21 | Stage2 alignment 방식; Stage3 video LLM과 분리. | 26쪽 Table 25 · 27쪽 Appendix C.3 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-21-L-C01` | claim_link | INTERN-E21 | 정렬 기반 표현이 multiple-choice QA로 전이되는 범위를 검토. | 26쪽 Table 25 · 27쪽 Appendix C.3 | **재작성** · 비교 모델·지표와 결과의 의미를 연결하도록 최소 요건을 특정한다. 단순히 적용 또는 전이를 검증했다고 쓰면 부족하다. |
| `INTERN-FULL-22-R-C01` | analysis | INTERN-E22 | 6B overall 40.1. 단일 clip QA와 동일 평가로 합치지 않음. | 27쪽 Appendix C.4, Table 26 | **재작성** · 고득점 행의 의미와 평가 지표를 명시하고 별도 실험 경계 설명을 설정과 분리한다. |
| `INTERN-FULL-22-S-C01` | settings | INTERN-E22 | MoVQA의 multi-scene/full-scene 조건을 보존. | 27쪽 Appendix C.4, Table 26 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `INTERN-FULL-22-L-C01` | claim_link | INTERN-E22 | 길고 복잡한 영화 장면 이해로의 적용 범위를 검사. | 27쪽 Appendix C.4, Table 26 | **재작성** · 비교 모델·지표와 결과의 의미를 연결하도록 최소 요건을 특정한다. 단순히 적용 또는 전이를 검증했다고 쓰면 부족하다. |

<a id="marl"></a>
## V-GEPF

[원래 문항](marl/evaluation_draft.jsonl) · [실험 목록](marl/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `MARL-02-C01` | analysis | MARL-E01 | Easy에서는 HAPPO·MAPPO·MAPPO-xT가 수렴 속도에서 앞선다고 본문이 설명하나, 최종 승률은 V-GEPF가 더 높음 | 6쪽 §5.2와 Figure 3(a),(b) | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `MARL-02-C02` | analysis | MARL-E01 | Hard에서는 MAPPO·MAPPO-xT·HAPPO가 약 1,500만 스텝에서 정체하며 V-GEPF가 최종 승률에서 더 높다고 보고 | 6쪽 §5.2와 Figure 3(a),(b) | **병합** → `MARL-02-C01` · easy/hard에서 수렴과 최종 승률의 차이를 조건별 문구로 둔다. 특정 학습 스텝은 결론에 필요한 경우만 요구한다. |
| `MARL-03-C01` | analysis | MARL-E02 | Figure 4(b)의 adaptive V-GEPF와 Figure 7의 고정 지시별 정책을 비교. Figure 4(a)는 MAPPO이므로 adaptive 유무 비교의 고정 지시 조건으로 쓰지 않음 | 6쪽 §5.4, Figure 4(b) adaptive V-GEPF · 7쪽 Figure 7 고정 지시별 정책과 §5.4 결론 | **병합** → `MARL-03-C02` · 대조 그림을 근거 위치에 표시하고 별도의 그림 번호 암기 점수로 세지 않는다. |
| `MARL-03-C02` | analysis | MARL-E02 | 저자는 적응 선택을 사용한 정책 스타일이 더 균형적이라고 해석 | 6쪽 §5.4, Figure 4(b) adaptive V-GEPF · 7쪽 Figure 7 고정 지시별 정책과 §5.4 결론 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `MARL-03-C03` | analysis | MARL-E02 | 레이더 차트의 정책 특성 비교이며 이 비교만으로 최종 승률이 얼마나 달라졌는지 수치로 주장하지 않음 | 6쪽 §5.4, Figure 4(b) adaptive V-GEPF · 7쪽 Figure 7 고정 지시별 정책과 §5.4 결론 | **병합** → `MARL-L01-C03` · 정책 특성의 관찰을 승률에 대한 인과 설명으로 확대하지 않는 동일 제약이다. |
| `MARL-04-C01` | settings | MARL-E01 | 32 workers | 5쪽 §5.1 parallel sampling과 종료 조건 · 17쪽 Table 1, Rollout length | **병합** → `MARL-04-C02` · worker 수, step, epochs는 학습 예산을 구성한다. |
| `MARL-04-C02` | settings | MARL-E01 | 본문 기준 worker마다 epoch당 3,000 steps, 총 300 epochs | 5쪽 §5.1 parallel sampling과 종료 조건 · 17쪽 Table 1, Rollout length | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `MARL-04-C03` | settings | MARL-E01 | 본문의 총량은 약 2,800만 steps. Table 1의 rollout length 3001과는 보고 위치별로 구별 | 5쪽 §5.1 parallel sampling과 종료 조건 · 17쪽 Table 1, Rollout length | **재작성** · 직접 보고된 학습 예산과 계산으로 유도할 수 있는 총량을 구분한다. 3000/3001 충돌이 같은 변수인지 원문을 다시 대조한다. |
| `MARL-05-C01` | settings | MARL-E01 | 잠재함수를 평가하는 VLM은 CLIP-RN50 | 5쪽 §5.1 V-GEPF setup | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `MARL-05-C02` | settings | MARL-E01 | 스킬을 선택하는 vLLM은 MiniCPM-Llama3-V2 | 5쪽 §5.1 V-GEPF setup | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `MARL-05-C03` | settings | MARL-E01 | 학습 중 스킬은 50 epochs마다 재선택 | 5쪽 §5.1 V-GEPF setup | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `MARL-06-C01` | settings | MARL-E01 | 기본 V-GEPF ρ=0.5 | 17쪽 Appendix C.2 Table 1의 마지막 두 행 · 17쪽 Appendix C.4의 ρ 스윕 소개 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `MARL-06-C02` | settings | MARL-E01 | MAPPO-xT ρ=0.02 | 17쪽 Appendix C.2 Table 1의 마지막 두 행 · 17쪽 Appendix C.4의 ρ 스윕 소개 | **병합** → `MARL-06-C01` · 방법별 ρ를 적용 범위와 함께 적는다. 기본값과 별도 sweep 구분은 같은 설정의 조건이다. |
| `MARL-06-C03` | settings | MARL-E01 | 부록의 별도 ρ 스윕 값을 기본 비교 설정에 적용하지 않음 | 17쪽 Appendix C.2 Table 1의 마지막 두 행 · 17쪽 Appendix C.4의 ρ 스윕 소개 | **병합** → `MARL-06-C01` · 방법별 ρ를 적용 범위와 함께 적는다. 기본값과 별도 sweep 구분은 같은 설정의 조건이다. |
| `MARL-L01-C01` | claim_link | MARL-E02 | 적응적 skill 선택의 목적은 단일 지시가 만드는 편향된 스타일을 완화해 균형적 정책을 얻는 것 | 6쪽 §5.4 및 Fig. 4(b) · 7쪽 §5.4 결론 및 Fig. 7 | **병합** → `MARL-L01-C02` · 목적만 반복하지 않고 관찰한 근거를 함께 설명했는지 한 번 판정한다. |
| `MARL-L01-C02` | claim_link | MARL-E02 | Fig. 4(b)와 Fig. 7의 정책 특성 비교를 이 목적의 근거로 연결 | 6쪽 §5.4 및 Fig. 4(b) · 7쪽 §5.4 결론 및 Fig. 7 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `MARL-L01-C03` | claim_link | MARL-E02 | 레이더 특성 비교만으로 win-rate의 인과 효과 크기나 사람 상식 전체를 입증했다고 확대하지 않음 | 6쪽 §5.4 및 Fig. 4(b) · 7쪽 §5.4 결론 및 Fig. 7 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `MARL-FULL-01-L-C01` | claim_link | MARL-E01 | 승률과 정책 스타일을 인간 상식에 가까운 협동 정책이라는 목적에 연결. radar·선택 영상만으로 사람 상식 전체의 검증이나 유일한 인과 메커니즘이라고 쓰지 않음. | 5쪽 §5.1 · 6쪽 §5.2–5.3, Figs. 3–5 · 7쪽 §5.5, Fig. 6 · 5쪽 §4.2 목적 · 7쪽 §5.5 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `MARL-FULL-02-S-C01` | settings | MARL-E02 | 고정 지시 조건은 attack/defend/dribble/formation. radar 지표는 승률 곡선과 별도. | 6쪽 §5.4, Fig. 4(b) · 7쪽 Fig. 7 및 §5.4 결론 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `MARL-FULL-03-R-C01` | analysis | MARL-E03 | ρ=1은 goal reward보다 potential reward가 지배하고, 0.1도 0.5보다 최종 승률이 낮다고 보고. | 17쪽 Appendix C.4 Analysis on Coefficient ρ · 18쪽 Fig. 11 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `MARL-FULL-03-S-C01` | settings | MARL-E03 | 스윕은 11v11 hard의 1,0.5,0.1. 기본 비교 선택값은 0.5. | 17쪽 Appendix C.4 Analysis on Coefficient ρ · 18쪽 Fig. 11 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `MARL-FULL-03-L-C01` | claim_link | MARL-E03 | dense potential과 sparse goal reward 균형을 위한 ρ=0.5 선택 근거. 다른 환경에서도 최적이라는 보장은 없음. | 17쪽 Appendix C.4 Analysis on Coefficient ρ · 18쪽 Fig. 11 · 17쪽 C.4 보상 균형 설명 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `MARL-FULL-04-R-C01` | analysis | MARL-E04 | V-GEPF가 easy/hard 모두 MAPPO보다 높은 승률을 보고. 수치 좌표를 추정하지 않음. | 18쪽 C.4 Additional Experiments, Fig. 12 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `MARL-FULL-04-S-C01` | settings | MARL-E04 | 80 workers, rollout 400, 200 epochs, 6.4M steps, ρ=1. 곡선은 같은 random seed 사용. | 18쪽 C.4 Additional Experiments, Fig. 12 | **재작성** · 절차·비교를 바꾸는 파라미터와 같은 seed 사용을 핵심으로 두고 파생 총량은 확인값으로 둔다. |
| `MARL-FULL-04-L-C01` | claim_link | MARL-E04 | 줄어든 탐색공간에서도 방법의 유효성이라는 목적에 연결. 11v11의 ρ=0.5를 여기 적용하거나 다중 seed 통계로 해석하지 않음. | 18쪽 C.4 Additional Experiments, Fig. 12 | **재작성** · 동일한 설명을 맞히는 항목과 달리, 어떤 탐색 조건에서 실제 승률 차이를 관찰했고 그 범위는 어디까지인지 반영한다. |

<a id="novel_inner_life"></a>
## 유럽 소설의 내면 묘사

[원래 문항](novel_inner_life/evaluation_draft.jsonl) · [실험 목록](novel_inner_life/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `LIT-E01-R01-C01` | analysis | LIT-E01 | 언어별로 추세 방향이 달랐으며 초기/후기 비교에서 유의한 차이를 찾지 못했다고 보고한다. 동사 개별 범주도 공통 증가를 뒷받침하지 않는다. | 5쪽 Results · 6쪽 Fig. 1 및 Results | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `LIT-E01-S01-C01` | settings | LIT-E01 | 작품별 내면 동사 비중은 전체 동사 대비다. 언어별 전문가가 6범주 각각에서 빈도가 높은 동사 3개를 고른다. Table 1의 전체 단어 대비 기술 비율과 구분한다. | 4쪽 Data, Table 1 · 5쪽 Methods | **재작성** · 측정 정의와 동사 선정 방식으로 범위를 좁힌다. 기술 통계의 분모 혼동은 그 측정 정의를 판정할 때 사용한다. |
| `LIT-E01-S02-C01` | settings | LIT-E01 | Fig. 1은 2차 다항 추세선이며 초기/후기 분포 검정은 본문 각주 8 기준 1840–1869 대 1890–1919 Mann–Whitney U다. | 5쪽 Methods 및 각주 8 · 6쪽 Fig. 1 | **재작성** · 추세선 시각화와 주 가설의 검정을 한꺼번에 맞히도록 요구하지 않는다. 기간·검정법을 우선한다. |
| `LIT-E01-L01-C01` | claim_link | LIT-E01 | 동사 비중은 내면 묘사를 대신 측정하는 대리 지표다. 공통 증가 가설에 근거를 찾지 못한 결과를 문학사적 inward turn 전체의 반증으로 확대하지 않는다. | 3쪽 Introduction · 6쪽 Discussion · 8쪽 Conclusion | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `LIT-E02-R01-C01` | analysis | LIT-E02 | 정전화·성별 그룹에서 추세 차이는 작고 신뢰구간이 크게 겹쳐 뚜렷한 유의 차이를 보고하지 않았다. | 6쪽 Results 및 각주 9 · 7쪽 Discussion: Canonicity | **재작성** · 비유의 결과와 신뢰구간 중첩의 관계를 원문에서 확인해, 중첩 자체를 검정으로 해석하지 않도록 표현한다. |
| `LIT-E02-S01-C01` | settings | LIT-E02 | 정전화 여부는 재판 횟수 기반 이분 범주이고 성별은 ELTeC의 세 범주 메타데이터를 사용한다. | 6쪽 각주 9 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `LIT-E02-L01-C01` | claim_link | LIT-E02 | 메타데이터로 정의한 하위 그룹을 통해 말뭉치 구성 민감도를 점검하며 유의한 그룹 차이를 입증했다고 확대하지 않는다. | 6쪽 Results · 7쪽 Canonicity | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `LIT-E03-R01-C01` | analysis | LIT-E03 | 확장 프랑스어에서 전체 내면 동사 및 특히 감정 동사 감소가 유의했다. 독일어·포르투갈어에서 장기 추세가 확인되지 않았음을 구별한다. | 4쪽 Table 1 B · 6쪽 Results · 7쪽 Fig. 2 | **재작성** · 프랑스 확장 결과에서 다른 언어 반례로 결론 범위가 달라지는 경우에만 그 비교값을 요구한다. |
| `LIT-E03-S01-C01` | settings | LIT-E03 | 프랑스 확장 말뭉치는 1750–2000년 1,086작품이며 1750–1799와 1950–1999를 Mann–Whitney U로 비교했다. | 4쪽 Table 1 B · 6쪽 각주 10 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `LIT-E03-L01-C01` | claim_link | LIT-E03 | 더 큰 자료와 기간으로 검출 가능성을 확인했고, 프랑스 결과는 가설과 반대 방향이라는 범위를 보존한다. | 6쪽 Results/Discussion · 7쪽 Fig. 2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |

<a id="pixels"></a>
## Pixels or Positions

[원래 문항](pixels/evaluation_draft.jsonl) · [실험 목록](pixels/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `PIXELS-02-C01` | analysis | PIXELS-E01 | tracking은 balanced accuracy 77.8%, macro F1 57.0% | 6쪽 Table 2와 §5.2 | **재작성** · 성능 대조는 유지한다. 비용도 실험 질문에 남길 거라면 원문에서 비용 지표와 비교 조건이 별도로 보고됐는지 확인한다. |
| `PIXELS-02-C02` | analysis | PIXELS-E01 | best video는 60.9%, 50.1% | 6쪽 Table 2와 §5.2 | **병합** → `PIXELS-02-C01` · tracking과 video의 paired 비교로 구성한다. 값 또는 동등한 %p 차이를 허용하고 파생 차이는 별도 채점하지 않는다. |
| `PIXELS-02-C03` | analysis | PIXELS-E01 | 차이는 각각 +16.9%p, +6.9%p이며 이 SoccerNet-GAR 비교에 적용 | 6쪽 Table 2와 §5.2 | **병합** → `PIXELS-02-C01` · tracking과 video의 paired 비교로 구성한다. 값 또는 동등한 %p 차이를 허용하고 파생 차이는 별도 채점하지 않는다. |
| `PIXELS-03-C01` | analysis | PIXELS-E02 | VideoMAE-B 34.6→55.2%로 +20.6%p | 6쪽 Table 3과 Video Backbone Variants 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `PIXELS-03-C02` | analysis | PIXELS-E02 | VideoMAEv2-B 49.3→60.9%로 +11.6%p | 6쪽 Table 3과 Video Backbone Variants 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `PIXELS-03-C03` | analysis | PIXELS-E02 | 최고 balanced accuracy는 finetuned VideoMAEv2-B지만 절대 개선폭은 VideoMAE-B가 큼 | 6쪽 Table 3과 Video Backbone Variants 단락 | **병합** → `PIXELS-03-C02` · 최고 점수와 개선폭이 큰 모델의 차이는 두 backbone 비교에 포함한다. |
| `PIXELS-04-C01` | analysis | PIXELS-E05 | MaxPool이 balanced accuracy 77.8±0.7%로 최고 | 7쪽 Table 6, Temporal Aggregation Ablation | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `PIXELS-04-C02` | analysis | PIXELS-E05 | TCN이 macro F1 58.4±0.6%로 최고. MaxPool F1은 57.0±0.9% | 7쪽 Table 6, Temporal Aggregation Ablation | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `PIXELS-04-C03` | analysis | PIXELS-E05 | 기준은 보고된 평균값의 순위. 통계적 우열로 확대하지 않음 | 7쪽 Table 6, Temporal Aggregation Ablation | **병합** → `PIXELS-04-C02` · 두 집계 지표의 순위는 보고 평균에 한정한다. |
| `PIXELS-05-C01` | settings | PIXELS-E01, PIXELS-E02, PIXELS-E03, PIXELS-E04, PIXELS-E05 | tracking 결과는 5개 random seed의 평균±표준편차 | 6쪽 §5.2 Main Results의 반복 실행 설명 | **병합** → `PIXELS-FULL-01-S-C01` · tracking과 video 반복 수 차이는 모달리티 비교에 한 번 적용한다. |
| `PIXELS-05-C02` | settings | PIXELS-E01, PIXELS-E02, PIXELS-E03, PIXELS-E04, PIXELS-E05 | video 결과는 계산 제약으로 single run | 6쪽 §5.2 Main Results의 반복 실행 설명 | **병합** → `PIXELS-FULL-01-S-C01` · tracking과 video 반복 수 차이는 모달리티 비교에 한 번 적용한다. |
| `PIXELS-06-C01` | settings | PIXELS-E01, PIXELS-E02 | 일반 video fine-tuning LR=1e−4, batch size=16 | 5쪽 §5.1 Training 단락 | **병합** → `PIXELS-FULL-02-S-C01` · 일반 영상과 VideoMAEv2-B의 LR/batch 비교를 한 곳에 두고 적용 실험별 범위를 고친다. |
| `PIXELS-06-C02` | settings | PIXELS-E01, PIXELS-E02 | VideoMAEv2-B fine-tuning LR=5e−5, batch size=8 | 5쪽 §5.1 Training 단락 | **병합** → `PIXELS-FULL-02-S-C01` · 일반 영상과 VideoMAEv2-B의 LR/batch 비교를 한 곳에 두고 적용 실험별 범위를 고친다. |
| `PIXELS-06-C03` | settings | PIXELS-E01, PIXELS-E02 | video에는 AdamW와 weight decay 1e−4를 사용 | 5쪽 §5.1 Training 단락 | **제외** · 공통 옵티마이저와 weight decay는 해당 비교를 구분하는 데 근거가 약하다. 참고 설정으로 보관한다. |
| `PIXELS-L01-C01` | claim_link | PIXELS-E01 | 명시적 선수 공간 관계가 group activity recognition에 유용하다는 해석을 SoccerNet-GAR의 tracking/video 비교 결과에 연결 | 8쪽 §7 Conclusion · 6쪽 §5.2, Table 2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `PIXELS-L01-C02` | claim_link | PIXELS-E01 | balanced accuracy와 macro F1 이득을 제시하되 영상과 tracking의 입력·모델·학습 조건 차이가 있는 비교임을 보존 | 8쪽 §7 Conclusion · 6쪽 §5.2, Table 2 | **병합** → `PIXELS-L01-C03` · 입력·학습 조건 차이는 해석 범위에 둔다. 수치 이득은 결과에서 평가한다. |
| `PIXELS-L01-C03` | claim_link | PIXELS-E01 | 제공된 benchmark와 비교군을 넘어 모든 영상 이해 과제에서 tracking이 우월하거나 모델 크기만이 차이 원인이라고 주장하지 않음 | 8쪽 §7 Conclusion · 6쪽 §5.2, Table 2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `PIXELS-FULL-01-S-C01` | settings | PIXELS-E01 | tracking 5 seeds, video single run; 불확실성 비교 조건이 다름. | 5쪽 §5.1 · 6쪽 Table 2 · 7쪽 Fig. 4 · 8쪽 Fig. 5 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `PIXELS-FULL-02-S-C01` | settings | PIXELS-E02 | 일반 fine-tune batch16 lr1e-4, VideoMAEv2-B는 batch8 lr5e-5. | 5쪽 §5.1 · 6쪽 Table 3 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `PIXELS-FULL-02-L-C01` | claim_link | PIXELS-E02 | video representation adaptation의 효과를 검토하나 optimizer 조건 차이도 보존. | 5쪽 §5.1 · 6쪽 Table 3 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `PIXELS-FULL-03-R-C01` | analysis | PIXELS-E03 | GraphConv 76.3/56.5, GIN 77.8/57.0, GraphSAGE 75.9/56.9. EdgeConv 변동이 큼. | 7쪽 Table 4 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `PIXELS-FULL-03-S-C01` | settings | PIXELS-E03 | 20-layer DeepGCN, residual/LayerNorm, max pooling, positional edges, 5 seeds. | 7쪽 Table 4 | **재작성** · layers·seed 전체 암기보다 고정한 backbone과 이 ablation의 조작을 구분한다. |
| `PIXELS-FULL-03-L-C01` | claim_link | PIXELS-E03 | tracking graph encoder의 선택 근거; 모든 metric에 동일 순위는 아님. | 7쪽 Table 4 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `PIXELS-FULL-04-R-C01` | analysis | PIXELS-E04 | positional 77.8/57.0 vs fully connected 71.4/49.8. | 7쪽 Table 5 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `PIXELS-FULL-04-S-C01` | settings | PIXELS-E04 | GIN + max temporal pooling, 5 seeds; edge radius와 K 값을 각 조건에 대응. | 7쪽 Table 5 | **재작성** · 정답 문장에 radius/K 실값·해당 edge 조건을 명시한다. 다른 실험에서 이미 확인한 공통 seed·backbone은 반복 채점하지 않는다. |
| `PIXELS-FULL-04-L-C01` | claim_link | PIXELS-E04 | 선수 간 공간 구조의 명시적 선택을 지지하는 근거. | 7쪽 Table 5 | **재작성** · 방법 선택의 의미를 실제 관찰과 연결한다. 막연히 선택 근거라고만 쓰는 답은 충족시키지 않는다. |
| `PIXELS-FULL-05-S-C01` | settings | PIXELS-E05 | GIN positional graph, 20 layers, 5 seeds, 관측 window 4.5s. | 7쪽 Table 6 · 8쪽 observed window discussion | **재작성** · layers·seed 전체 암기보다 고정한 backbone과 이 ablation의 조작을 구분한다. |
| `PIXELS-FULL-05-L-C01` | claim_link | PIXELS-E05 | 집계 방식 선택과 metric tradeoff를 검토. | 7쪽 Table 6 · 8쪽 observed window discussion | **재작성** · 방법 선택의 의미를 실제 관찰과 연결한다. 막연히 선택 근거라고만 쓰는 답은 충족시키지 않는다. |

<a id="soccerclip"></a>
## Soccer-CLIP

[당시 문항](https://github.com/paul6598/NLP-paper-agent/blob/ed5d164/data/soccerclip/evaluation_draft.jsonl) · [당시 실험 목록](https://github.com/paul6598/NLP-paper-agent/blob/ed5d164/data/soccerclip/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `CLIP-02-C01` | analysis | CLIP-E01 | Soccer-CLIP 75.7%, COMEDIAN 73.1% | 8쪽 Table 1 및 §IV-B 첫 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CLIP-02-C02` | analysis | CLIP-E01 | 지표는 tight Average mAP(t-AmAP), 차이 +2.6%p | 8쪽 Table 1 및 §IV-B 첫 단락 | **병합** → `CLIP-02-C01` · tight mAP 단위를 수치에 함께 둔다. 차이 +2.6%p는 동등 표현으로 인정한다. |
| `CLIP-03-C01` | analysis | CLIP-E02 | Tennis7 분류 정확도 93.8% | 8쪽 Table 2 및 §IV-B Tennis7 단락 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CLIP-03-C02` | analysis | CLIP-E02 | 연속 32프레임 RGB 입력으로 얻은 결과이며 §IV-A의 일반 supervised sparse 30프레임 설정과 구분 | 8쪽 Table 2 및 §IV-B Tennis7 단락 | **재작성** · Tennis7의 32 연속 입력은 결과 지표와 독립 설정으로 옮긴다. 30 sparse를 이 데이터에 적용하면 설정에서 감점한다. |
| `CLIP-04-C01` | settings | CLIP-E01 | 방송 영상 단위로 train 300개, validation 100개, test 100개 | 7쪽 §IV-A.1 DATASET, SoccerNet 단락 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-04-C02` | settings | CLIP-E01 | 주석이 있는 행동 분류는 17개 | 7쪽 §IV-A.1 DATASET, SoccerNet 단락 | **병합** → `CLIP-04-C01` · 분할과 클래스 수는 동일 데이터 구성의 적용 범위다. |
| `CLIP-05-C01` | settings | CLIP-E01 | 시퀀스별 sparse 샘플링 30프레임 | 8쪽 §IV-A.3 TRAINING | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-05-C02` | settings | CLIP-E01 | Adam, 30 epochs | 8쪽 §IV-A.3 TRAINING | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-05-C03` | settings | CLIP-E01 | NVIDIA GeForce RTX 4090 1개 | 8쪽 §IV-A.3 TRAINING | **제외** · GPU 한 장은 하드웨어 참고 정보다. spotting 비교의 조작·평가를 지탱하는 필수 근거로 보기 어렵다. |
| `CLIP-06-C01` | settings | CLIP-E02 | 5경기에서 train 4,592 및 validation 1,142 샘플 | 7쪽 §IV-A.1 DATASET, Tennis7 단락 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-06-C02` | settings | CLIP-E02 | 나머지 4경기에서 test 2,509 샘플 | 7쪽 §IV-A.1 DATASET, Tennis7 단락 | **병합** → `CLIP-06-C01` · 경기 단위 train/validation/test 분리를 같은 데이터 프로토콜로 기록한다. |
| `CLIP-FULL-01-L-C01` | claim_link | CLIP-E01 | soccer-specific visual-language representation의 action spotting 활용 근거. | 7쪽 §IV-A · 8쪽 Table 1 · 9쪽 Fig. 6 | **재작성** · 비교 대상·지표와 결과가 해당 주장을 지지하는지를 명시한다. 일반적인 적용 가능성 문구만으로 점수를 주지 않는다. |
| `CLIP-FULL-02-L-C01` | claim_link | CLIP-E02 | soccer 외 스포츠 task에 대한 제한적 확장성 검증. | 7쪽 §IV-A.1 · 8쪽 Table 2 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CLIP-FULL-03-R-C01` | analysis | CLIP-E03 | LLM refinement+learned prefix+visual prompts 조합을 지지하며 manual prompt만으로 이득이 보장되지 않음. | 5쪽 prompt construction · 8쪽 Table 3 · 10쪽 Table 5 prompt conditions | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CLIP-FULL-03-S-C01` | settings | CLIP-E03 | LLM label refinement는 GPT-4, text prompt learner와 visual prompts 사용 여부를 구별. | 5쪽 prompt construction · 8쪽 Table 3 · 10쪽 Table 5 prompt conditions | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-FULL-03-L-C01` | claim_link | CLIP-E03 | 도메인 언어와 영상의 prompt adaptation 설계 근거. | 5쪽 prompt construction · 8쪽 Table 3 · 10쪽 Table 5 prompt conditions | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CLIP-FULL-04-R-C01` | analysis | CLIP-E04 | no augmentation74.6;조합 사용이 유리하다는 보고. 세부 unreadable cell을 만들어내지 않음. | 8쪽 Table 4 · 9쪽 augmentation discussion · 10쪽 Table 5 augmentation conditions | **재작성** · 증강 결론은 세부 셀을 읽을 수 있는 판본에 맞춰 근거를 고정한다. 읽을 수 없는 값은 요구하지 않는다. |
| `CLIP-FULL-04-S-C01` | settings | CLIP-E04 | CutMix/MixUp/temporal masking 조합 사용 여부를 보존. | 8쪽 Table 4 · 9쪽 augmentation discussion · 10쪽 Table 5 augmentation conditions | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-FULL-04-L-C01` | claim_link | CLIP-E04 | 학습 데이터 변형의 robustness/성능 역할을 검토. | 8쪽 Table 4 · 9쪽 augmentation discussion · 10쪽 Table 5 augmentation conditions | **재작성** · 비교 대상·지표와 결과가 해당 주장을 지지하는지를 명시한다. 일반적인 적용 가능성 문구만으로 점수를 주지 않는다. |
| `CLIP-FULL-05-R-C01` | analysis | CLIP-E05 | 40 frames까지 증가 시 개선하나 효율을 고려해 기본30을 선택. | 9쪽 Fig. 7 | **재작성** · 결과는 프레임별 개선 방향을 채점한다. 계산 효율과 기본 30 선택의 설명은 역할에 둔다. |
| `CLIP-FULL-05-S-C01` | settings | CLIP-E05 | 2fps,10/20/30/40 frames=5/10/15/20s. 이 실험의 consecutive sampling과 기본 sparse training 설명을 구별. | 9쪽 Fig. 7 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-FULL-05-L-C01` | claim_link | CLIP-E05 | temporal context 길이와 비용 사이 선택의 근거. | 9쪽 Fig. 7 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `CLIP-FULL-06-R-C01` | analysis | CLIP-E06 | 본문은 cross-entropy가 가장 우수하다고 보고. 확인하지 못한 cell 수치를 요구하지 않음. | 10쪽 Table 5, loss function discussion | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `CLIP-FULL-06-S-C01` | settings | CLIP-E06 | cross-entropy/focal/balanced binary cross-entropy 비교. | 10쪽 Table 5, loss function discussion | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `CLIP-FULL-06-L-C01` | claim_link | CLIP-E06 | 기본 목적함수 선택 근거. 모든 불균형 데이터에서 CE가 우수하다고 확장하지 않음. | 10쪽 Table 5, loss function discussion | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |

<a id="unisoccer"></a>
## Universal Soccer

[원래 문항](unisoccer/evaluation_draft.jsonl) · [실험 목록](unisoccer/inventory_reference.json)

| ID | 기능 | 적용 실험 | 원래 조건 | 근거 위치 | 판정 및 이유 |
|---|---|---|---|---|---|
| `UNI-02-C01` | analysis | UNI-E01 | MatchVision 82.5%, SigLIP 55.9%, 차이 26.6%p | 6쪽 Table 2, Supervised Classification의 SN-only 행 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `UNI-02-C02` | analysis | UNI-E01 | Supervised Classification 단락의 SN만 체크된 두 행으로 한정 | 6쪽 Table 2, Supervised Classification의 SN-only 행 | **병합** → `UNI-02-C01` · 어떤 표의 어느 조건 비교인지는 정확도 대조의 적용 조건이다. |
| `UNI-03-C01` | analysis | UNI-E03 | Frozen MatchVision의 foul type top-1은 Mean 0.44, Max 0.35로 Mean이 높음 | 7쪽 Table 3의 MatchVision Mean·Max 행 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `UNI-03-C02` | analysis | UNI-E03 | Foul type top-2는 Max 0.70, Mean 0.53으로 Max가 높음 | 7쪽 Table 3의 MatchVision Mean·Max 행 | **병합** → `UNI-03-C01` · 두 지표의 순위가 뒤집히는 focal 비교로 처리한다. top-1과 top-2는 결과에서 명시한다. |
| `UNI-03-C03` | analysis | UNI-E03 | Severity top-1은 Mean 0.58, Max 0.46으로 Mean이 높음 | 7쪽 Table 3의 MatchVision Mean·Max 행 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `UNI-04-C01` | analysis | UNI-E05 | MatchTime+SoccerReplay-1988 조건에서 시각 인코더만 학습한 CIDEr는 45.85, 둘 다 학습한 값은 43.18 | 8쪽 Table 5, MatchTime & SoccerReplay-1988의 V-only와 V+L 행 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `UNI-04-C02` | analysis | UNI-E05 | 두 모듈 공동 학습 행은 ROUGE-L 25.54로 시각 인코더만 학습한 25.35보다 높아, 결론이 지표에 따라 달라짐 | 8쪽 Table 5, MatchTime & SoccerReplay-1988의 V-only와 V+L 행 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `UNI-05-C01` | settings | UNI-E01, UNI-E02 | 1 FPS, 주석 시점 주변 30초 윈도우 | 5쪽 §5.1 Implementation Details 첫 문단 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `UNI-05-C02` | settings | UNI-E01, UNI-E02 | 프레임 해상도 224×224 | 5쪽 §5.1 Implementation Details 첫 문단 | **병합** → `UNI-05-C01` · 프레임 크기·샘플링은 같은 입력 구성이다. |
| `UNI-06-C01` | settings | UNI-E01, UNI-E02, UNI-E03 | 기본은 visual encoder를 고정하고 task-specific head를 학습, 학습률 1e−4로 30 epochs | 6쪽 §5.1 Downstream Tasks 단락 | **재작성** · 동결 및 학습률·epochs의 적용 범위를 과제별로 명시한다. 공동 fine-tuning ablation으로 전파하지 않는다. |
| `UNI-06-C02` | settings | UNI-E01, UNI-E02, UNI-E03 | 배치 크기 이벤트 분류 40, 해설 생성 32, 파울 인식 8 | 6쪽 §5.1 Downstream Tasks 단락 | **재작성** · 각 과제에 맞는 batch 하나만 요구한다. 여러 실험에 타 과제 배치 크기를 함께 요구하지 않는다. |
| `UNI-L01-C01` | claim_link | UNI-E05 | 시각 encoder와 LLM decoder 공동 fine-tuning이 개선에 활용될 수 있다는 설명에 Table 5를 연결 | 8쪽 Table 5 및 §5.3 이어지는 해석 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `UNI-L01-C02` | claim_link | UNI-E05 | MatchTime+SoccerReplay-1988에서 V-only CIDEr 45.85와 V+L 43.18을 보존 | 8쪽 Table 5 및 §5.3 이어지는 해석 | **병합** → `UNI-L01-C03` · 두 metric 값은 결과에서 이미 평가한다. 역할에서는 공동 fine-tuning 이득이 지표별이라는 해석을 평가한다. |
| `UNI-L01-C03` | claim_link | UNI-E05 | 같은 조건 ROUGE-L은 V+L 25.54와 V-only 25.35로 공동 학습의 이득은 지표별이며 항상 최고라는 주장은 지지하지 않음 | 8쪽 Table 5 및 §5.3 이어지는 해석 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `UNI-FULL-01-S-C01` | settings | UNI-E01 | SoccerNet-v2 test 100 matches, 24 classes; 사전학습 후 backbone frozen downstream. | 6쪽 §5.1, Table 2 · 7쪽 §5.2 · 17쪽 Fig. 6 training curves | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `UNI-FULL-01-L-C01` | claim_link | UNI-E01 | soccer-specific representation과 대규모 데이터 활용의 전이 근거. | 6쪽 §5.1, Table 2 · 7쪽 §5.2 · 17쪽 Fig. 6 training curves | **재작성** · 비교 대상·지표와 결과가 해당 주장을 지지하는지를 명시한다. 일반적인 적용 가능성 문구만으로 점수를 주지 않는다. |
| `UNI-FULL-02-R-C01` | analysis | UNI-E02 | hybrid SoccerReplay pretraining의 CIDEr 44.18. 이벤트 정확도와 metric을 혼용하지 않음. | 6쪽 §5.1, Table 2 · 7쪽 §5.2 | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `UNI-FULL-02-S-C01` | settings | UNI-E02 | SoccerNet-Caption test와 정렬한 49 matches; caption metrics. | 6쪽 §5.1, Table 2 · 7쪽 §5.2 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `UNI-FULL-02-L-C01` | claim_link | UNI-E02 | event 정보가 자연어 해설 생성에 쓰이는지 검증. | 6쪽 §5.1, Table 2 · 7쪽 §5.2 | **재작성** · 비교 대상·지표와 결과가 해당 주장을 지지하는지를 명시한다. 일반적인 적용 가능성 문구만으로 점수를 주지 않는다. |
| `UNI-FULL-03-S-C01` | settings | UNI-E03 | MatchVision frozen feature 평가이며 joint-finetuned baselines와 조건 차이를 명시. | 7쪽 Table 3 · 18쪽 Appendix Table 10 | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `UNI-FULL-03-L-C01` | claim_link | UNI-E03 | pretrained feature의 multi-view foul 판정 전이성을 검사. | 7쪽 Table 3 · 18쪽 Appendix Table 10 | **유지** · 해당 실험이 검토하는 주장·목적 또는 결론 해석의 범위를 평가한다. |
| `UNI-FULL-04-R-C01` | analysis | UNI-E04 | top-1: supervised 62.67→68.03, contrastive 46.97→57.41, hybrid 56.86→63.59. | 7쪽 Table 4 · 8쪽 Fig. 4 event classification examples | **유지** · 이 설계 질문에 답하는 관찰·비교이거나, 결론을 바꾸는 예외를 보존한다. |
| `UNI-FULL-04-S-C01` | settings | UNI-E04 | SoccerReplay test 300 matches. 주 Table 2의 SoccerNet test와 구별. | 7쪽 Table 4 · 8쪽 Fig. 4 event classification examples | **유지** · 해당 설계의 재실행이나 공정한 비교에 필요한 데이터·처치·평가 절차다. |
| `UNI-FULL-04-L-C01` | claim_link | UNI-E04 | 새 데이터 및 학습 방식 선택을 검토하는 근거. | 7쪽 Table 4 · 8쪽 Fig. 4 event classification examples · 8쪽 Fig. 4 event examples · 18쪽 Fig. 7 event examples | **재작성** · 비교 대상·지표와 결과가 해당 주장을 지지하는지를 명시한다. 일반적인 적용 가능성 문구만으로 점수를 주지 않는다. |
| `UNI-FULL-05-S-C01` | settings | UNI-E05 | LLM LoRA rank16, original weights frozen, 32 queries. visual/LLM 학습 여부는 해당 행에 따라 다름. | 8쪽 §5.3, Table 5 · 17쪽 commentary setup · 19쪽 Fig. 8 · 20쪽 Fig. 9 · 8쪽 Fig. 4 commentary examples · 18쪽 Fig. 7 commentary examples | **재작성** · 이 ablation에서 실제 바꾼 학습 모듈과 공통 설정을 구분한다. rank/queries가 결과 비교를 정의하는지 확인한다. |
