# audio — 논문 실험 분석

**부분 완료** · 찾은 실험 8개 · 분석 완료 1/8개 · 추가 읽기 후 재분석 2회

## 논문 개요

The paper proposes a movement-centric spatial audio QA framework with thinking mode and query-conditioned source separation, and evaluates accuracy across masking regimes (NoMask/AGM/GT) and thinking vs non-thinking, plus a human dataset evaluation.

## 실험 목록

- [E001 — 인간 평가자가 합성된 공간 오디오 QA 데이터셋의 답변 정확성, 추론 품질, 접지도를 1\~5 척도로 어떻게 평가하는가?](#e001) · 분석 완료
- [E002 — 소스 마스킹 방식(NoMask/AGM/GT)과 사고 모드(Thinking/Non-Thinking)가 전체 정확도 및 사고 상호작용 효과에 미치는 영향은?](#e002) · 추가 확인 한도 도달
- [E003 — 오디오 이벤트 중첩 여부(No overlap/Overlap)가 사고 모드 하에서 마스킹 방식별 정확도에 미치는 영향은?](#e003) · 추가 확인 한도 도달
- [E004 — 관련 오디오 이벤트 수(1개/2개/Complete match)가 사고 모드 하에서 마스킹 방식별 정확도에 미치는 영향은?](#e004) · 추가 확인 한도 도달
- [E005 — 질문 유형(Yes/No, Multiple Choice, Open) × 오디오 이벤트 수 조합별로 마스킹 방식과 사고 모드의 정확도 및 ∆Interaction은 어떻게 다른가?](#e005) · 추가 확인 한도 도달
- [E006 — 질문 유형 × 중첩 여부 조합별로 마스킹 방식과 사고 모드의 정확도 및 ∆Interaction은 어떻게 다른가?](#e006) · 추가 확인 한도 도달
- [E007 — BAT 베이스라인과 제안 모델의 전체 정확도는 어떻게 다른가?](#e007) · 추가 확인 한도 도달
- [E008 — 사고 추론 단계, 근거, 개방형 답변의 품질을 GPT-5-mini가 1\~5 척도로 어떻게 평가하는가?](#e008) · 추가 확인 한도 도달

## E001

**인간 평가자가 합성된 공간 오디오 QA 데이터셋의 답변 정확성, 추론 품질, 접지도를 1\~5 척도로 어떻게 평가하는가?**

**비교 설계** · 인간 평가 (200개 무작위 샘플) 대 3가지 품질 척도

**평가 절차** · 200개 무작위 선별된 합성 공간 오디오 QA 샘플에 대해 인간 평가자가 1\~5 척도로 답변 정확성, 추론 품질, 접지도를 채점함 (Table 1).

**실험 조건** · 세 척도(Answer Accuracy, Reasoning Quality, Groundedness)에 대해 동일한 200개 무작위 선별 합성 공간 오디오 QA 샘플을 1\~5 척도로 채점함.

### 핵심 결과

인간 평가자가 합성된 공간 오디오 QA 데이터셋의 세 품질 척도를 모두 매우 높게 평가함: Answer Accuracy 4.93, Reasoning Quality 4.94, Groundedness 4.97 (1\~5 척도, 200개 무작위 샘플). 이는 생성된 질문이 답변 가능하고 추론 사슬이 일관되며 질문이 해당 오디오 씬에 잘 접지되어 있음을 시사함.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **평가 척도** · 1\~5 (higher is better) (shared) · p004\_b001, p004\_b012, image:page\_004
- **샘플 수** · 200개 무작위 선별 샘플 개 (shared) · p004\_b001, p004\_b012, image:page\_004
- **Metric** · Answer Accuracy (Answer Accuracy) · p004\_b003, image:page\_004
- **Metric** · Reasoning Quality (Reasoning Quality) · p004\_b003, image:page\_004
- **Metric** · Groundedness (Groundedness) · p004\_b003, image:page\_004

</details>

### 이 실험이 뒷받침하는 주장

- **인간 평가 점수가 높다는 것은 생성된 질문이 답변 가능하고, 추론 사슬이 일관되며, 질문이 해당 오디오 씬에 잘 접지되어 있음을 나타낸다.**
  - Answer Accuracy 4.93, Reasoning Quality 4.94, Groundedness 4.97 (1\~5 척도, 200개 무작위 샘플)
  - Table 1의 세 척도 모두 4.93\~4.97로 매우 높게 나타나, 저자의 질적 주장(답변 가능성, 추론 일관성, 접지성)을 수치적으로 뒷받침한다. · p004\_b012, p004\_b001, p004\_b003

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 1에는 점수만 보고되며, 평가자 구성이나 채점 방법에 대한 설명이 없음.
  - 평가자 수, 채점 절차, 간섭자 간 신뢰도 등 인간 평가 프로토콜의 세부 설정은 본문에서 명시되지 않음.

### 추가 확인이 필요한 사항

- 평가자 수
- 채점자 간 신뢰도(inter-rater reliability)
- 구체적 채점 절차/지침

## E002

**소스 마스킹 방식(NoMask/AGM/GT)과 사고 모드(Thinking/Non-Thinking)가 전체 정확도 및 사고 상호작용 효과에 미치는 영향은?**

**비교 설계** · 마스킹 방식 × 사고 모드 (전체 정확도, ∆Interaction)

**평가 절차** · 4개 A100 GPU에서 10 에폭 미세조정 후, 추론 시 소스 분리 전처리(NoMask/AGM/GT)와 사고 모드 유무를 교차 적용하여 정확도를 측정함. ∆Interaction = (Acc\_method^T − Acc\_method^N) − (Acc\_NoMask^T − Acc\_NoMask^N).

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 마스킹 방식(NoMask, AGM, GT) × 사고 모드(Thinking, Non-Thinking). 평가 단위는 모델 예측 답변(키워드 매치 / GPT-5-mini 평가). ∆Interaction = (Acc\_method^T − Acc\_method^N) − (Acc\_NoMask^T − Acc\_NoMask^N).

### 핵심 결과

전체 정확도는 GT(56.1%) \> AGM(55.0%) \> NoMask(54.3%) 순이며, 사고 모드는 마스킹이 있을 때 성능 향상을 더 크게 가져 ∆Interaction이 양수(AGM +0.8 pp, GT +1.8 pp). 그러나 질문 유형별로 혼합: Yes\_No는 GT에서 큰 이점(+4.5 pp), Multiple Choice는 음수 ∆Interaction(-0.1, -0.2 pp), Open은 소폭 양수(+0.6, +0.5 pp). GT 마스킹 하 사고 모드는 모든 오류 카테고리에서 오류를 줄이며(특히 근거-답변 불일치 -5.4%p), 추론 지연 비용(6.19초 vs 2.36초)과 NoMask에서의 미미한 이점(+0.2%)은 한계로 남음.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **학습률 (spatial audio encoder)** · 5e-6 (shared) · p006\_b012
- **학습률 (Qformer projection)** · 1e-4 (shared) · p006\_b012
- **학습률 (Qwen3 4B thinking LLM)** · 2e-5 (shared) · p006\_b012
- **장치당 배치 크기** · 8 (shared) · p006\_b000
- **LoRA alpha** · 16 (shared) · p006\_b000
- **LoRA r** · 8 (shared) · p006\_b000
- **미세조정 에폭 수** · 10 (shared) · p006\_b012
- **GPU 수** · 4 (shared) · p006\_b012
- **GPU 모델** · A100 (shared) · p006\_b012
- **손실 함수** · cross-entropy (shared) · p006\_b012
- **학습 전략** · model parallelism-based distributed training (shared) · p006\_b012
- **소스 분리 전처리 방식** · NoMask / AGM / GT (shared) · p006\_b001, p006\_b004
- **AGM 프레임 점수 전역 임계값** · 0.8 (shared) · p006\_b004
- **AGM 중앙값 필터 크기** · 0.3 초 (shared) · p006\_b004
- **AGM 경계 미검출 시 처리** · 마스킹 미적용 (shared) · p006\_b004
- **미니배치 샘플링 비율 (중첩:비중첩)** · 1:1 (shared) · p005\_b019
- **LLM 모델** · Qwen 3 4B thinking (shared) · p006\_b008
- **투영 모듈** · Qformer (shared) · p006\_b008
- **공간 오디오 인코더** · BAT (penultimate layer 수정, temporal awareness 지원) (shared) · p006\_b008
- **추론 출력 요구사항** · 답변과 근거(rationale) 동시 생성 (shared) · p006\_b008
- **평가 메트릭** · 정확도(%), ∆Interaction(pp) (shared) · p006\_b007
- **∆Interaction 계산 공식** · (Acc\_method^T − Acc\_method^N) − (Acc\_NoMask^T − Acc\_NoMask^N) pp (shared) · p007\_b000, p007\_b001, p007\_b002, p007\_b003, p007\_b004
- **사고 모드 라벨** · Thinking (T) (shared) · p006\_b007
- **비사고 모드 라벨** · Non-Thinking (N) (shared) · p006\_b007

</details>

### 이 실험이 뒷받침하는 주장

- **전체적으로 GT 마스킹이 가장 높은 정확도를 보이며(56.1%), AGM(55.0%)과 NoMask(54.3%)보다 우수하고, 사고 모드가 마스킹이 있을 때 더 큰 성능 향상을 가져 ∆Interaction이 양수임을 보여준다.**
  - 전체 정확도: Thinking GT 56.1% \> AGM 55.0% \> NoMask 54.3%; Non-Thinking GT 54.1% ≈ AGM 54.0% ≈ NoMask 54.1%. ∆Interaction: AGM +0.8 pp, GT +1.8 pp.
  - 전체 정확도와 ∆Interaction 모두 GT \> AGM \> NoMask 순서이며, 사고 모드 효과는 마스킹 품질과 양의 상호작용을 보임. GT의 ∆Interaction +1.8 pp는 NoMask 대비 사고 모드의 추가 이점을 정량화함. · p006\_b007, p007\_b000, image:page\_007
- **예/아니오 질문에서 GT 마스킹과 사고 모드의 조합이 가장 큰 이점을 주며(∆Interaction +4.5 pp), 다중선택 질문에서는 마스킹이 사고 모드 효과를 약화시키거나 무력화할 수 있다(∆Interaction 음수).**
  - Yes\_No: Thinking NoMask 72.1/AGM 73.8/GT 76.3 vs Non-Thinking 72.6/72.8/72.3; ∆Interaction AGM +1.5, GT +4.5. Multiple Choice: Thinking 53.1/52.9/52.8 vs Non-Thinking 50.4/50.3/50.3; ∆Interaction AGM -0.1, GT -0.2. Open: Thinking 41.0/41.4/41.8 vs Non-Thinking 41.2/41.0/41.5; ∆Interaction AGM +0.6, GT +0.5.
  - 질문 유형별로 혼합된 결과: Yes\_No는 GT에서 사고 모드 이점이 큼(+4.5 pp), Multiple Choice는 AGM/GT 모두 음수 ∆Interaction(-0.1, -0.2 pp)로 사고 모드가 마스킹 하에서 더 나쁘거나 유사함. Open은 소폭 양수(+0.6, +0.5 pp). · p007\_b000, p007\_b001, p007\_b002, p007\_b003, p007\_b004, image:page\_007
- **GT 마스킹 하에서 사고 모드는 모든 오류 카테고리에서 오류 비율을 낮추며, 특히 근거-답변 불일치(-5.4%p), 거리/깊이(-3.9%p), 측면 방향(-3.1%p)에서 감소폭이 큼.**
  - Thinking vs Non-Thinking (GT 마스킹): Lateral Direction 18.5→15.4, Attribute Swapping 15.7→14.4, Source Misidentification 14.5→13.3, Distance/Depth 14.2→10.3, Crossing Center 11.7→8.9, Temporal Sequence 7.8→5.5, Rationale-Answer Mismatch 9.5→4.1, Magnitude Errors 2.9→2.7.
  - Table 6은 정량적 오류 카테고리 비교로, 사고 모드가 GT 마스킹과 결합될 때 추론 일관성과 공간 기하학 정밀도를 개선함을 시사함. 단, 값은 백분율 오류 비율이며 정확도가 아님. · p008\_b000, p008\_b002, p008\_b003, p008\_b004, p008\_b005, p008\_b022
- **사고 모드는 추론 지연 비용을 동반하며(평균 6.19초 vs 2.36초, 약 2.6배 느림), 마스킹이 없을 때 정확도 이득이 미미해 실용적 이점이 제한적일 수 있음.**
  - 추론 시간: Thinking 6.19초 vs Non-Thinking 2.36초 (평균). NoMask 사고 모드 정확도 개선: +0.2%.
  - 지연 시간은 정확도 결과가 아닌 부가적 측정치이나, 실험 설계와 결과 해석에 관련된 맥락 정보임. NoMask에서 사고 모드 정확도 이득은 +0.2%에 불과함. · p007\_b022, p007\_b017

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 3에 BAT 기준선 열이 존재하지만 사고/비사고 분할이 없으며, 주 실험 조건과의 관계성이 명확히 서술되지 않음.
  - Table 3의 BAT 열은 별도 기준선 모델의 결과로, 주 비교 조건(NoMask/AGM/GT × Thinking/Non-Thinking)에 포함되지 않음. BAT 값이 왜 전체 행에 단일 열로만 들어가는지, 그리고 BAT의 사고/비사고 구분이 없는지 설명이 부족함.
- **해석 범위** · 중첩 장면에서 모든 마스킹 방식의 성능이 하락하며(Table 4), NoMask에서 사고 모드 정확도 개선은 +0.2%에 불과함.
  - 시간 기반 마스킹의 한계로 중첩된 무관 음향이 완전히 억제되지 않으며, 이는 다중 음원 장면에서 마스킹 효과를 제한함. 또한 사고 모드의 추론 지연이 NoMask 조건에서는 정확도 이득을 상쇄할 수 있음.
- **미확인 사항** · Yes\_No 조건에서 NoMask 사고 모드 정확도가 비사고 모드보다 0.5%p 낮음(72.1 vs 72.6).
  - Table 3의 Yes\_No 행에서 Non-Thinking NoMask(72.6%)가 Thinking NoMask(72.1%)보다 높은 역전 현상이 발생하며, 이는 사고 모드가 항상 유리하지 않음을 보여줌. 원인(과적합, 평가 편차 등)은 본문에서 설명되지 않음.
- **보고상 확인 사항** · 본문 요약과 Table 3의 전체 정확도 값은 일치하나, Non-Thinking 전체 정확도는 본문 서술에 없고 표에만 명시됨.
  - 본문(p006\_b007)에서 전체 정확도를 Thinking 기준으로 GT 56.1, AGM 55.0, NoMask 54.3이라고 서술했으나, Table 3 이미지에서는 Thinking Overall이 NoMask 54.3, AGM 55.0, GT 56.1로 일치함. 다만 본문에서 Non-Thinking Overall 값(54.1, 54.0, 54.1)은 명시되지 않고 Table 3에만 있음.

### 추가 확인이 필요한 사항

- Table 3의 BAT 기준선 열이 사고/비사고 분할 없이 단일 값만 주어짐. BAT가 주 비교 조건에 포함되는지, 별도 기준선인지 명확하지 않음.
- Yes\_No 조건에서 NoMask 사고 모드(72.1%)가 비사고 모드(72.6%)보다 낮은 역전 현상의 원인이 설명되지 않음.
- 데이터셋 구성 세부사항(클래스 수, 샘플 수, train/val/test 분할), 평가 샘플링 프로토콜, 키워드 매치/GPT-5-mini 평가 세부 기준이 누락됨.

## E003

**오디오 이벤트 중첩 여부(No overlap/Overlap)가 사고 모드 하에서 마스킹 방식별 정확도에 미치는 영향은?**

**비교 설계** · 중첩 범주 × 마스킹 방식 (사고 모드 정확도)

**평가 절차** · Table 3와 동일한 사고 모드 실행 결과를 중첩 여부(No overlap / Overlap)로 나누어 정확도를 비교함.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 사고 모드(Thinking mode) 하에서 오디오 이벤트 중첩 여부(No overlap / Overlap)와 마스킹 방식(NoMask / AGM / GT)을 교차 비교한다.

### 핵심 결과

사고 모드에서 중첩되지 않은 장면은 NoMask 55.0%, AGM 56.4%, GT 57.9%로 GT가 가장 높고, 중첩 장면은 NoMask 53.7%, AGM 53.7%, GT 54.3%로 전체적으로 하락하며 AGM은 NoMask와 동률이다. 중첩 여부와 관계없이 상대 순서 NoMask ≤ AGM \< GT는 유지된다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **기본 모델** · BAT 기반 공간 오디오 인코더 + Qformer 프로젝션 + Qwen 3 4B thinking LLM (shared) · p006\_b008
- **추론 시 소스 분리 사용 여부** · 사용(인퍼런스 전처리 단계) (shared) · p006\_b008
- **출력 요구사항** · 정답과 근거(rationale) 생성 (shared) · p006\_b008
- **학습 에폭** · 10 epochs (shared) · p006\_b010, p006\_b011, p006\_b012
- **GPU 수** · 4 A100 개 (shared) · p006\_b010, p006\_b011, p006\_b012
- **학습률(공간 오디오 인코더)** · 5e-6 (shared) · p006\_b010, p006\_b011, p006\_b012
- **학습률(Qformer 프로젝션)** · 1e-4 (shared) · p006\_b010, p006\_b011, p006\_b012
- **학습률(Qwen3 4B thinking LLM)** · 2e-5 (shared) · p006\_b010, p006\_b011, p006\_b012
- **손실 함수** · cross-entropy (shared) · p006\_b010, p006\_b011, p006\_b012
- **장치당 배치 크기** · 8 (shared) · p006\_b000
- **LoRA alpha** · 16 (shared) · p006\_b000
- **LoRA r** · 8 (shared) · p006\_b000
- **AGM 프레임 점수 전역 임계값** · 0.8 (shared) · p006\_b004
- **AGM 경계 정제 중간 필터 크기** · 0.3 초 (shared) · p006\_b004
- **중첩 범주** · No overlap (No overlap) · p007\_b008, p007\_b019
- **중첩 범주** · Overlap (Overlap) · p007\_b008, p007\_b019
- **마스킹 방식** · NoMask (NoMask) · p007\_b008, p007\_b019
- **마스킹 방식** · AGM (AGM) · p007\_b008, p007\_b019
- **마스킹 방식** · GT (GT) · p007\_b008, p007\_b019
- **평가 모드** · thinking mode (shared) · p007\_b008
- **지표** · 정확도(Accuracy) % (shared) · p007\_b008

</details>

### 이 실험이 뒷받침하는 주장

- **중첩되지 않은 오디오 이벤트에서 GT 마스킹이 NoMask 대비 +2.9%p, AGM이 +1.4%p 정확도 향상을 제공한다**
  - No overlap: NoMask 55.0%, AGM 56.4%, GT 57.9%
  - Table 4의 No overlap 행(NoMask 55.0, AGM 56.4, GT 57.9)과 본문 p007\_b019의 수치가 일치하며, 사고 모드에서 마스킹 품질이 추론에 미치는 이점을 뒷받침한다. · p007\_b008, p007\_b019
- **중첩 장면에서는 모든 마스킹 방식의 정확도가 하락하지만 상대 순서 NoMask \< AGM \< GT는 유지된다**
  - Overlap: NoMask 53.7%, AGM 53.7%, GT 54.3%
  - Table 4 Overlap 행(53.7, 53.7, 54.3)과 본문 p007\_b019의 서술이 일치하며, 중첩 시 잔여 소음이 추론을 제한한다는 한계를 시사한다. 단 표에서는 AGM과 NoMask가 동률(53.7%)이므로 엄격한 NoMask \< AGM \< GT는 성립하지 않으며, 본문 서술과 표 사이에 미묘한 불일치가 존재한다. · p007\_b008, p007\_b019

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 4 캡션과 본문이 'thinking mode'로 한정됨.
  - Table 4는 사고 모드 결과만 보고하며, 비사고 모드 중첩 비교 결과는 제공되지 않아 중첩 효과의 사고 모드 의존성을 완전히 판단할 수 없다.
- **해석 범위** · Table 4 Overlap 행과 p007\_b021의 'residual noise left in the audio by irrelevant overlapped audio events after time-based masking' 서술.
  - 중첩 장면에서 AGM과 NoMask가 동률(53.7%)을 기록하고 GT도 54.3%에 그쳐, 시간 기반 마스킹만으로는 중첩된 무관 이벤트의 잔여 소음을 충분히 제거하지 못한다는 한계가 명시된다.
- **미확인 사항** · Table 4에 정확도 값만 기재됨.
  - 중첩/비중첩 샘플 수, 신뢰구간, 유의성 검정 결과가 보고되지 않아 통계적 신뢰도를 평가할 수 없다.

### 추가 확인이 필요한 사항

- 중첩/비중첩 샘플 수
- 신뢰구간 또는 유의성 검정 결과
- 비사고 모드 중첩 비교 결과

## E004

**관련 오디오 이벤트 수(1개/2개/Complete match)가 사고 모드 하에서 마스킹 방식별 정확도에 미치는 영향은?**

**비교 설계** · 오디오 이벤트 수 × 마스킹 방식 (사고 모드 정확도)

**평가 절차** · Table 3와 동일한 사고 모드 실행 결과를 관련 오디오 이벤트 수(1개, 2개, 전체 일치)로 나누어 정확도를 비교함.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 사고 모드(Thinking) 하에서 관련 오디오 이벤트 수(Complete match / 1 Event / 2 events) × 마스킹 방식(NoMask / AGM / GT).

### 핵심 결과

사고 모드에서 관련 오디오 이벤트 수에 따라 마스킹 방식별 정확도가 크게 달라진다. 1 Event 조건에서 GT+Thinking이 68.7%로 가장 높고 AGM 66.2%, NoMask 64.3% 순이며, 마스킹 품질에 따른 성능 격차가 뚜렷하다. 2 events 조건에서는 NoMask 54.1%, AGM 53.7%, GT 53.8%로 세 방식이 거의 동일하고 GT가 NoMask보다 오히려 낮아 마스킹 이점이 사라진다. Complete match 조건에서는 NoMask 48.4%, AGM 48.6%, GT 49.2%로 모두 낮고 방식 간 차이가 미미하다. 따라서 마스킹의 이점은 단일 이벤트 장면에서 가장 두드러지며, 다중 이벤트나 전체 일치 장면에서는 시간 기반 마스킹만으로는 잔여 소음으로 인해 제한적임을 시사한다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **학습 에폭 수** · 10 에폭 (shared) · p006\_b011, p006\_b012
- **학습률(공간 오디오 인코더)** · 5e-6 (shared) · p006\_b011, p006\_b012
- **학습률(Qformer 프로젝션)** · 1e-4 (shared) · p006\_b011, p006\_b012
- **학습률(Qwen3 4B thinking LLM)** · 2e-5 (shared) · p006\_b011, p006\_b012
- **손실 함수** · cross-entropy (shared) · p006\_b011, p006\_b012
- **GPU 장치** · 4 A100 (shared) · p006\_b011, p006\_b012
- **장치당 배치 크기** · 8 (shared) · p006\_b000
- **LoRA alpha** · 16 (shared) · p006\_b000
- **LoRA r** · 8 (shared) · p006\_b000
- **AGM 프레임 점수 글로벌 임계값** · 0.8 (shared) · p006\_b004
- **AGM 이벤트 경계 정제 중간 필터** · 0.3 초 (shared) · p006\_b004
- **AGM 마스킹 방식** · 시간 기반 마스킹(감지된 이벤트 스팬 외 파형 영역을 0으로 제거; 경계 미검출 시 마스킹 미적용) (shared) · p006\_b004
- **메인 아키텍처** · BAT 공간 오디오 인코더(펜ultimate 레이어 수정, 시간 인식 지원) + Qformer 프로젝션 모듈 + Qwen 3 4B thinking LLM (shared) · p006\_b008
- **추론 시 소스 분리 사용 여부** · 사용(인퍼런스 전처리 단계) (shared) · p006\_b008
- **생성 요구사항** · 답변과 근거(rationale) 동시 생성 (shared) · p006\_b008
- **평가 지표** · 정확도(Accuracy) % (shared) · p006\_b007, p007\_b000
- **∆Interaction 정의** · (Acc\_method^T − Acc\_method^N) − (Acc\_NoMask^T − Acc\_NoMask^N) pp (shared) · p007\_b000
- **마스킹 방식** · NoMask / AGM / GT (1 Event) · p007\_b011, image:page\_007
- **마스킹 방식** · NoMask / AGM / GT (2 events) · p007\_b011, image:page\_007
- **마스킹 방식** · NoMask / AGM / GT (Complete match) · p007\_b011, image:page\_007
- **관련 오디오 이벤트 수** · 1 Event (1 Event) · p007\_b011, image:page\_007
- **관련 오디오 이벤트 수** · 2 events (2 events) · p007\_b011, image:page\_007
- **관련 오디오 이벤트 수** · Complete match (Complete match) · p007\_b011, image:page\_007
- **추론 모드** · Thinking (shared) · p007\_b011, p007\_b023, image:page\_007
- **평가 단위** · 이벤트 수별 장면에 대한 모델 예측 (shared) · p007\_b011, image:page\_007

</details>

### 이 실험이 뒷받침하는 주장

- **Table 5 요약: 사고 모드에서 1 Event 조건이 가장 강한 개선을 보이며 GT+Thinking이 68.7%에 도달하고 +4.4% gain을 기록한다.**
  - Table 5 사고 모드 정확도: Complete match (NoMask 48.4, AGM 48.6, GT 49.2), 1 Event (NoMask 64.3, AGM 66.2, GT 68.7), 2 events (NoMask 54.1, AGM 53.7, GT 53.8). 단위: %.
  - 본 실험 결과는 해당 주장을 직접 뒷받침한다. 1 Event는 GT 68.7%로 가장 높고, 2 events는 GT 53.8%로 오히려 NoMask 54.1%보다 낮아 마스킹 품질과 이벤트 수의 상호작용이 단순하지 않음을 보여준다. · p007\_b023, p007\_b011, image:page\_007

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 5에 사고 모드 정확도만 존재하고 비사고 모드 결과가 누락됨.
  - Table 5는 사고 모드 정확도만 보고하며, 비사고 모드(Non-Thinking) 기준선이나 ∆Interaction이 이벤트 수별로 보고되지 않아 마스킹 방식별 사고 효과의 크기를 이벤트 수 단위로 정량화할 수 없다.
- **해석 범위** · Complete match: NoMask 48.4%, AGM 48.6%, GT 49.2%로 세 방식 간 차이가 미미함.
  - 완전 일치(Complete match) 장면에서 모든 마스킹 방식의 정확도가 49% 내외로 낮아, 관련 이벤트가 모두 포함된 복잡한 장면에서는 사고 모드와 마스킹 모두 성능 향상이 제한적임을 시사한다.
- **미확인 사항** · Table 5에 조건별 샘플 수/가중치 누락.
  - 각 이벤트 수 조건에 속한 장면(샘플) 수나 가중치 정보가 보고되지 않아, 전체 정확도 대비 이 조건들의 대표성이 불확실하다.
- **미확인 사항** · Table 5에 유의성 검정 결과 누락.
  - 통계적 유의성 검정(p-value, 신뢰구간 등)이 보고되지 않아 마스킹 방식 간 차이의 신뢰성을 판단할 수 없다.
- **미확인 사항** · 비사고 모드 결과가 Table 5에 없음.
  - Table 5는 사고 모드만 포함하므로, 비사고 모드와의 비교를 통한 사고 효과(∆Interaction)를 이벤트 수별로 산출할 수 없다.
- **미확인 사항** · 조건 간 통계적 비교 근거 누락.
  - 1 Event와 2 events 조건의 정확도 차이(예: GT 68.7% vs 53.8%)가 통계적으로 유의한지 여부를 확인할 근거가 없다.

### 추가 확인이 필요한 사항

- 비사고 모드(Non-Thinking) 이벤트 수별 정확도 누락
- 조건별 장면(샘플) 수 및 가중치 누락
- 마스킹 방식 간 차이의 통계적 유의성(p-value/신뢰구간) 누락
- 1 Event vs 2 events vs Complete match 간 통계적 비교 근거 누락

## E005

**질문 유형(Yes/No, Multiple Choice, Open) × 오디오 이벤트 수 조합별로 마스킹 방식과 사고 모드의 정확도 및 ∆Interaction은 어떻게 다른가?**

**비교 설계** · 질문 유형 × 오디오 이벤트 수 × 마스킹 방식 × 사고 모드

**평가 절차** · Table 3와 동일한 실행 결과를 질문 유형과 오디오 이벤트 수로 교차 분류하여 정확도와 ∆Interaction을 부록에 보고함.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 질문 유형(Multiple Choice, Open, Yes No) × 오디오 이벤트 수(Complete Match, 1 Event, 2 Events) × 마스킹 방식(NoMask, AGM, GT) × 사고 모드(Thinking, Non-Thinking)

### 핵심 결과

Yes No 1 Event가 Thinking GT 77.5%로 전체 최고 정확도를 기록하고 ΔInteraction GT +7.8 pp로 가장 큰 상호작용 이득을 보인다. Open 1 Event도 Thinking GT 54.2%로 해당 행 최고이며 ΔInteraction GT +1.0 pp로 긍정적이다. 반면 MCQ는 1 Event(Thinking AGM 56.3% \< NoMask 57.0%)와 2 Events(Thinking AGM 50.9% \< NoMask 51.1%)에서 AGM이 NoMask보다 낮아 마스킹 이득이 약하거나 역전된다. Complete Match 조건에서는 모든 질문 유형에서 마스킹 이득이 작다(ΔInteraction ±1.7 pp 이내). Non-Thinking 모드는 전반적으로 Thinking보다 정확도가 낮거나 유사하며, ΔInteraction 부호는 Thinking과 일치하지 않는 경우가 많다(예: Yes No 2 Events Thinking GT ΔInteraction −1.5 vs Non-Thinking GT 정확도 75.3% \> NoMask 73.4%).

<details>
<summary>논문에 명시된 재현 설정</summary>

- **정확도 단위** · % % (shared) · p016\_b000, p016\_b004
- **ΔInteraction 단위** · pp pp (shared) · p016\_b004
- **ΔInteraction 정의** · (Acc\_method^T − Acc\_method^N) − (Acc\_NoMask^T − Acc\_NoMask^N) (shared) · p016\_b004
- **마스킹 방식** · NoMask, AGM, GT (shared) · p016\_b000
- **사고 모드** · Thinking, Non-Thinking (shared) · p016\_b000
- **질문 유형** · Multiple Choice, Open, Yes No (shared) · p016\_b011
- **오디오 이벤트 수** · Complete Match, 1 Event, 2 Events (shared) · p016\_b011
- **GT 마스킹 정의** · ground-truth masking based source separation (shared) · p016\_b000
- **NoMask 정의** · without using source separation (shared) · p016\_b000
- **AGM 정의** · audio grounding model based source separation (shared) · p016\_b000
- **보고 출처** · Table 8 (부록 C.2 Question Type x Audio Events) (shared) · p016\_b017

</details>

### 이 실험이 뒷받침하는 주장

- **Yes/No와 Open 질문에서 1 Event 조건이 모든 마스킹 방식에서 가장 높은 정확도를 보이며, GT 마스킹이 Yes/No 1 Event에서 큰 상호작용 이득(+7.8 pp)을 제공한다.**
  - 지원됨(강함)
  - Table 8의 Yes No 1 Event 행은 Thinking GT 77.5%로 해당 조건 중 최고 정확도를 기록하고 ΔInteraction GT +7.8 pp를 보여 주장과 일치한다. Open 1 Event는 Thinking GT 54.2%로 해당 행 중 최고이며 ΔInteraction GT +1.0 pp로 긍정적이다. · p016\_b017, p016\_b011
- **MCQ 질문은 2개 이상의 오디오 이벤트 비교를 요구하므로 마스킹 필요성이 감소하며, AGM은 MCQ 1 Event와 2 Events에서 NoMask에 수렴하거나 그 아래로 떨어진다.**
  - 지원됨(부분적)
  - Table 8에서 MCQ 1 Event는 AGM 56.3% \< NoMask 57.0%, MCQ 2 Events는 AGM 50.9% \< NoMask 51.1%로 AGM이 NoMask보다 낮아 주장과 일치한다. 다만 MCQ 2 Events에서 GT 47.7%는 NoMask 51.1%보다 더 낮아 마스킹 불필요성 주장보다 강한 성능 저하를 보인다. · p016\_b017, p016\_b011
- **AGM은 Open과 Yes/No 질문에서 1 Event에 도움이 되지만 MCQ에서는 수렴하거나 그 아래로 떨어진다.**
  - 지원됨(강함)
  - Open 1 Event: AGM 53.2% \> NoMask 52.8% (도움). Yes No 1 Event: AGM 73.8% \> NoMask 70.9% (도움). MCQ 1 Event: AGM 56.3% \< NoMask 57.0% (아래). MCQ 2 Events: AGM 50.9% \< NoMask 51.1% (아래). 주장과 일치한다. · p016\_b017, p016\_b011

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 8에는 정확도(%)와 ΔInteraction(pp)만 포함된다.
  - 부록 Table 8은 정확도와 ΔInteraction만 보고하며, 사고 모드별 Thinking/Rationale 점수나 세부 샘플 수 등은 제공하지 않는다.
- **해석 범위** · Table 8의 Audio Events 열에 세 값만 존재한다.
  - 오디오 이벤트 수는 Complete Match, 1 Event, 2 Events 세 범주로만 제한되며, 3개 이상 이벤트 조건은 보고되지 않는다.
- **미확인 사항** · Table 8에 유의성 표시가 없다.
  - ΔInteraction의 통계적 유의성(p-value, 신뢰구간 등)은 보고되지 않아 수치적 차이의 신뢰성을 판단할 수 없다.
- **보고상 확인 사항** · Table 8에 N 또는 샘플 수 열이 없다.
  - 각 조건별 샘플 수(문항 수)가 명시되지 않아 정확도 비교의 대표성을 평가하기 어렵다.

### 추가 확인이 필요한 사항

- ΔInteraction의 통계적 유의성(p-value, 신뢰구간) 미보고
- 각 조건별 샘플 수(문항 수) 미보고
- Thinking/Rationale 점수의 질문 유형 × 이벤트 수 세부 분석 미보고

## E006

**질문 유형 × 중첩 여부 조합별로 마스킹 방식과 사고 모드의 정확도 및 ∆Interaction은 어떻게 다른가?**

**비교 설계** · 질문 유형 × 중첩 여부 × 마스킹 방식 × 사고 모드

**평가 절차** · Table 3와 동일한 실행 결과를 질문 유형과 중첩 여부로 교차 분류하여 정확도와 ∆Interaction을 부록에 보고함.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 질문 유형(Yes No, Multiple Choice, Open) × 중첩 여부(No Overlap, Overlap) × 마스킹 방식(NoMask, AGM, GT) × 사고 모드(Thinking, Non-Thinking)

### 핵심 결과

Yes No No Overlap: Thinking GT 78.3% (최고), ΔInteraction AGM +1.8 pp, GT +6.5 pp. Yes No Overlap: Thinking GT 74.4%, ΔInteraction AGM +1.2 pp, GT +2.6 pp. Multiple Choice No Overlap: Thinking AGM 55.3% (최고), ΔInteraction AGM +3.7 pp, GT +1.8 pp. Multiple Choice Overlap: Non-Thinking AGM 53.0% (최고), ΔInteraction AGM -3.9 pp, GT -2.2 pp (마스킹이 사고 모드와 음의 상호작용). Open No Overlap: Thinking GT 43.8% (최고), ΔInteraction AGM +1.1 pp, GT +1.2 pp. Open Overlap: Non-Thinking GT 41.0% (최고), ΔInteraction AGM +0.0 pp, GT -0.2 pp. 전체적으로 AGM/GT는 No Overlap 및 Yes No 조건에서 양의 ΔInteraction을 보이나, Multiple Choice Overlap 및 Open Overlap에서는 음의 또는 무의미한 ΔInteraction을 보여 마스킹 효과가 조건에 따라 상이함.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **정확도 단위** · % % (shared) · p017\_b004
- **ΔInteraction 단위** · pp pp (shared) · p017\_b004
- **질문 유형** · Yes No, Multiple Choice, Open (shared) · p017\_b004
- **중첩 여부** · No Overlap, Overlap (shared) · p017\_b004
- **마스킹 방식** · NoMask, AGM, GT (shared) · p017\_b004
- **사고 모드** · Thinking, Non-Thinking (shared) · p017\_b004
- **출처 테이블** · Table 9: Question Type × Overlap (shared) · p017\_b004
- **PDF 페이지** · 17 (shared) · p017\_b004

</details>

### 이 실험이 뒷받침하는 주장

- **Table 9 결과에 따르면, AGM과 GT 마스킹은 모든 질문 유형에서 정답 정확도를 실질적으로 향상시키며, 이는 더 명확한 오디오 입력과 더 정확하고 근거 있는 추론 단계에서 비롯된다. 반면 NoMask 조건은 방향 뒤집기, 잘못된 스윕-스팬 가정, 접근-멀어짐 해석 실수를 자주 보이며, 상세한 추론이 제공되어도 오디오의 작은 모호성이 전체 추론 사슬을 왜곡할 수 있다.**
  - 예측된 대로 Table 9의 수치들이 일치하며, 마스킹 방식과 사고 모드 간 상호작용 효과가 질문 유형 및 중첩 여부에 따라 달라진다.
  - Table 9의 정량적 결과는 AGM/GT가 NoMask 대비 정확도를 높이는 경향을 보이며, 특히 Yes No No Overlap GT (+6.5 pp)와 Multiple Choice No Overlap AGM (+3.7 pp)에서 ΔInteraction이 양수이고 크다. 반면 Multiple Choice Overlap에서는 ΔInteraction이 음수(-3.9 pp, -2.2 pp)로 나타나 마스킹이 사고 모드와 상호작용하여 성능을 저하시킬 수도 있음을 시사한다. 이는 주장의 '실질적 개선' 부분을 부분적으로 지지하지만, 모든 조건에서 일관되지는 않음을 보여준다. · p017\_b006, p017\_b004

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 9에 정확도(%)와 ΔInteraction(pp) 외의 불확실도 지표나 표본 크기가 누락됨.
  - Table 9는 정확도와 ΔInteraction만 보고하며, 표준편차, 신뢰구간, 유의성 검정, 샘플 수 등은 제공되지 않아 통계적 신뢰도를 판단할 수 없다.
- **해석 범위** · Table 9만으로 재현 가능한 전체 실험 설정을 복원할 수 없음.
  - 본 실험은 부록의 교차 분류 결과만 제시하며, 모델 아키텍처, 학습 데이터, 오디오 분리 파라미터 등 재현에 필요한 상세 설정은 Table 9 본문에서 명시되지 않았다.
- **미확인 사항** · ΔInteraction(pp)의 정의/계산식이 누락됨.
  - ΔInteraction의 계산 공식(예: Thinking-AGM vs Non-Thinking-AGM의 차이 등)이 Table 9에 명시되지 않아 정확한 산출 방식을 알 수 없다.

### 추가 확인이 필요한 사항

- ΔInteraction(pp)의 계산 공식이 명시되지 않음
- 표준편차, 신뢰구간, 유의성 검정, 표본 크기 등 불확실도 지표 누락
- 모델 아키텍처, 학습 데이터, 오디오 분리 파라미터 등 재현을 위한 실험 설정 누락

## E007

**BAT 베이스라인과 제안 모델의 전체 정확도는 어떻게 다른가?**

**비교 설계** · BAT 대 제안 모델 (전체 정확도)

**평가 절차** · BAT 베이스라인을 정적 소스 기반 SAQA 모델로 설정하고, 제안 모델의 전체 정확도(Table 3 Overall 행)와 비교함.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · BAT 단일 조건 vs 제안 모델(NoMask/AGM/GT × Thinking/Non-Thinking)

### 핵심 결과

Table 3 Overall 행에서 BAT 베이스라인은 14.7%이다. 제안 모델은 Thinking 모드에서 NoMask 54.3%, AGM 55.0%, GT 56.1%를 기록하며, Non-Thinking 모드에서는 NoMask 54.1%, AGM 54.0%, GT 54.1%이다. 모든 제안 모델 조건이 BAT보다 약 39.3\~41.4%p 높은 전체 정확도를 보이며, Thinking GT가 56.1%로 가장 높다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **학습 에폭** · 10 epochs (shared) · p006\_b012
- **장치당 배치 크기** · 8 (shared) · p006\_b000
- **GPU 수 및 종류** · 4 A100 (shared) · p006\_b012
- **손실 함수** · cross-entropy (shared) · p006\_b012
- **LoRA alpha** · 16 (shared) · p006\_b000
- **LoRA r** · 8 (shared) · p006\_b000
- **공간 오디오 인코더 학습률** · 5e-6 (shared) · p006\_b012
- **Qformer 프로젝션 학습률** · 1e-4 (shared) · p006\_b012
- **Qwen3 4B Thinking LLM 학습률** · 2e-5 (shared) · p006\_b012
- **LLM** · Qwen 3 4B thinking (shared) · p006\_b008
- **프로젝션 모듈** · Qformer (shared) · p006\_b008
- **공간 오디오 인코더** · BAT 인코더(끝에서 두 번째 레이어 수정, 시간 인식 지원) (shared) · p006\_b008
- **추론 시 소스 분리 사용 여부** · 사용(인퍼런스 전처리) (shared) · p006\_b008
- **출력 요구사항** · 답변과 근거(rationale) 생성 (shared) · p006\_b008
- **소스 이동 지원** · 정적 소스만 지원 (BAT) · p002\_b004
- **답변 추론 제공** · 제공 안 함 (BAT) · p002\_b004
- **마스킹 조건** · NoMask / AGM / GT (제안 모델(NoMask/AGM/GT)) · p007\_b005, p007\_b006, p007\_b007
- **사고 모드** · Thinking / Non-Thinking (제안 모델(NoMask/AGM/GT)) · p007\_b005, p007\_b006, p007\_b007
- **평가 지표** · Table 3 Overall 행 정확도 % (shared) · p007\_b000, p007\_b005, p007\_b006, p007\_b007
- **∆Interaction 정의** · (Acc\_method^T − Acc\_method^N) − (Acc\_NoMask^T − Acc\_NoMask^N) pp (shared) · p007\_b000

</details>

### 이 실험이 뒷받침하는 주장

- **BAT는 정적 소스만 지원하고 추론을 제공하지 않는 최초의 엔드투엔드 SAQA 모델이므로 베이스라인으로 사용된다.**
  - Table 3 Overall 행에서 BAT 정확도는 14.7%이며, 제안 모델(Thinking)은 NoMask 54.3%, AGM 55.0%, GT 56.1%로 모두 BAT보다 약 39\~41%p 높다. Non-Thinking 제안 모델도 NoMask 54.1%, AGM 54.0%, GT 54.1%로 BAT보다 약 39\~39.4%p 높다.
  - BAT는 정적 소스 기반 SAQA 모델로 설정되며, 제안 모델과 비교 대상이 된다. · p002\_b004

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 3에서 BAT 열은 Overall 14.7% 한 개 값만 존재하며, 제안 모델은 Thinking/Non-Thinking × NoMask/AGM/GT로 세분화되어 있다.
  - BAT 열은 마스킹/사고 모드별로 분할되지 않은 단일 값 14.7%만 보고되어, BAT의 NoMask/AGM/GT 또는 Thinking/Non-Thinking 세부 성능은 알 수 없다.
- **해석 범위** · 논문은 BAT가 정적 소스 기반이며 추론을 제공하지 않는다고 명시하고, BAT 베이스라인이 훈련 형식 질문 오버피팅으로 성능이 낮다고 서술한다.
  - BAT는 정적 소스만 지원하고 추론을 제공하지 않으므로, 이동 중심/추론이 필요한 전체 테스트 세트에서 구조적으로 불리한 비교이다.
- **미확인 사항** · Table 3 BAT 열에 마스킹/사고 모드별 값이 누락되어 있다.
  - BAT가 Thinking/Non-Thinking 또는 NoMask/AGM/GT 조건에서 각각 어떤 정확도를 보이는지 보고되지 않아 조건별 격차를 정확히 산출할 수 없다.
- **미확인 사항** · Table 3 Overall 행: BAT 14.7%; 제안 Thinking NoMask 54.3%, AGM 55.0%, GT 56.1%; 제안 Non-Thinking NoMask 54.1%, AGM 54.0%, GT 54.1%.
  - 제안 모델의 Overall 정확도가 BAT보다 39.3\~41.4%p 높다는 차이는 직접 계산된 값이며, 논문이 명시한 전체 정확도 격차 수치는 없다.
- **미확인 사항** · 제안 모델 전체 정확도(Thinking 기준)는 BAT보다 약 39.6\~41.4%p 높다.
  - 제안 모델 Thinking GT(56.1%)가 BAT(14.7%)보다 41.4%p 높아 가장 큰 격차를 보이며, Non-Thinking AGM(54.0%)이 39.3%p로 가장 작은 격차이다.

### 추가 확인이 필요한 사항

- BAT의 NoMask/AGM/GT 및 Thinking/Non-Thinking 세부 정확도(Table 3 BAT 열에 단일 값 14.7%만 존재)
- 논문이 직접 명시한 BAT 대 제안 모델 전체 정확도 격차 수치(표에 없으며 계산치만 가능)

## E008

**사고 추론 단계, 근거, 개방형 답변의 품질을 GPT-5-mini가 1\~5 척도로 어떻게 평가하는가?**

**비교 설계** · 마스킹 방식 × 사고 모드 (사고 평균, 근거 평균, 1\~5 척도)

**평가 절차** · GPT-5-mini를 사용하여 사고 단계(논리적 일관성, 단계 완결성, 사실 정확성, 그라운드 트루스 정렬), 근거(간결성, 정확성, 명확성), 개방형 답변(사실 정확성, 의미 유사성)을 1\~5 척도로 평가함. Table 7에 사고 평균과 근거 평균을 보고함.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 마스킹 방식(NoMask, AGM, GT) × 사고 모드(Thinking, Non-Thinking)

### 핵심 결과

Thinking 모드에서 GT 마스킹이 사고 평균(3.549)과 근거 평균(4.179) 모두에서 가장 높으며, AGM이 그 다음, NoMask가 가장 낮음. Non-Thinking 모드에서는 사고 평균이 0.0(평가 불가)이고 근거 평균은 마스킹 방식에 관계없이 약 4.18로 유사함. 사고 추론 단계 품질은 마스킹 방식에 민감하게 반응하나 근거 품질은 상대적으로 안정적임.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **평가 모델** · GPT-5-mini (Microsoft Azure AI, 2026) (shared) · p004\_b008
- **사고 단계 평가 차원** · 논리적 일관성, 단계 완결성, 사실 정확성, 그라운드 트루스 정렬 (각각 0\~5) (shared) · p004\_b008, p012\_b003, p013\_b000, p013\_b001, p013\_b002, p013\_b003, p013\_b004, p013\_b005, p013\_b006, p013\_b007, p013\_b008, p013\_b009, p013\_b010, p013\_b011, p014\_b000, p014\_b001, p014\_b002, p014\_b003, p014\_b004, p014\_b005, p014\_b006, p014\_b007, p014\_b008, p014\_b009, p014\_b010, p014\_b011, p014\_b012, p014\_b013, p015\_b000, p015\_b001, p015\_b002, p015\_b003, p015\_b004, p015\_b005, p015\_b006, p015\_b007, p015\_b008, p015\_b009, p015\_b010, p015\_b011, p015\_b012, p015\_b013, p015\_b014, p015\_b015, p015\_b016, p016\_b012, p016\_b013
- **근거 평가 차원** · 간결성, 정확성, 명확성 (각각 0\~5) (shared) · p014\_b004, p014\_b005, p014\_b006, p014\_b007, p014\_b008, p014\_b009, p014\_b010, p014\_b011, p014\_b012, p014\_b013, p015\_b000, p015\_b001, p015\_b002, p015\_b003, p015\_b004, p015\_b005, p015\_b006
- **개방형 답변 평가 차원** · 사실 정확성, 의미 유사성 (각각 0\~5) (shared) · p015\_b006, p015\_b007, p015\_b008, p015\_b009, p015\_b010, p015\_b011, p015\_b012, p015\_b013, p015\_b014, p015\_b015, p015\_b016, p016\_b012, p016\_b013
- **사고 단계 수** · 질문 난이도에 따라 1\~3 단계 (shared) · p004\_b010
- **마스킹 방식** · NoMask, AGM, GT (shared) · p016\_b000, p016\_b001, p016\_b002, p016\_b003
- **사고 모드** · Thinking, Non-Thinking (shared) · p016\_b000, p016\_b001, p016\_b002, p016\_b003
- **보고 척도** · 사고 평균 및 근거 평균은 1\~5 척도, 정확도는 % (shared) · p016\_b000, p016\_b001, p016\_b002, p016\_b003
- **Thinking Avg (1-5)** · NoMask 3.507, AGM 3.522, GT 3.549 (Thinking) · p016\_b000, p016\_b001, p016\_b002, p016\_b003
- **Thinking Avg (1-5)** · NoMask 0.0, AGM 0.0, GT 0.0 (Non-Thinking) · p016\_b000, p016\_b001, p016\_b002, p016\_b003
- **Rationale Avg (1-5)** · NoMask 4.156, AGM 4.168, GT 4.179 (Thinking) · p016\_b000, p016\_b001, p016\_b002, p016\_b003
- **Rationale Avg (1-5)** · NoMask 4.182, AGM 4.182, GT 4.180 (Non-Thinking) · p016\_b000, p016\_b001, p016\_b002, p016\_b003

</details>

### 이 실험이 뒷받침하는 주장

- **Table 7 reports Thinking Avg and Rationale Avg on 1–5 scales across masking methods and thinking modes.**
  - Thinking: NoMask 사고 3.507/근거 4.156, AGM 사고 3.522/근거 4.168, GT 사고 3.549/근거 4.179. Non-Thinking: 모든 마스킹에서 사고 0.0, 근거 NoMask 4.182/AGM 4.182/GT 4.180.
  - 사고 추론 단계와 근거 품질은 마스킹 방식(NoMask/AGM/GT)과 사고 모드(Thinking/Non-Thinking)에 따라 Table 7에 1\~5 척도 평균으로 보고됨. Non-Thinking 조건의 Thinking Avg는 0.0(평가 대상 아님), Rationale Avg는 약 4.18로 유사함. Thinking 조건에서 GT 마스킹이 사고 평균(3.549)과 근거 평균(4.179) 모두에서 가장 높음. · p016\_b000, p016\_b001, p016\_b002, p016\_b003

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 개방형 답변 품질의 1\~5 척도 평균 결과가 Table 7에 누락됨.
  - Table 7에는 사고 평균과 근거 평균만 보고되며, 개방형 답변의 GPT-5-mini 1\~5 척도 평균 점수는 표에 포함되지 않음. 개방형 답변은 정확도(%)로만 보고됨.
- **해석 범위** · 개방형 답변의 1\~5 척도 평가 설계는 존재하지만 해당 평균 결과는 보고되지 않음.
  - 부록 B에 GPT-5-mini 평가 프롬프트와 채점 차원(사고: 논리적 일관성, 단계 완결성, 사실 정확성, 그라운드 트루스 정렬; 근거: 간결성, 정확성, 명확성; 개방형 답변: 사실 정확성, 의미 유사성)이 상세히 명시되어 있으나, Table 7 결과에는 개방형 답변의 1\~5 척도 평균이 포함되지 않음.
- **미확인 사항** · 평가 단위(샘플 수, 질문 유형 범위)가 불명확함.
  - Table 7의 사고 평균과 근거 평균이 어떤 샘플 수나 질문 유형에 걸쳐 계산되었는지(예: 개방형 질문만, 전체 질문 등)는 명시되지 않음.

### 추가 확인이 필요한 사항

- 개방형 답변의 GPT-5-mini 1\~5 척도 평균 점수가 Table 7에 보고되지 않음(정확도 %만 보고됨)
- 평가 대상 샘플 수 및 질문 유형 범위(전체 질문 vs 개방형 질문만 등)가 명시되지 않음

## 논문 분석 범위와 한계

- Table 7의 사고/근거 평균이 Table 3와 동일한 모델 실행 결과에서 파생되는지, 별도 LLM-as-judge 실행인지 텍스트에서 명시적으로 구분되지 않음. Table 6 오류 카테고리 분석의 생성 기준(어떤 샘플/실행 기반)도 불명확하여 별도 비교로 간주할지 보조 뷰로 간주할지 경계가 불분명함. 부록 Table 8/9는 Table 3와 동일한 실행 결과의 재분할이므로 별도 실험으로 간주하지 않음.

---

이 보고서는 Agent가 PDF에서 추출한 분석입니다. 완료 상태는 처리 진행도를 뜻합니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
