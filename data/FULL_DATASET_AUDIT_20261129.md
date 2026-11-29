# 전체 평가데이터 전수검토 및 보완

2026-11-29. HLAS/CALM에 적용한 “PDF 전체 → 전체 실험 발견 → 각 실험의 결과·논문 내 역할·재현 설정 평가”를 다른 8편에 적용했다. 기존 isolated check는 보존하되 전체 목록에 연결했다. 아래 개수는 명시한 경계 정책에 따른 assistant 초안이며 사람 합의 정답은 아니다.

## 현재 상태

| 논문 | 실험 | 체크 | 세부 criterion | 원문 파일 연결 |
|---|---:|---:|---:|---|
| Spatial Audio QA | 2 | 11 | 20 | 확인 |
| V-GEPF | 4 | 14 | 25 | 확인 |
| Domain Adaptation of VLM | 9 | 29 | 40 | 확인 |
| InternVideo2 | 22 | 69 | 82 | 확인 |
| Universal Soccer | 5 | 17 | 25 | 확인 |
| Soccer-CLIP | 6 | 19 | 25 | 웹 원문 검토 / 로컬 PDF 대기 |
| Pixels or Positions | 5 | 17 | 28 | 확인 |
| Player-aware EPV | 11 | 35 | 45 | 확인 |
| HLAS | 3 | 13 | 30 | 확인 |
| CALM | 8 | 26 | 52 | 확인 |

총 10편, 75개 실험, 250 checks, 372 criteria. 이는 75개 독립 논문이나 250개 독립 시험 사례가 아니다. 기본 실행/평가 단위는 논문이며 실험과 criteria는 그 안에 종속된다. 결과·설정 기준은 주요 요건 표본이므로 전체 사실의 precision/recall을 나타내지 않는다.

## 이번에 바뀐 평가 구조

- `inventory_reference.json`: 본문과 부록에서 실험을 열거하고 질문·조건·대상·절차·출처·경계 이유를 기록.
- `evaluation_draft.jsonl`: 모든 실험에 analysis / claim_link / settings를 연결. 원문에 보고된 설정을 선별하며 임의의 미보고 목록을 요구하지 않음.
- `coverage_audit.json`: 표·그림·절의 포함, 기존 실험에 병합, 독립 실험에서 제외한 이유와 문항 연결을 기록.
- 기존 v1과 이번 작업 직전 v2는 archive에 보존. 원문 7편을 각 data/<paper>/paper.pdf에 복사하고 SHA256 대조.
- HLAS/CALM의 reference 및 기존 pilot alignment/metrics는 변경하지 않음.

## 논문별 결정

### Spatial Audio QA

[전체 목록](audio/inventory_reference.json) · [세 기능 기준](audio/evaluation_draft.jsonl) · [출처별 검토](audio/coverage_audit.json)

- Table 1의 사람 품질 평가는 단순 데이터 통계가 아니라 별도 실증 평가로 포함했다.
- Tables 3–10의 정확도·rationale·조건별 결과 및 지연시간은 masking×thinking 비교에 연결했다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| AUDIO-E01 | 음원 마스킹과 Thinking이 공간음향 QA 결과에 어떤 영향을 주는가? | p.6 §5–6; p.7 Tables 3–5 및 latency; p.8 Table 6; p.16 Tables 7–8; p.17 Tables 9–10; p.21 Table 10 계속 |
| AUDIO-E02 | 합성 Spatial AQA 데이터의 품질은 사람이 보기에 어떠한가? | p.4 §3.1.3, Table 1 |

### V-GEPF

[전체 목록](marl/inventory_reference.json) · [세 기능 기준](marl/evaluation_draft.jsonl) · [출처별 검토](marl/coverage_audit.json)

