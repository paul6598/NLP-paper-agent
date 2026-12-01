# attention — 논문 실험 분석

**부분 완료** · 찾은 실험 6개 · 분석 완료 1/6개 · 추가 읽기 후 재분석 2회

## 논문 개요

Transformer (Attention Is All You Need): 두 WMT 2014 기계 번역 작업(EN-DE, EN-FR)에서 순 어텐션 인코더-디코더를 평가. Table 2는 기존 모델과의 주 비교, Table 3는 Section 6.2 아키텍처 변형 비교(개발 세트 newstest2013). 부록 시각화나 별도 인간/학습 평가자 연구는 제공된 본문 텍스트에 없음.

## 실험 목록

- [E001 — Transformer가 기존 최신 기계 번역 모델(단일 모델 및 앙상블)보다 번역 품질(BLEU)과 학습 비용(FLOPs)에서 우수한가?](#e001) · 추가 확인 한도 도달
- [E002 — Transformer 구성 요소(어텐션 헤드 수/차원, 인코더-디코더 층 수 N, FFN 크기, 드롭아웃, 라벨 스무딩, 위치 인코딩 유형)가 EN-DE 개발 세트 BLEU에 미치는 개별 효과는?](#e002) · 추가 자료 없음
- [E003 — Transformer가 기존 모델보다 병렬화 가능하고 학습 시간이 짧은가(실측 학습 시간/비용)?](#e003) · 추가 확인 한도 도달
- [E004 — 사인usoidal 위치 인코딩이 학습된 위치 임베딩과 거의 동일한 결과를 내는가?](#e004) · 추가 확인 한도 도달
- [E005 — Table 1의 층 유형별 복잡도/경로 길이 비교는 실측 실험인가?](#e005) · 추가 확인 한도 도달
- [E006 — 어텐션 분포의 해석 가능성 예시는 부록에 제시되는가?](#e006) · 분석 완료

## E001

**Transformer가 기존 최신 기계 번역 모델(단일 모델 및 앙상블)보다 번역 품질(BLEU)과 학습 비용(FLOPs)에서 우수한가?**

**비교 설계** · Transformer(base, big) vs 기존 최신 모델(ByteNet, Deep-Att+PosUnk, GNMT+RL, ConvS2S, MoE 및 해당 앙상블)

**평가 절차** · Table 2에 나열된 각 모델을 해당 테스트 세트에서 BLEU로 평가하고, 학습 시간 × GPU 수 × GPU 단정밀도 추산 성능으로 학습 비용(FLOPs)을 산정. Transformer는 빔 서치(빔 크기 4, 길이 패널티 α=0.6), 최대 출력 길이 입력 길이+50, 체크포인트 평균화(베이스 마지막 5개, 빅 마지막 20개) 적용. 개발 세트에서 하이퍼파라미터 선택.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 모델 아키텍처(기존 최신 모델 vs Transformer base/big)

### 핵심 결과

EN-DE: Transformer big(28.4 BLEU)이 모든 이전 단일 모델 및 앙상블을 2.0 BLEU 이상 상회하며 신기술 달성; base(27.3)도 모든 경쟁 모델 상회. 학습 비용: big(2.3·10^19 FLOPs), base(3.3·10^18 FLOPs)로 경쟁 모델(최대 1.1·10^21)보다 현저히 낮음. EN-FR: Transformer big(41.0 BLEU)이 모든 이전 단일 모델을 상회하며 이전 최신 단일 모델 비용의 1/4 미만; 앙상블 ConvS2S(41.29)보다는 약간 낮음. base(38.1)는 일부 단일 모델보다 낮음. 추론: 빔 크기 4, 길이 패널티 0.6, 최대 출력 길이 입력+50, 체크포인트 평균화(베이스 5개, 빅 20개), 라벨 스무딩 0.1.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **beam size** · 4 (shared) · p008\_b017
- **length penalty α** · 0.6 (shared) · p008\_b017
- **maximum output length during inference** · input length + 50 tokens (shared) · p008\_b017
- **checkpoint averaging count** · last 5 checkpoints (Transformer base) · p008\_b017
- **checkpoint averaging count** · last 20 checkpoints (Transformer big) · p008\_b017
- **checkpoint write interval** · 10 minutes (Transformer base) · p008\_b017
- **label smoothing ε\_ls** · 0.1 (shared) · p008\_b012
- **dropout rate P\_drop** · 0.1 (Transformer big (EN-FR)) · p008\_b016
- **dropout rate P\_drop** · 0.3 (Transformer big (EN-DE, 기본값)) · p008\_b016
- **training cost estimation** · training time × number of GPUs × sustained single-precision capacity of each GPU FLOPs (shared) · p008\_b018, p008\_b022
- **GPU sustained single-precision capacity (K80)** · 2.8 TFLOPS (shared) · p008\_b022
- **GPU sustained single-precision capacity (K40)** · 3.7 TFLOPS (shared) · p008\_b022
- **GPU sustained single-precision capacity (M40)** · 6.0 TFLOPS (shared) · p008\_b022
- **GPU sustained single-precision capacity (P100)** · 9.5 TFLOPS (shared) · p008\_b022
- **training time** · 3.5 days (Transformer big (EN-DE)) · p008\_b015
- **number of GPUs** · 8 GPUs (Transformer big (EN-DE)) · p008\_b015
- **GPU type** · P100 (Transformer big (EN-DE)) · p008\_b015
- **development set for hyperparameter selection** · newstest2013 (shared) · p008\_b017
- **evaluation test set** · WMT 2014 newstest2014 EN-DE and EN-FR (shared) · p008\_b000, p008\_b001, p008\_b002

</details>

### 이 실험이 뒷받침하는 주장

- **Table 2 캡션: Transformer가 이전 최신 모델보다 BLEU 점수가 더 좋으며 학습 비용은 그 일부에 불과함**
  - Table 2의 모든 모델 행에 대한 BLEU 및 FLOPs 수치.
  - Table 2 수치로 직접 뒷받침됨. EN-DE에서 base(27.3)와 big(28.4)이 모든 단일 모델 및 앙상블을 상회하며, EN-FR에서 big(41.0)은 모든 단일 모델을 상회하고 앙상블(41.29)과 유사함. 학습 비용도 base(3.3·10^18)와 big(2.3·10^19)이 경쟁 모델보다 현저히 낮음. · p008\_b000, p008\_b010, p008\_b011, p008\_b003, p008\_b004, p008\_b005, p008\_b006, p008\_b007, p008\_b008, p008\_b009
- **섹션 6.1: EN-DE에서 big Transformer가 이전 최신 모델(앙상블 포함)보다 2.0 BLEU 이상 우수하며 28.4 BLEU로 신기술 달성**
  - EN-DE big Transformer BLEU 28.4, 이전 앙상블 대비 +2.0 이상.
  - 직접 뒷받침됨. big(28.4) \> GNMT+RL 앙상블(26.30), ConvS2S 앙상블(26.36). 학습 시간 3.5일, 8 P100 GPU도 명시됨. · p008\_b015, p008\_b011, p008\_b008, p008\_b009
- **섹션 6.1: EN-FR에서 big Transformer가 모든 이전에 발표된 단일 모델을 능가하며 이전 최신 단일 모델 학습 비용의 1/4 미만**
  - EN-FR big Transformer BLEU 41.0, 단일 모델 중 최고, 비용 1/4 미만.
  - 직접 뒷받침됨. big(41.0) \> MoE 단일(40.56), 비용 2.3·10^19 \< MoE 1.2·10^20(약 1/5 이하). 앙상블 ConvS2S(41.29)보다는 낮음. · p008\_b016, p008\_b011, p008\_b006
- **섹션 6.1: base 모델도 모든 이전에 발표된 모델과 앙상블을 경쟁 모델 학습 비용의 일부로 능가함**
  - EN-DE base가 모든 경쟁 모델 BLEU 상회 및 비용 현저히 낮음; EN-FR base는 일부 단일 모델보다 낮음.
  - 부분적/혼합. EN-DE base(27.3)는 모든 경쟁 모델(단일 및 앙상블)보다 높고 비용 3.3·10^18은 훨씬 낮음. EN-FR base(38.1)는 단일 모델 중 일부(ByteNet 23.75는 EN-DE만, Deep-Att 39.2는 EN-FR만 있으나 비용 없음)보다 높지만 ConvS2S 단일(40.46), MoE 단일(40.56), 앙상블들보다는 낮음. 따라서 "모든 모델을 능가"는 EN-DE에 한정되고 EN-FR에서는 단일 모델 중 일부에만 적용됨. · p008\_b015, p008\_b010, p008\_b003, p008\_b004, p008\_b005, p008\_b006, p008\_b007, p008\_b008, p008\_b009
- **섹션 6.1: EN-FR big 모델 학습 시 dropout rate P\_drop = 0.1 사용(0.3 대신)**
  - EN-FR big 모델에 dropout 0.1 적용.
  - 방법 선택의 직접 명시. 결과 수치와는 별개의 실험 설정 설명. · p008\_b016
- **섹션 6.1: 추론 시 빔 서치(빔 크기 4, 길이 패널티 α=0.6), 최대 출력 길이 입력 길이+50, 체크포인트 평균화(베이스 마지막 5개, 빅 마지막 20개)**
  - 추론 설정 명시됨.
  - 평가 프로토콜의 직접 명시. Table 2 결과 생성에 사용된 측정 조건. · p008\_b017

### 결과 해석과 적용 범위

- **보고상 확인 사항** · ByteNet은 EN-DE BLEU 23.75만, Deep-Att+PosUnk는 EN-FR BLEU 39.2만 명시; 해당 비용/다른 언어 방향 셀은 표에서 비어 있음.
  - ByteNet과 Deep-Att+PosUnk의 일부 셀이 공백으로 보고되어 EN-DE/EN-FR 간 직접 비교가 부분적으로 제한됨.
- **해석 범위** · 비용 산정 방식이 명시되지만 모델별 실제 GPU 종류/시간 세부치는 표에 제공되지 않음.
  - 학습 비용은 학습 시간 × GPU 수 × GPU 단정밀도 추산 성능으로 산정된 추정치이며, 실제 측정된 FLOPs가 아님.
- **미확인 사항** · Table 2에서 해당 셀이 공백으로 표시됨.
  - ByteNet과 Deep-Att+PosUnk의 누락된 BLEU/비용 셀 값은 제공된 텍스트에서 확인할 수 없음.

### 추가 확인이 필요한 사항

- ByteNet과 Deep-Att+PosUnk의 Table 2에서 일부 BLEU/비용 셀이 공백으로 보고되어 정확한 값 확인 불가
- Table 2의 Transformer 비용 열이 언어 방향별로 구분되지 않아 EN-DE/EN-FR 개별 비용 할당 불명확

## E002

**Transformer 구성 요소(어텐션 헤드 수/차원, 인코더-디코더 층 수 N, FFN 크기, 드롭아웃, 라벨 스무딩, 위치 인코딩 유형)가 EN-DE 개발 세트 BLEU에 미치는 개별 효과는?**

**비교 설계** · Table 3 아키텍처 변형 행들 vs 베이스 모델(동일 개발 세트 newstest2013, 빔 서치, 체크포인트 평균화 없음)

**평가 절차** · 베이스 모델에서 한 요인씩 변경하여 newstest2013에서 평가. 빔 서치 사용(6.1절과 동일)하되 체크포인트 평균화는 미적용. Table 3에 미기재 값은 베이스 모델과 동일.

**추가 자료 없음** · 현재까지의 분석입니다.

**실험 조건** · 베이스 모델에서 한 요인씩 변경, unlisted values identical to base model, newstest2013 dev set, beam search, no checkpoint averaging

### 핵심 결과

베이스 모델(BLEU 25.8, PPL 4.92) 대비: (A) h=1일 때 BLEU 24.9(0.9 하락), h=4일 때 25.5, h=16일 때 25.8(동등), h=32일 때 25.4; (B) dk=16일 때 25.1, dk=32일 때 25.4; (C) N=2일 때 23.7, N=4일 때 25.3, N=8일 때 25.5, dff=1024·dk128·dv128일 때 26.0, dff=4096일 때 26.2; (D) Pdrop=0.0일 때 24.6, Pdrop=0.2일 때 25.5, εls=0.0일 때 25.3, εls=0.2일 때 25.7; (E) 학습된 위치 임베딩 BLEU 25.7(베이스 25.8과 거의 동일). big 모델은 BLEU 26.4, params 213M, steps 300K.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **평가 데이터셋** · WMT 2014 EN-DE 개발 세트 newstest2013 (shared) · p008\_b020, p009\_b000
- **디코딩 알고리즘** · beam search (shared) · p008\_b020
- **체크포인트 평균화** · 미적용 (shared) · p008\_b020
- **unlisted values** · 베이스 모델과 동일 (shared) · p009\_b000
- **N** · 6 (base) · p009\_b001, p009\_b002
- **dmodel** · 512 (base) · p009\_b001, p009\_b002
- **dff** · 2048 (base) · p009\_b001, p009\_b002
- **h** · 8 (base) · p009\_b001, p009\_b002
- **dk** · 64 (base) · p009\_b001, p009\_b002
- **dv** · 64 (base) · p009\_b001, p009\_b002
- **Pdrop** · 0.1 (base) · p009\_b001, p009\_b002
- **εls** · 0.1 (base) · p009\_b001, p009\_b002
- **train steps** · 100K (base) · p009\_b001, p009\_b002
- **h** · 1 (row (A) h=1) · p009\_b003, p009\_b004
- **dk** · 512 (row (A) h=1) · p009\_b003, p009\_b004
- **dv** · 512 (row (A) h=1) · p009\_b003, p009\_b004
- **h** · 4 (row (A) h=4) · p009\_b003, p009\_b004
- **dk** · 128 (row (A) h=4) · p009\_b003, p009\_b004
- **dv** · 128 (row (A) h=4) · p009\_b003, p009\_b004
- **h** · 16 (row (A) h=16) · p009\_b003, p009\_b004
- **dk** · 32 (row (A) h=16) · p009\_b003, p009\_b004
- **dv** · 32 (row (A) h=16) · p009\_b003, p009\_b004
- **h** · 32 (row (A) h=32) · p009\_b003, p009\_b004
- **dk** · 16 (row (A) h=32) · p009\_b003, p009\_b004
- **dv** · 16 (row (A) h=32) · p009\_b003, p009\_b004
- **dk** · 16 (row (B) dk=16) · p009\_b005
- **dk** · 32 (row (B) dk=32) · p009\_b005
- **N** · 2 (row (C) N=2) · p009\_b006, p009\_b007
- **N** · 4 (row (C) N=4) · p009\_b006, p009\_b007
- **N** · 8 (row (C) N=8) · p009\_b006, p009\_b007
- **dff** · 256 (row (C) dff=256) · p009\_b006, p009\_b007
- **dff** · 1024 (row (C) dff=1024, dk=128, dv=128) · p009\_b006, p009\_b007
- **dk** · 128 (row (C) dff=1024, dk=128, dv=128) · p009\_b006, p009\_b007
- **dv** · 128 (row (C) dff=1024, dk=128, dv=128) · p009\_b006, p009\_b007
- **dff** · 4096 (row (C) dff=4096) · p009\_b006, p009\_b007
- **Pdrop** · 0.0 (row (D) Pdrop=0.0) · p009\_b008, p009\_b009
- **Pdrop** · 0.2 (row (D) Pdrop=0.2) · p009\_b008, p009\_b009
- **εls** · 0.0 (row (D) εls=0.0) · p009\_b008, p009\_b009
- **εls** · 0.2 (row (D) εls=0.2) · p009\_b008, p009\_b009
- **위치 인코딩 유형** · learned positional embeddings instead of sinusoids (row (E)) · p009\_b009
- **N** · 6 (big) · p009\_b009
- **dmodel** · 1024 (big) · p009\_b009
- **dff** · 4096 (big) · p009\_b009
- **h** · 16 (big) · p009\_b009
- **Pdrop** · 0.3 (big) · p009\_b009
- **train steps** · 300K (big) · p009\_b009

</details>

### 이 실험이 뒷받침하는 주장

- **Table 3 rows (A): 단일 헤드 어텐션은 최적 설정보다 0.9 BLEU 낮으며, 헤드 수가 너무 많아도 품질이 저하된다 (p008\_b021).**
  - 지원함
  - 실험 결과 h=1일 때 BLEU 24.9(베이스 25.8 대비 0.9 하락), h=16일 때 25.8로 동등, h=32일 때 25.4로 소폭 하락하여 주장과 일치한다. · p008\_b021, p009\_b003, p009\_b004
- **Table 3 rows (B): 어텐션 키 크기 dk 축소가 모델 품질을 해친다 (p009\_b010).**
  - 지원함
  - dk=16일 때 BLEU 25.1, dk=32일 때 25.4로 베이스(dk=64, 25.8)보다 낮아 주장과 일치한다. · p009\_b005, p009\_b010
- **Table 3 rows (C)와 (D): 더 큰 모델이 더 좋으며, 드롭아웃은 오버피팅 방지에 매우 유용하다 (p009\_b010).**
  - 지원함
  - N 증가 시 BLEU 23.7→25.5 향상, dff 증가 시 24.5→26.2 향상, 드롭아웃 제거 시 25.8→24.6 하락, 라벨 스무딩 제거 시 25.8→25.3 하락하여 주장과 일치한다. · p009\_b006, p009\_b007, p009\_b008, p009\_b009, p009\_b010
- **Table 3 row (E): 학습된 위치 임베딩은 사인usoidal 위치 인코딩과 거의 동일한 결과를 보인다 (p009\_b010).**
  - 지원함
  - BLEU 25.7 vs 25.8로 거의 동일하여 주장과 일치한다. · p009\_b009, p009\_b010

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 행 (C)에서 dff=256, 1024, 4096 변형이 여러 행에 혼재되어 있으며, 각 행의 고정되지 않은 하이퍼파라미터가 명시되지 않음.
  - Table 3 행 (C)의 FFN 크기(dff) 변형 행들이 어떤 N, dmodel, h, dk, dv 설정에서 수행되었는지 명시되지 않아 개별 효과를 정확히 분리하기 어렵다.
- **해석 범위** · Table 3 캡션: All metrics are on the English-to-German translation development set, newstest2013.
  - Table 3 결과는 모두 개발 세트 newstest2013에 국한되며, 테스트 세트 newstest2014 성능과는 다를 수 있다.

### 추가 확인이 필요한 사항

- 행 (C)의 dff=256, 1024, 4096 변형에서 고정된 N, dmodel, h, dk, dv 값이 명시되지 않음
- 행 (C)의 여러 dff 변형 간 어떤 설정이 고정되고 어떤 것이 변경되는지 불분명

## E003

**Transformer가 기존 모델보다 병렬화 가능하고 학습 시간이 짧은가(실측 학습 시간/비용)?**

**비교 설계** · Transformer(base, big) vs 기존 모델의 학습 시간 및 GPU 일수(실측 프로토콜)

**평가 절차** · 베이스 모델: 100,000 스텝(약 12시간), 스텝당 약 0.4초. 빅 모델: 300,000 스텝(3.5일), 스텝당 1.0초. Table 2의 FLOPs는 학습 시간 × GPU 수 × GPU 지속 단정밀도 성능(K80 2.8, K40 3.7, M40 6.0, P100 9.5 TFLOPS)으로 추정(별도 계산이 아닌 실측 기반 설계).

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 모델 크기(base vs big)

### 핵심 결과

Transformer base 모델: 8 NVIDIA P100 GPU 1대 머신에서 100,000 스텝, 약 12시간, 스텝당 약 0.4초. Transformer big 모델: 8 NVIDIA P100 GPU 1대 머신에서 300,000 스텝, 3.5일, 스텝당 1.0초. Table 2 FLOPs 추정(베이스 EN-DE 3.3·10^18, 빅 EN-DE 2.3·10^19)은 기존 모델(예: GNMT+RL Ensemble EN-DE 1.8·10^20, ConvS2S Ensemble EN-DE 7.7·10^19)보다 작다는 본문 주장('fraction of the training cost')을 부분적으로 지지하나, 기존 모델의 실측 학습 시간/GPU 일수가 보고되지 않아 직접 실측 시간 비교는 불가능함. 병렬화 가능성에 대한 직접 측정 결과도 부재함.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **학습 머신** · 한 대 머신에 8 NVIDIA P100 GPU (shared) · p007\_b008
- **총 학습 스텝** · 100,000 스텝 (base) · p007\_b008
- **총 학습 시간** · 12 시간 (base) · p007\_b008
- **스텝당 시간** · 0.4 초 (base) · p007\_b008
- **총 학습 스텝** · 300,000 스텝 (big) · p007\_b008
- **총 학습 시간** · 3.5 일 (big) · p007\_b008
- **스텝당 시간** · 1.0 초 (big) · p007\_b008
- **학습 데이터(EN-DE)** · 약 4.5 million 문장 쌍 (shared) · p007\_b006
- **학습 데이터(EN-FR)** · 36M 문장 (shared) · p007\_b006
- **어휘 크기(EN-DE, 공유 소스-타겟)** · 약 37000 토큰 (shared) · p007\_b006
- **어휘 크기(EN-FR, word-piece)** · 32000 단어 (shared) · p007\_b006
- **배치 구성** · 약 25000 소스 토큰과 약 25000 타겟 토큰 소스 토큰 / 타겟 토큰 (shared) · p007\_b006
- **옵티마이저** · Adam (shared) · p007\_b010
- **Adam β1** · 0.9 (shared) · p007\_b010
- **Adam β2** · 0.98 (shared) · p007\_b010
- **Adam ε** · 10^-9 (shared) · p007\_b010
- **warmup\_steps** · 4000 스텝 (shared) · p007\_b013
- **라벨 스무딩 ε\_ls** · 0.1 (shared) · p008\_b012
- **드롭아웃 P\_drop** · 0.1 (big(EN-FR)) · p008\_b016
- **드롭아웃 P\_drop** · 0.1 (base) · p007\_b016
- **체크포인트 평균(베이스)** · 마지막 5개(10분 간격) 개 (shared) · p008\_b017
- **체크포인트 평균(빅)** · 마지막 20개 개 (shared) · p008\_b017
- **빔 서치 빔 크기** · 4 (shared) · p008\_b017
- **길이 패널티 α** · 0.6 (shared) · p008\_b017
- **최대 출력 길이** · 입력 길이 + 50 (shared) · p008\_b017
- **FLOPs 추정 공식** · 학습 시간 × GPU 수 × GPU 지속 단정밀도 성능 (shared) · p008\_b018, p008\_b022
- **GPU 지속 단정밀도 성능(K80)** · 2.8 TFLOPS (shared) · p008\_b022
- **GPU 지속 단정밀도 성능(K40)** · 3.7 TFLOPS (shared) · p008\_b022
- **GPU 지속 단정밀도 성능(M40)** · 6.0 TFLOPS (shared) · p008\_b022
- **GPU 지속 단정밀도 성능(P100)** · 9.5 TFLOPS (shared) · p008\_b022

</details>

### 이 실험이 뒷받침하는 주장

- **Transformer는 기존 모델보다 학습 비용이 극히 적다(Table 2 'fraction of the training cost')**
  - Transformer base/big의 실측 학습 시간과 Table 2 FLOPs 추정치가 보고됨; 기존 모델과의 직접 실측 시간 비교는 부재함.
  - 실측 학습 시간(베이스 12시간, 빅 3.5일, 8 P100)과 Table 2 FLOPs 추정(베이스 EN-DE 3.3·10^18, 빅 EN-DE 2.3·10^19)이 기존 모델(예: GNMT+RL Ensemble EN-DE 1.8·10^20, ConvS2S Ensemble EN-DE 7.7·10^19 등)보다 작다는 본문 주장과 일치한다. 단, FLOPs는 GPU 지속 성능 상수에 기반한 추정치이며, 기존 모델의 실측 학습 시간은 논문에 보고되지 않아 직접 시간 비교는 불가능하다. · p008\_b000, p008\_b015, p008\_b016, p008\_b018
- **Transformer는 병렬화 가능하고 학습 시간이 짧다**
  - Transformer의 실측 학습 시간/비용만 보고됨; 기존 모델과의 실측 시간 비교 데이터 부재.
  - 실측 프로토콜(8 P100, 베이스 100k 스텝/12시간/스텝 0.4초, 빅 300k 스텝/3.5일/스텝 1.0초)은 Transformer 자체의 학습 시간만 제공한다. 기존 모델의 실측 학습 시간/GPU 일수가 보고되지 않아 '기존 모델보다 짧다'는 직접 비교는 지원되지 않으며, Table 2 FLOPs 추정만 간접적 증거를 제공한다. · p007\_b008, p008\_b015, p008\_b016

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 기존 모델과의 실측 학습 시간 비교 데이터 부재.
  - Transformer의 실측 학습 시간(베이스 12시간, 빅 3.5일, 8 P100)과 Table 2 FLOPs 추정치는 보고되었으나, 기존 모델(ByteNet, Deep-Att+PosUnk, GNMT+RL, ConvS2S, MoE 등)의 실측 학습 시간이나 GPU 일수는 논문에 보고되지 않아 직접 시간 비교는 불가능함.
- **해석 범위** · 학습 비용 비교는 실측이 아닌 FLOPs 추정치에 의존함.
  - Table 2의 Training Cost(FLOPs)는 학습 시간 × GPU 수 × GPU 지속 단정밀도 성능(K80 2.8, K40 3.7, M40 6.0, P100 9.5 TFLOPS)으로 추정한 값이며, 실제 측정된 FLOPs가 아님. 기존 모델의 FLOPs도 동일한 추정 프로토콜로 산출된 것인지 명확하지 않음.
- **미확인 사항** · 병렬화 가능성 및 기존 모델 대비 학습 시간 단축 비율에 대한 직접 측정 결과 부재.
  - Transformer가 기존 모델보다 병렬화 가능하다는 직접적 병렬화 효율성 측정 결과는 보고되지 않음. 실측 학습 시간만 존재할 뿐, 병렬화 가능성이나 속도 향상 비율에 대한 정량적 비교 데이터는 부재함.
- **보고상 확인 사항** · 빅 모델 3.5일의 작업별(EN-DE/EN-FR) 할당 여부가 불명확함.
  - 베이스 모델은 EN-DE와 EN-FR 두 작업 모두 100,000 스텝(약 12시간)으로 학습된 것으로 보이나, 빅 모델의 3.5일이 EN-DE와 EN-FR 중 어느 작업에 해당하는지, 또는 두 작업에 공통으로 적용되는지 명확히 구분되지 않음.

### 추가 확인이 필요한 사항

- 빅 모델 3.5일이 EN-DE와 EN-FR 중 어느 작업에 해당하는지, 또는 두 작업에 공통인지 불명확
- 기존 모델(ByteNet, Deep-Att+PosUnk, GNMT+RL, ConvS2S, MoE 등)의 실측 학습 시간/GPU 일수 미보고
- Transformer의 병렬화 가능성 또는 기존 모델 대비 학습 시간 단축 비율에 대한 직접 측정 결과 미보고
- Table 2 FLOPs가 기존 모델에도 동일한 추정 프로토콜로 산출되었는지 명확하지 않음

## E004

**사인usoidal 위치 인코딩이 학습된 위치 임베딩과 거의 동일한 결과를 내는가?**

**비교 설계** · 사인usoidal 위치 인코딩 vs 학습된 위치 임베딩\[8\](Table 3 행 E)

**평가 절차** · Table 3 행 (E)에서 위치 인코딩만 교체하고 나머지는 베이스 모델과 동일하게 유지하여 평가.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 위치 인코딩 유형만 다름(나머지 설정은 베이스 모델과 동일): (1) 사인usoidal 위치 인코딩(base), (2) 학습된 위치 임베딩(Table 3 행 E).

### 핵심 결과

사인usoidal 위치 인코딩(base: BLEU 25.8, PPL 4.92)과 학습된 위치 임베딩(행 E: BLEU 25.7, PPL 4.92)이 WMT 2014 EN-DE 개발 세트 newstest2013에서 거의 동일한 성능을 보임. BLEU 차이는 0.1점, PPL은 동일함.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **평가 데이터셋** · WMT 2014 English-to-German development set, newstest2013 (shared) · p009\_b000, p009\_b002
- **PPL 측정 단위** · per-wordpiece (byte-pair encoding 기준) (shared) · p009\_b000
- **N (인코더/디코더 레이어 수)** · 6 (shared) · p009\_b002
- **d\_model** · 512 (shared) · p009\_b002
- **d\_ff** · 2048 (shared) · p009\_b002
- **h (멀티헤드 수)** · 8 (shared) · p009\_b002
- **d\_k** · 64 (shared) · p009\_b002
- **d\_v** · 64 (shared) · p009\_b002
- **P\_drop** · 0.1 (shared) · p009\_b002
- **ε\_ls (label smoothing)** · 0.1 (shared) · p009\_b002
- **train steps** · 100K (shared) · p009\_b002
- **위치 인코딩 유형** · 사인usoidal (sinusoidal), PE(pos,2i)=sin(pos/10000^(2i/d\_model)), PE(pos,2i+1)=cos(pos/10000^(2i/d\_model)) (base (사인usoidal)) · p006\_b004, p006\_b005, p009\_b002
- **위치 인코딩 유형** · 학습된 위치 임베딩 (learned positional embeddings) \[8\], sinusoidal 대신 사용 (Table 3 행 (E) (학습된 임베딩)) · p009\_b009, p009\_b010
- **나열되지 않은 값** · base 모델과 동일 (Table 3 캡션: Unlisted values are identical to those of the base model) (Table 3 행 (E)) · p009\_b000

</details>

### 이 실험이 뒷받침하는 주장

- **사인usoidal 위치 인코딩 대신 학습된 위치 임베딩을 사용해도 결과가 거의 동일하다 (Table 3 행 E, Section 6.2 본문)**
  - 학습된 위치 임베딩: PPL 4.92, BLEU 25.7; 사인usoidal 베이스: PPL 4.92, BLEU 25.8. 두 결과가 거의 동일함.
  - 본문은 행 (E)에서 사인usoidal을 학습된 위치 임베딩으로 교체했을 때 base 모델과 'nearly identical results'를 얻었다고 명시함. 수치상 BLEU 25.8 vs 25.7, PPL 4.92 vs 4.92로 차이가 미미하여 claim을 지지함. · p006\_b007, p009\_b009, p009\_b010

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 행 (E)의 params 값 누락.
  - Table 3 행 (E)의 params 열이 비어 있어 학습된 위치 임베딩의 파라미터 수 변화는 보고되지 않음.
- **해석 범위** · 평가 단위가 개발 세트 newstest2013에 한정됨.
  - 결과는 WMT 2014 EN-DE 개발 세트 newstest2013에서만 측정되었으며, 테스트 세트나 더 긴 시퀀스 외삽 성능은 이 행에서 직접 보고되지 않음.
- **미확인 사항** · 학습된 임베딩의 긴 시퀀스 외삽 결과 부재.
  - 저자는 외삽 가능성을 이유로 사인usoidal을 선택했지만, 행 (E)에서는 외삽 성능 비교 결과가 보고되지 않음.

### 추가 확인이 필요한 사항

- 행 (E)의 params 값이 Table 3에서 비어 있어 학습된 위치 임베딩의 파라미터 수 변화량 불명
- 학습된 위치 임베딩의 구체적인 초기화 방법이나 임베딩 크기 등 세부 설정은 본문에서 명시되지 않음

## E005

**Table 1의 층 유형별 복잡도/경로 길이 비교는 실측 실험인가?**

**비교 설계** · 없음(이론적 복잡도 분석만, 실측 미수행)

**평가 절차** · 실측 학습/평가 미수행. 수식 기반 복잡도 및 경로 길이 표만 제시(향후 연구로 제한적 어텐션 탐구 계획만 언급).

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 층 유형: Self-Attention, Recurrent, Convolutional, Self-Attention (restricted)

### 핵심 결과

Table 1은 네 층 유형(self-attention, recurrent, convolutional, restricted self-attention)에 대해 복잡도, 순차 연산 수, 최대 경로 길이를 빅-O 표기로만 비교한 이론 분석이며, 실측 실험 결과는 아님.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **시퀀스 길이** · n (Table 1 이론 분석 (모든 층 유형 공통)) · p006\_b000
- **표현 차원** · d (Table 1 이론 분석 (모든 층 유형 공통)) · p006\_b000
- **컨볼루션 커널 크기** · k (Convolutional 층) · p006\_b000
- **이웃 크기** · r (Self-Attention (restricted) 층) · p006\_b000

</details>

### 이 실험이 뒷받침하는 주장

- **Table 1의 층 유형별 복잡도/순차 연산/최대 경로 길이 비교는 실측 실험 결과이다**
  - 실측 미수행, 이론 표기만 제시됨.
  - 반박됨. Table 1은 O 표기 기반 이론적 복잡도 분석이며, 실측 학습/평가나 런타임 벤치마크는 보고되지 않음. p007\_b000에서 제한적 셀프 어텐션은 향후 연구로 미루고 있음. · p006\_b000, p006\_b001, p006\_b013, p007\_b000, p007\_b001

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 1의 모든 셀은 O(n²·d), O(1), O(n) 등 빅-O 표기로만 채워져 있고, 실제 초/밀리초 측정값이나 샘플 수 등은 없음.
  - Table 1은 실측 실험이 아닌 수식 기반 이론적 복잡도 분석만 포함하며, 해당 비교를 뒷받침하는 런타임 측정이나 학습/평가 결과는 본문에 보고되지 않음.

### 추가 확인이 필요한 사항

- Table 1의 이론적 비교를 검증하기 위한 별도 실측 실험이 본문에 보고되지 않음 (향후 연구 계획만 언급됨).

## E006

**어텐션 분포의 해석 가능성 예시는 부록에 제시되는가?**

**비교 설계** · 없음(제공된 본문 텍스트에 부록 시각화/실측 결과 미포함)

**평가 절차** · 본문에서 '부록에 예시 제시'라고만 언급할 뿐, 제공된 페이지(1\~11)에는 부록 어텐션 시각화나 독립 실측 비교가 포함되지 않음.

**실험 조건** · 비교 조건 없음(비교 설계 '없음', varied\_conditions 비어 있음). 이는 조건 간 비교 실험이 아니라 부록 포함 여부를 확인하는 검증 질문이다.

### 핵심 결과

본문 서술만 존재: p007\_b002에서 '어텐션 분포 예시를 부록에서 제시·논의'한다고 명시. 제공 페이지에 부록이 없어 실제 예시/시각화/실측 결과는 미확인. 불확실성 유지.

### 이 실험이 뒷받침하는 주장

- **셀프 어텐션은 더 해석 가능한 모델을 제공할 수 있으며, 어텐션 분포 예시는 부록에서 제시·논의된다; 개별 헤드는 서로 다른 작업을 학습하고 다수가 구문·의미 구조와 관련된 행동을 보인다.**
  - 제공된 본문(7쪽 p007\_b002)에서 해당 서술만 확인됨. 부록 내용은 제공 페이지에 포함되지 않아 실제 예시·시각화·실측 결과를 검증할 수 없음.
  - 주장은 본문에서 진술되었으나, 증거가 될 부록이 제공 자료에 없어 지지 정도를 판단할 수 없음(미확인). · p007\_b002

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 어텐션 분포 해석 가능성 예시가 부록에 있다고 본문(p007\_b002)에서만 언급될 뿐, 제공된 페이지(1\~11 중 실제 텍스트 7쪽)에 부록 시각화나 독립 실측 비교 결과가 포함되지 않음.
  - 부록 예시 존재 여부를 제공 자료로 확인할 수 없으며, 불확실성이 남음.

### 추가 확인이 필요한 사항

- 부록 페이지가 제공되지 않아 어텐션 분포 시각화/실측 예시의 실제 존재 여부와 내용을 확인할 수 없음.

## 논문 분석 범위와 한계

- 제공된 텍스트는 본문과 참조문헌까지만 포함하고 실제 부록(어텐션 시각화 등)은 누락되어 부록 내 독립 실측 비교 여부를 확인할 수 없음. Table 3의 행/열 정렬이 텍스트에서 일부 모호하여 개별 변형 행의 정확한 N/dmodel/dff 값은 이미지 확인이 필요할 수 있음. 인간 평가, 학습된 평가자 비교, 직접 표현 분석, 별도 타이밍 벤치마크는 제공된 텍스트에 없음.

---

이 보고서는 Agent가 PDF에서 추출한 분석입니다. 완료 상태는 처리 진행도를 뜻합니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