- 보상계수 스윕과 counterattack 모두 Appendix C.4에 있다. 과거 C.5 표기는 정정했다.
- 고정 지시 Fig.7의 비교 대상은 adaptive Fig.4(b)이며 Fig.4(a)가 아니다.
- Counterattack의 ρ=1과 주 비교의 ρ=0.5를 구별했다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| MARL-E01 | 11v11에서 V-GEPF는 다른 MARL 방법보다 어떤 정책과 승률을 얻는가? | p.5 §5.1; p.6 §5.2–5.3, Figs. 3–5; p.7 §5.5, Fig. 6 |
| MARL-E02 | 적응적 skill 선택과 고정 instruction의 정책 스타일은 어떻게 다른가? | p.6 §5.4, Fig. 4(b); p.7 Fig. 7 및 §5.4 결론 |
| MARL-E03 | 보상계수 ρ 선택은 승률에 어떤 영향을 주는가? | p.17 Appendix C.4 Analysis on Coefficient ρ; p.18 Fig. 11 |
| MARL-E04 | 더 적은 agent를 제어하는 counterattack에서도 V-GEPF가 효과적인가? | p.18 C.4 Additional Experiments, Fig. 12 |

### Domain Adaptation of VLM

[전체 목록](adapt/inventory_reference.json) · [세 기능 기준](adapt/evaluation_draft.jsonl) · [출처별 검토](adapt/coverage_audit.json)

- Projector, rank, 이미지 포함, AC 학습 단계 ablation 및 2초 학습/5초 평가를 추가했다.
- 20K AC 정확도는 p.6 본문 57.8%, Table7/Fig4 63.5%로 충돌한다. 어느 한쪽을 임의로 삭제하지 않았다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| ADAPT-E01 | 축구 적응이 caption 품질을 어떻게 바꾸는가? | p.4 §5.1 Task 1; p.5 §5.2; p.6 Table 1; p.17 Table 6 |
| ADAPT-E02 | 적응 모델은 soccer VQA를 잘 수행하는가? | p.5 §5.1 Task 2; p.6 Fig. 2; p.7 Table 2, Fig. 3; p.21 Figs. 11–12 |
| ADAPT-E03 | 추가 task fine-tuning으로 action classification이 개선되는가? | p.5 Task 3; p.6 §5.2; p.8 Fig. 4; p.17 Table 7 |
| ADAPT-E04 | VQA에서 CA/IT의 적용 단계 조합은 어떤 영향을 주는가? | p.7 Table 3, Multi-Stage Training Process |
| ADAPT-E05 | projector까지 학습시키면 어떻게 달라지는가? | p.6 Training the Projector or Not; p.18 Appendix 4.1, Tables 8–9 |
| ADAPT-E06 | LoRA rank 32와 64의 영향은 무엇인가? | p.19 Appendix 4.2, Tables 10–11 |
| ADAPT-E07 | CA에 이미지 데이터를 넣는 방식이 어떤 영향을 주는가? | p.20 Appendix 4.3, Tables 12–13 |
| ADAPT-E08 | action classification에서 다단계 학습이 필요한가? | p.7 Multi-Stage Training Process; p.20 Appendix 4.4, Table 14 |
| ADAPT-E09 | 2초로 학습한 모델은 5초 영상에도 적용되는가? | p.7 Extension to longer duration clips |

### InternVideo2

[전체 목록](intern/inventory_reference.json) · [세 기능 기준](intern/evaluation_draft.jsonl) · [출처별 검토](intern/coverage_audit.json)

- Fine-tuning, attentive/linear probing, zero-shot, Stage2 matching QA, Stage3 LLM QA의 절차를 분리했다.
- Stage2/3 ablation, feature layer ablation과 MoVQA를 추가했다.
- Table15는 기존 평가의 집계, Table24는 zero-shot retrieval의 추가 지표/조건으로 연결했다.
- Table25의 데이터셋은 LSMDC지만 C.3 본문은 VATEX로 표기한다. 출처 충돌을 기록했다.
- 현재 default max_experiments=12는 22개 실험 초안보다 작다. 초과 시 코드가 중단하므로 실행 전 공통 예산 검토가 필요하다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| INTERN-E01 | fine-tuning 후 행동 인식 성능은 어떠한가? | p.7 §5.1.1, Table 2; p.11 Table 15의 Action Recognition 집계 |
| INTERN-E02 | frozen backbone의 attentive probing 성능은? | p.7 §5.1.1, Table 3 |
| INTERN-E03 | linear probing에서 Stage2 표현의 변화는? | p.8 Table 4 |
| INTERN-E04 | zero-shot 행동 분류는 얼마나 일반화되는가? | p.8 Tables 5–6; p.11 Table 15의 Zero-shot Action Recognition 집계 |
| INTERN-E05 | temporal action localization 성능은? | p.8 §5.1.2; p.9 Table 7 |
| INTERN-E06 | video instance segmentation으로 전이되는가? | p.9 §5.1.2, Table 8 |
| INTERN-E07 | zero-shot text-video retrieval 성능은? | p.9 §5.2.1, Table 9; p.11 Table 15 Retrieval 집계; p.26 Appendix C.2, Table 24 |
| INTERN-E08 | retrieval fine-tuning 후 성능은? | p.9 §5.2.1, Table 10 |
| INTERN-E09 | 자연어 temporal grounding/highlight는 가능한가? | p.10 §5.2.2, Table 11 |
| INTERN-E10 | zero-shot text-audio retrieval 성능은? | p.10 §5.2.3, Table 12 |
| INTERN-E11 | fine-tuned text-audio retrieval 성능은? | p.10 §5.2.3, Table 12 |
| INTERN-E12 | audio question answering 성능은? | p.10 Table 13(a), §5.2.3 |
| INTERN-E13 | audio classification 성능은? | p.10 Table 13(b) |
| INTERN-E14 | VideoChat2 기반 video LLM의 benchmark QA 성능은? | p.11 §5.3, Table 14 |
| INTERN-E15 | 선택한 video-language 사례에서 응답은 어떻게 다른가? | p.12 Figs. 4–5; p.13 Figs. 6–7; p.14 Figs. 8–9 |
| INTERN-E16 | Stage1 teacher/data/model 규모 선택의 영향은? | p.11 Table 16; p.12 §5.4.2 |
| INTERN-E17 | Stage2 modality/encoder alignment의 영향은? | p.13 §5.4.3 Encoder Alignment; p.15 Table 17 |
| INTERN-E18 | caption 구성과 video segmentation의 영향은? | p.13 §5.4.3 Caption Fusion; p.15 Table 18 |
| INTERN-E19 | Stage3 Q-Former instruction 사용 효과는? | p.14 §5.4.4; p.15 Table 19 |
| INTERN-E20 | feature extraction layer가 localization에 미치는 영향은? | p.25 Appendix C.1; p.26 Table 23 |
| INTERN-E21 | Stage2 matching 기반 multiple-choice QA 성능은? | p.26 Table 25; p.27 Appendix C.3 |
| INTERN-E22 | 영화의 multi-scene/full-scene QA 성능은? | p.27 Appendix C.4, Table 26 |

### Universal Soccer

[전체 목록](unisoccer/inventory_reference.json) · [세 기능 기준](unisoccer/evaluation_draft.jsonl) · [출처별 검토](unisoccer/coverage_audit.json)

- Table2에 함께 있는 결과라도 출력 task와 절차가 다른 event classification과 commentary를 분리했다.
- Table4/5는 Replay test와 별도 조작을 사용한다. 기본 frozen 설정을 모든 update row에 전파하지 않았다.
- Appendix Table10과 Figs7–9는 기존 foul/commentary 평가의 추가 근거로 연결했다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| UNI-E01 | MatchVision의 event classification 성능은? | p.6 §5.1, Table 2; p.7 §5.2; p.17 Fig. 6 training curves |
| UNI-E02 | 자동 경기 해설 생성 성능은? | p.6 §5.1, Table 2; p.7 §5.2 |
| UNI-E03 | foul recognition으로 전이되는가? | p.7 Table 3; p.18 Appendix Table 10 |
| UNI-E04 | pretraining 방식과 추가 데이터가 event 분류에 미치는 영향은? | p.7 Table 4; p.8 Fig. 4 event classification examples |
| UNI-E05 | 해설에서 데이터 및 업데이트 모듈의 영향은? | p.8 §5.3, Table 5; p.17 commentary setup; p.19 Fig. 8; p.20 Fig. 9; p.8 Fig. 4 commentary examples; p.18 Fig. 7 commentary examples |

### Soccer-CLIP

[전체 목록](soccerclip/inventory_reference.json) · [세 기능 기준](soccerclip/evaluation_draft.jsonl) · [출처별 검토](soccerclip/coverage_audit.json)

- Prompt/augmentation 외 sequence length와 loss function 실험도 추가했다.
- Table5의 여러 조작은 분리하되 앞 표와 반복되는 prompt/augmentation 조건은 중복 실험으로 세지 않았다.
- 웹 PDF 전체 텍스트를 검토했지만 로컬 파일 및 SHA 연결은 미완료다. 읽히지 않는 세부 표 수치를 정답으로 추정하지 않았다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| CLIP-E01 | SoccerNet-v2 action spotting에서 성능은? | p.7 §IV-A; p.8 Table 1; p.9 Fig. 6 |
| CLIP-E02 | Tennis7에서도 action recognition 성능을 얻는가? | p.7 §IV-A.1; p.8 Table 2 |
| CLIP-E03 | text/visual prompt 구성의 영향은? | p.5 prompt construction; p.8 Table 3; p.10 Table 5 prompt conditions |
| CLIP-E04 | augmentation 조합의 영향은? | p.8 Table 4; p.9 augmentation discussion; p.10 Table 5 augmentation conditions |
| CLIP-E05 | sequence length가 spotting 성능에 미치는 영향은? | p.9 Fig. 7 |
| CLIP-E06 | loss function의 영향은? | p.10 Table 5, loss function discussion |

### Pixels or Positions

[전체 목록](pixels/inventory_reference.json) · [세 기능 기준](pixels/evaluation_draft.jsonl) · [출처별 검토](pixels/coverage_audit.json)

- Tables2–6의 다섯 비교 설계를 전체 목록으로 구성했다.
- Fig4는 class breakdown, Fig5는 기존 구성들의 집계로 연결했다.
- Tracking 5 seeds와 video single run을 구별했다. 실제로 수행하지 않은 데이터 양 축소 실험을 만들어내지 않았다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| PIXELS-E01 | tracking과 video modality 성능·비용은? | p.5 §5.1; p.6 Table 2; p.7 Fig. 4; p.8 Fig. 5 |
| PIXELS-E02 | video backbone과 freezing 효과는? | p.5 §5.1; p.6 Table 3 |
| PIXELS-E03 | graph convolution 종류의 영향은? | p.7 Table 4 |
| PIXELS-E04 | graph edge 정의의 영향은? | p.7 Table 5 |
| PIXELS-E05 | temporal aggregation의 영향은? | p.7 Table 6; p.8 observed window discussion |

### Player-aware EPV

[전체 목록](epv/inventory_reference.json) · [세 기능 기준](epv/evaluation_draft.jsonl) · [출처별 검토](epv/coverage_audit.json)

- Pass-CNN/provider 검증, 선수 reliability, context 분석, learning curve, component loss와 OBV 비교를 포함했다.
- Synthetic-policy test는 명시적 언급이 있으나 상세가 부족해 독립 항목으로 포함하면서 경계 재검토 표시를 남겼다.
- 200 states/10 matches 기준은 각 선수 개인이 아니라 position–context group의 포함 조건이다.

| ID | 실험 질문 | 주요 원문 위치 |
|---|---|---|
| EPV-E01 | EPV 아키텍처별 예측 품질은? | p.4 §2.3; p.8 Table 1; p.9 Fig. 2; p.7 §2.5 evaluation protocol |
| EPV-E02 | pass success CNN은 provider와 비교해 얼마나 정확한가? | p.9 §3.1 pass-success validation; p.10 AUC comparison |
| EPV-E03 | 선수 action tendency는 얼마나 안정적으로 측정되는가? | p.7 §2.5 reliability; p.10 §3.2, Table 2 |
| EPV-E04 | standardized decision value는 held-out 실제 가치와 연결되는가? | p.10 §3.3; p.11 Table 3 |
| EPV-E05 | synthetic policy에서 가치 지향 선택의 방향을 회수하는가? | p.10 §3.3 synthetic-policy tests 문장 |
| EPV-E06 | 압력과 위치를 통제하면 행동 선택은 어떻게 달라지는가? | p.6 §2.4.4; p.8 eligibility; p.11 §4.1, Fig. 3; p.12 §4.1 continuation |
| EPV-E07 | 같은 상황에서 선수의 패스 방향 선택은 어떻게 다른가? | p.12 §4.2; p.13 Fig. 4 |
| EPV-E08 | 통합 player profile은 conventional profile과 어떻게 다른가? | p.13 §4.3; p.14 Fig. 5 |
| EPV-E09 | 학습 경기 수에 따른 EPV 성능은? | p.16 Appendix A protocol; p.17 Table A.1 and Fig. A.1 |
| EPV-E10 | 각 EPV component는 단순 baseline보다 나은가? | p.21 Appendix C.1; p.22 Table C1 |
| EPV-E11 | EPV와 provider OBV는 얼마나 일치하는가? | p.22 Appendix C.2; p.23 Tables C2–C3; p.24 Table C4 |

## 검증과 한계

구조 검증 결과는 [validation_report.json](validation_report.json)에 저장했다. ID 유일성, 75개 실험의 세 기능 연결, criterion 적용 범위, PDF 페이지 범위, 9편의 원문 hash, 기존 HLAS/CALM 대응 hash를 확인했다. 이 통과는 원문 의미 해석의 자동 검증이나 사람 교차 검토 완료를 뜻하지 않는다.

Soccer-CLIP은 IEEE Access 게재본 12쪽의 웹 PDF 텍스트로 검토했다. 로컬 바이너리 다운로드 제한 때문에 PDF/SHA가 없으며 실제 실행과 발견 지표 계산은 차단한다. 표의 읽히지 않는 세부 셀 수치를 추정해 정답으로 넣지 않았다. 같은 판본 파일을 확보하면 SHA와 물리 페이지를 대조해야 한다.

EPV의 synthetic-policy test는 한 문장의 결과 보고만 있어 별도 프로토콜로 포함하면서 `summary_only_boundary_review_required`를 표시했다. 이 항목의 독립성, InternVideo2의 protocol별 분리, 정성 실험 경계는 사람 검토에서 우선 합의해야 한다.

InternVideo2는 현재 초안에서22개인데 Agent default max_experiments는12다. 코드상 초과하면 오류이며 일부 실험을 자동 삭제하지 않는다. 평가 전 공통 상한을 고정하고 비용과 실패를 함께 기록해야 한다. 이번에는 생성 프롬프트·예산을 변경하거나 OpenRouter/독립 judge를 실행하지 않았다.

현재 후보는 대부분 AI/ML이며 축구 관련 논문이 많다. 이 구성을 다양한 과학 도메인 전체의 검증이라고 보고하지 않는다. HLAS/CALM은 개발 데이터, 나머지도 candidate_not_frozen 상태로 유지한다.

Smooth Action의 기존22개 요청과 RARe/BitFit 과거 실행은 개발·진단 자료이며 이10편의 신규 gold와 합산하지 않는다. 양자 수식 오류 논문은 현재 실험 추출/분석 범위 밖 사례로 남긴다.

기존 unittest 22개가 통과했다. 검증기에 알 수 없는 실험 ID를 넣은 별도 임시 데이터는 거부되는 것을 확인했다. archive의 62개 v1 행은 폴더 재구성 전 백업과 동일하며 HLAS/CALM의 기존 발견 점수도 모델 호출 없이 재계산해 일치했다.
