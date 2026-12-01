# pixels — 논문 실험 분석

**부분 완료** · 찾은 실험 5개 · 분석 완료 2/5개 · 추가 읽기 후 재분석 1회

## 논문 개요

본 문서는 SoccerNet-GAR 데이터셋을 소개하고, 동영상(픽셀)과 선수 추적(포지션) 모달리티를 동기화된 조건에서 비교하는 실험들을 포함한다. 주요 비교(Table 2)와 추적 모델의 설계 선택에 대한 아블레이션(Table 3\~6, Figure 5)이 독립적 실험으로 식별된다.

## 실험 목록

- [E001 — 추적 기반 모델과 동영상 기반 모델의 그룹 활동 인식 성능 및 효율성을 동일한 프로토콜 하에서 비교할 때 어떤 차이가 있는가?](#e001) · 분석 완료
- [E002 — 동영상 백본 아키텍처(VideoMAE-B vs VideoMAEv2-B)와 학습 방식(고정 vs 미세조정)이 성능에 미치는 영향은 무엇인가?](#e002) · 분석 완료
- [E003 — 그래프 컨볼루션 연산자(GIN, GraphConv, EdgeConv, GATv2, GEN, GraphSAGE)가 추적 기반 모델 성능에 미치는 영향은 무엇인가?](#e003) · 추가 확인 한도 도달
- [E004 — 그래프 에지 연결 방식(포지션얼, 완전 연결, 거리 기반, KNN, 볼 중심 변형, 에지 없음)이 추적 모델 성능에 미치는 영향은 무엇인가?](#e004) · 추가 자료 없음
- [E005 — 시간 집계 전략(AvgPool, MaxPool, Attention, TCN, BiLSTM)이 추적 모델 성능과 파라미터 효율성에 미치는 영향은 무엇인가?](#e005) · 추가 자료 없음

## E001

**추적 기반 모델과 동영상 기반 모델의 그룹 활동 인식 성능 및 효율성을 동일한 프로토콜 하에서 비교할 때 어떤 차이가 있는가?**

**비교 설계** · tracking\_vs\_video\_main

**평가 절차** · 동일한 데이터 분할, 교차 엔트로피 손실, 클래스당 에포크당 4,000개 가중 랜덤 샘플링, 균형 정확도와 매크로 F1 보고. 추적 결과는 5개 랜덤 시드 평균±표준편차, 동영상 결과는 단일 실행.

**실험 조건** · 추적(GIN + MaxPool + Positional edges), 동영상(VideoMAEv2-Base 미세조정)

### 핵심 결과

추적 기반 모델(GIN + MaxPool + Positional edges)은 동영상 기반 모델(VideoMAEv2-Base 미세조정)보다 균형 정확도 77.8% 대 60.9% (+16.9pp), 매크로 F1 57.0% 대 50.1% (+6.9pp)로 우수하며, 파라미터 수는 180K 대 86.3M(479배 적음), 학습 시간은 4 GPU 시간 대 28 GPU 시간(7배 빠름)이다. 추적 모델은 10개 클래스 중 9개에서 동영상 모델보다 균형 정확도가 높으며, 특히 GOAL, HIGH PASS, OUT 등 희귀 클래스에서 큰 격차를 보인다. HEADER 클래스만 동영상 모델이 약간 우세(66.3% 대 65.2%)하다. 파라미터 수 대비 성능 효율성에서도 추적 모델이 현저히 우수하다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **Loss function** · Cross-entropy (shared) · p005\_b009, p006\_b007, p006\_b008
- **Weighted random sampling per class per epoch** · 4,000 samples (shared) · p005\_b013, p006\_b007
- **Data augmentation for tracking** · team flip, spatial flips, temporal jittering (shared) · p006\_b007
- **Data augmentation for video** · horizontal flip, color jitter (shared) · p006\_b007
- **Gradient clipping max norm** · 1.0 (shared) · p006\_b007
- **Primary metrics** · balanced accuracy, macro F1 (shared) · p006\_b007
- **Hardware** · single V100 GPU (shared) · p005\_b013, p006\_b009
- **Backbone** · 20-layer DeepGCN with GIN layers (추적(GIN + MaxPool + Positional edges)) · p005\_b013, p006\_b009
- **Node feature dimension** · 8 (추적(GIN + MaxPool + Positional edges)) · p005\_b013
- **Node embedding dimension** · 128 (추적(GIN + MaxPool + Positional edges)) · p005\_b013
- **Temporal aggregation** · MaxPool (추적(GIN + MaxPool + Positional edges)) · p005\_b013, p006\_b009
- **Edge connectivity** · positional role-based (추적(GIN + MaxPool + Positional edges)) · p005\_b013, p006\_b009
- **Classifier** · two-layer MLP (hidden 256, output 10) (추적(GIN + MaxPool + Positional edges)) · p005\_b013
- **Parameters** · 180K (추적(GIN + MaxPool + Positional edges)) · p006\_b000, p006\_b001, p006\_b002
- **Optimizer** · Adam (추적(GIN + MaxPool + Positional edges)) · p005\_b013
- **Learning rate** · 10^-3 (추적(GIN + MaxPool + Positional edges)) · p005\_b013
- **Scheduler** · ReduceLROnPlateau (추적(GIN + MaxPool + Positional edges)) · p005\_b013
- **Batch size** · 32 (추적(GIN + MaxPool + Positional edges)) · p005\_b013
- **Random seeds** · 5 (mean ± std reported) (추적(GIN + MaxPool + Positional edges)) · p006\_b009, p006\_b012
- **Backbone** · VideoMAEv2-Base (동영상(VideoMAEv2-Base 미세조정)) · p005\_b013, p006\_b000, p006\_b001, p006\_b002
- **Training regime** · end-to-end finetuned (동영상(VideoMAEv2-Base 미세조정)) · p005\_b013
- **Classifier** · two-layer MLP (hidden 512, output 10) (동영상(VideoMAEv2-Base 미세조정)) · p005\_b013
- **Parameters** · 86.3M (동영상(VideoMAEv2-Base 미세조정)) · p006\_b000, p006\_b001, p006\_b002
- **Optimizer** · AdamW (동영상(VideoMAEv2-Base 미세조정)) · p005\_b013
- **Weight decay** · 10^-4 (동영상(VideoMAEv2-Base 미세조정)) · p005\_b013
- **Batch size** · 8 (동영상(VideoMAEv2-Base 미세조정)) · p005\_b013
- **Learning rate** · 5 × 10^-5 (동영상(VideoMAEv2-Base 미세조정)) · p005\_b013
- **Random seeds** · 1 (single run) (동영상(VideoMAEv2-Base 미세조정)) · p006\_b009, p006\_b012

</details>

### 이 실험이 뒷받침하는 주장

- **추적 모델(GIN + MaxPool + Positional edges)이 동영상 모델(VideoMAEv2-Base 미세조정)보다 균형 정확도와 매크로 F1에서 우수하며, 파라미터 수와 학습 시간도 훨씬 적다.**
  - 추적 모델이 성능과 효율성 모두에서 동영상 모델을 앞섬.
  - Table 2와 본문 5.2절에서 추적 모델은 균형 정확도 77.8%, 매크로 F1 57.0%, 파라미터 180K, 학습 시간 4 GPU 시간을 기록한 반면, 동영상 모델은 균형 정확도 60.9%, 매크로 F1 50.1%, 파라미터 86.3M, 학습 시간 28 GPU 시간을 기록했다. 추적 모델이 균형 정확도 16.9pp, 매크로 F1 6.9pp 우세하며 파라미터는 479배 적고 학습 시간은 7배 짧다. · p006\_b000, p006\_b001, p006\_b002, p006\_b005, p006\_b009, p006\_b012
- **추적 모델이 10개 클래스 중 9개에서 동영상 모델보다 균형 정확도가 높으며, 특히 GOAL, HIGH PASS, OUT 등 희귀 클래스에서 격차가 크다.**
  - 추적 모델이 대부분의 클래스에서 우세하며, 특히 공간적으로 독특한 이벤트에서 강점을 보임.
  - Figure 4와 본문 5.2절에서 추적 모델은 GOAL(73.3% vs 16.7%), HIGH PASS(83.3% vs 41.7%), OUT(94.2% vs 75.8%) 등에서 큰 차이로 우세하며, HEADER만 동영상 모델이 약간 우세(66.3% vs 65.2%)하다. · p006\_b009, p006\_b012, p007\_b000, p007\_b001, p007\_b002, p007\_b003, p007\_b004, p007\_b005, p007\_b006, p007\_b007, p007\_b008, p007\_b009, p007\_b010, p007\_b011, p007\_b012, p007\_b013, p007\_b014, p007\_b015, p007\_b016
- **파라미터 수 대비 성능 효율성에서 추적 모델이 동영상 모델보다 월등하다.**
  - 추적 모델이 파라미터 효율성에서 현저히 우수함.
  - Figure 5와 6절에서 추적 모델(174K\~421K 파라미터)은 동영상 모델(86.3M 파라미터)보다 200\~479배 적은 파라미터로도 더 높은 균형 정확도를 달성함. · p008\_b000, p008\_b001, p008\_b002, p008\_b003, p008\_b004, p008\_b005, p008\_b006, p008\_b007, p008\_b008, p008\_b009, p008\_b010, p008\_b011, p008\_b012, p008\_b013, p008\_b014, p008\_b015, p008\_b016, p008\_b017, p008\_b018, p008\_b019, p008\_b020, p008\_b021, p008\_b022, p008\_b023, p008\_b024, p008\_b025, p008\_b026, p008\_b027, p008\_b028, p008\_b029

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 동영상 모델 결과의 변동성 정보 부재.
  - 동영상 모델 결과는 단일 실행(single run)으로 보고되었으며, 추적 모델은 5개 랜덤 시드 평균±표준편차로 보고되어 통계적 유의성 비교에 제한이 있음.
- **해석 범위** · 단일 데이터셋 및 분할에 국한된 평가.
  - 비교는 SoccerNet-GAR 데이터셋의 테스트 매치 분할(10개 매치, 13,689 이벤트)에 한정됨.

## E002

**동영상 백본 아키텍처(VideoMAE-B vs VideoMAEv2-B)와 학습 방식(고정 vs 미세조정)이 성능에 미치는 영향은 무엇인가?**

**비교 설계** · video\_backbone\_ablation

**평가 절차** · Table 3 아블레이션. 동일 데이터 프로토콜, 두 백본 × 두 학습 체제. 균형 정확도와 매크로 F1 보고.

**실험 조건** · VideoMAE-B 고정, VideoMAE-B 미세조정, VideoMAEv2-B 고정, VideoMAEv2-B 미세조정

### 핵심 결과

고정 백본 중 VideoMAEv2-B(49.3% 균형 정확도, 30.7% 매크로 F1)가 VideoMAE-B(34.6%, 20.6%)보다 우수하다. 미세조정 시 VideoMAE-B는 55.2%/49.4%로 +20.6 pp 향상, VideoMAEv2-B는 60.9%/50.1%로 +11.6 pp 향상하며, 전체 최고 성능은 VideoMAEv2-B 미세조정(60.9% 균형 정확도, 50.1% 매크로 F1)이다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **데이터셋 분할** · SoccerNet-GAR 검증/테스트 분할 (shared) · p006\_b006, p006\_b007, p006\_b011
- **평가 지표** · 균형 정확도, 매크로 F1 (shared) · p006\_b007
- **클래스 가중치 랜덤 샘플링** · 4,000 샘플/클래스/에폭 (shared) · p005\_b013
- **비디오 데이터 증강** · 수평 플립, 컬러 지터 (shared) · p006\_b007
- **그래디언트 클리핑** · 1.0 최대 노름 (shared) · p006\_b007
- **옵티마이저** · AdamW (shared) · p005\_b013
- **가중치 감쇠** · 10^-4 (shared) · p005\_b013
- **클래서파이어** · 두 층 MLP (은닉 차원 512, 출력 차원 10) (shared) · p006\_b000, p006\_b003, p006\_b004
- **파라미터 수** · 86.3M M (shared) · p006\_b000
- **GPU** · 단일 V100 (shared) · p005\_b013
- **실행 횟수** · 단일 실행 (비디오 결과) 회 (shared) · p006\_b007
- **배치 크기** · 64 (VideoMAE-B 고정) · p005\_b013
- **학습률** · 10^-4 (VideoMAE-B 고정) · p005\_b013
- **배치 크기** · 16 (VideoMAE-B 미세조정) · p005\_b013
- **학습률** · 10^-4 (VideoMAE-B 미세조정) · p005\_b013
- **배치 크기** · 64 (VideoMAEv2-B 고정) · p005\_b013
- **학습률** · 10^-4 (VideoMAEv2-B 고정) · p005\_b013
- **배치 크기** · 8 (VideoMAEv2-B 미세조정) · p005\_b013
- **학습률** · 5 × 10^-5 (VideoMAEv2-B 미세조정) · p005\_b013

</details>

### 이 실험이 뒷받침하는 주장

- **Table 3 아블레이션에서 VideoMAEv2-B가 고정/미세조정 두 체제 모두에서 최고 성능을 달성하며, 미세조정이 두 백본 모두에 실질적 이득을 준다 (VideoMAE-B +20.6 pp, VideoMAEv2-B +11.6 pp).**
  - 표 3의 네 조건 결과가 모두 명시적으로 보고됨.
  - 고정 상태에서 VideoMAEv2-B(49.3%)가 VideoMAE-B(34.6%)보다 우수하고, 미세조정 시 VideoMAEv2-B(60.9%)가 VideoMAE-B(55.2%)보다 높다. 미세조정 이득은 VideoMAE-B가 +20.6 pp, VideoMAEv2-B가 +11.6 pp로 더 큰 폭이다. 이는 저자의 주장과 일치하며, 표 3 수치로 직접 뒷받침된다. · p006\_b003, p006\_b004, p006\_b006, p006\_b011

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 비디오 결과는 계산 제약으로 단일 실행에서 나온다고 명시됨.
  - 표 3 결과는 단일 실행(single run)만 보고되며, 추적 모델과 달리 표준편차가 제공되지 않아 재현성/변동성 평가가 제한된다.

## E003

**그래프 컨볼루션 연산자(GIN, GraphConv, EdgeConv, GATv2, GEN, GraphSAGE)가 추적 기반 모델 성능에 미치는 영향은 무엇인가?**

**비교 설계** · graph\_layer\_ablation

**평가 절차** · Table 4 아블레이션. 모든 모델은 MaxPool 시간 집계와 포지션얼 에지 사용, 20층 DeepGCN. 평균±표준편차 보고.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · SoccerNet-GAR 테스트 분할, 5개 랜덤 시드, MaxPool 시간 집계, 포지션얼 에지, 20층 DeepGCN, 잔차 연결, 레이어 정규화

### 핵심 결과

GIN이 6개 그래프 컨볼루션 연산자 중에서 균형 정확도(77.8±0.7%)와 매크로 F1(57.0±0.9%) 모두에서 최고 성능을 기록하며 분산도 가장 낮았다. GraphConv(76.3±1.1%)와 GraphSAGE(75.9±1.1%)는 유사한 정확도를 보였으나 파라미터 수가 각각 174K와 421K로 더 많았다. GEN(72.8±3.0%, 341K)은 중간 성능을 보였다. EdgeConv(55.6±12.1%)와 GATv2(61.8±5.4%)는 정확도가 현저히 낮고 분산이 컸다. 모든 모델은 MaxPool 시간 집계와 포지션얼 에지를 사용한 20층 DeepGCN 아키텍처로 평가되었다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **시간 집계** · MaxPool (shared) · p006\_b011, p007\_b021
- **에지 연결 방식** · 포지션얼 에지 (Positional edges) (shared) · p006\_b011, p007\_b021
- **아키텍처** · 20층 DeepGCN, 잔차 연결, 레이어 정규화 (shared) · p006\_b011, p007\_b021
- **노드 특성 차원** · 8차원 입력 특성을 128차원 임베딩으로 투영 (shared) · p005\_b013, p006\_b012
- **분류기** · 2층 MLP (은닉 차원 256, 출력 차원 10) (shared) · p005\_b013, p006\_b012
- **평가 데이터셋** · SoccerNet-GAR 테스트 분할 (shared) · p006\_b012, p007\_b021
- **랜덤 시드 수** · 5 (shared) · p006\_b012, p007\_b021
- **결과 보고 방식** · 평균 ± 표준편차 (shared) · p006\_b012, p007\_b021
- **그래프 컨볼루션 연산자** · GraphConv (GraphConv) · p007\_b017, p007\_b018
- **파라미터 수** · 174K (GraphConv) · p007\_b017, p007\_b018
- **그래프 컨볼루션 연산자** · EdgeConv (EdgeConv) · p007\_b017, p007\_b018
- **파라미터 수** · 174K (EdgeConv) · p007\_b017, p007\_b018
- **그래프 컨볼루션 연산자** · GATv2 (GATv2) · p007\_b017, p007\_b018
- **파라미터 수** · 177K (GATv2) · p007\_b017, p007\_b018
- **그래프 컨볼루션 연산자** · GIN (GIN) · p007\_b017, p007\_b018
- **파라미터 수** · 180K (GIN) · p007\_b017, p007\_b018
- **그래프 컨볼루션 연산자** · GEN (GEN) · p007\_b017, p007\_b018
- **파라미터 수** · 341K (GEN) · p007\_b017, p007\_b018
- **그래프 컨볼루션 연산자** · GraphSAGE (GraphSAGE) · p007\_b017, p007\_b018
- **파라미터 수** · 421K (GraphSAGE) · p007\_b017, p007\_b018
- **최적화기** · Adam (shared) · p005\_b013
- **학습률** · 10^-3 (shared) · p005\_b013
- **스케줄러** · ReduceLROnPlateau (shared) · p005\_b013
- **배치 크기** · 32 (shared) · p005\_b013
- **클래스당 샘플링 수** · 4,000 (shared) · p005\_b013
- **그래디언트 클리핑** · 최대 노름 1.0 (shared) · p006\_b007
- **데이터 증강 (추적)** · 팀 플립, 공간 플립, 시간 지터링 (shared) · p006\_b007
- **누락 엔티티 처리** · 센티널 좌표 (-2.0, 정규화 후), 그래프 메시지 전달에서 제외 (shared) · p005\_b014
- **GPU** · 단일 V100 (shared) · p005\_b013

</details>

### 이 실험이 뒷받침하는 주장

- **GIN이 6개 그래프 컨볼루션 연산자 중에서 균형 정확도(77.8±0.7%)와 매크로 F1(57.0±0.9%) 모두에서 최고 성능을 기록하며 분산도 가장 낮다.**
  - GIN: 77.8±0.7% 균형 정확도, 57.0±0.9% 매크로 F1, 180K 파라미터
  - Table 4 결과는 GIN이 모든 여섯 연산자 중에서 두 지표 모두 최고 평균과 가장 낮은 표준편차를 보임을 나타낸다. 이는 p006\_b011의 본문 주장과 일치한다. · p007\_b017, p007\_b018, p007\_b019, p007\_b020, p006\_b011
- **GraphConv와 GraphSAGE는 GIN과 비교할 만한 성능을 보이지만 파라미터가 더 많다(각각 174K, 421K).**
  - GraphConv: 76.3±1.1% 균형 정확도, 56.5±1.8% 매크로 F1, 174K 파라미터; GraphSAGE: 75.9±1.1% 균형 정확도, 56.9±1.7% 매크로 F1, 421K 파라미터
  - GraphConv(76.3±1.1%)와 GraphSAGE(75.9±1.1%)는 GIN(77.8±0.7%)과 유사한 정확도를 보이나 파라미터 수는 각각 174K와 421K로 더 많다. 이는 p006\_b011의 본문 설명과 일치한다. · p007\_b017, p007\_b018, p007\_b019, p007\_b020, p006\_b011
- **더 표현력이 풍부한 연산자인 EdgeConv와 GATv2는 정확도가 낮고 분산이 더 높다.**
  - EdgeConv: 55.6±12.1% 균형 정확도, 35.3±11.9% 매크로 F1, 174K 파라미터; GATv2: 61.8±5.4% 균형 정확도, 42.7±4.5% 매크로 F1, 177K 파라미터
  - EdgeConv(55.6±12.1%, 35.3±11.9%)와 GATv2(61.8±5.4%, 42.7±4.5%)는 GIN보다 현저히 낮은 균형 정확도와 매크로 F1을 기록하며, 특히 EdgeConv는 매우 큰 표준편차를 보인다. 이는 p006\_b011의 본문 주장과 일치한다. · p007\_b017, p007\_b018, p007\_b019, p007\_b020, p006\_b011
- **GEN은 경쟁력 있는 성능(72.8%)을 보이지만 GIN보다 1.9배 더 많은 파라미터(341K)를 요구한다.**
  - GEN: 72.8±3.0% 균형 정확도, 54.7±3.1% 매크로 F1, 341K 파라미터
  - GEN은 72.8±3.0% 균형 정확도, 54.7±3.1% 매크로 F1, 341K 파라미터로 GIN보다 성능이 낮고 파라미터가 약 1.9배 많다. 이는 p006\_b011의 본문 설명과 일치한다. · p007\_b017, p007\_b018, p007\_b019, p007\_b020, p006\_b011

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 그래프 레이어 아블레이션에 특화된 훈련 설정(학습률, 배치 크기, 에포크 등)이 누락되어 있다.
  - Table 4는 각 연산자의 파라미터 수를 보고하지만, 이 아블레이션에 특화된 훈련 하이퍼파라미터(학습률, 배치 크기, 에포크 등)는 명시되지 않았다. 5페이지의 공통 훈련 프로토콜(Adam, LR=10^-3, BS=32 등)이 이 실험에도 적용되는지는 명시적으로 확인되지 않는다.
- **해석 범위** · 통계적 유의성 검정이나 신뢰구간이 보고되지 않아 성능 차이의 통계적 확실성을 판단할 수 없다.
  - 모든 결과는 SoccerNet-GAR 테스트 분할에서 5개 랜덤 시드로 평균±표준편차만 보고되며, 신뢰구간이나 통계적 유의성 검정 결과는 제공되지 않는다.
- **미확인 사항** · 그래프 레이어 아블레이션에 적용된 구체적인 훈련 하이퍼파라미터가 불분명하다.
  - Table 4의 각 모델이 공통 훈련 프로토콜(Adam, LR=10^-3, BS=32, ReduceLROnPlateau 등)을 그대로 따르는지, 아니면 그래프 레이어 종류에 따라 별도로 조정되었는지가 명시되지 않았다.

### 추가 확인이 필요한 사항

- Table 4 아블레이션에 특화된 훈련 하이퍼파라미터(학습률, 배치 크기, 에포크 수 등)가 5페이지 공통 프로토콜과 동일한지 명시되지 않음
- 통계적 유의성 검정이나 신뢰구간이 보고되지 않음

## E004

**그래프 에지 연결 방식(포지션얼, 완전 연결, 거리 기반, KNN, 볼 중심 변형, 에지 없음)이 추적 모델 성능에 미치는 영향은 무엇인가?**

**비교 설계** · edge\_connectivity\_ablation

**평가 절차** · Table 5 아블레이션. 모든 모델은 GIN 백본과 MaxPool 시간 집계 사용. 평균±표준편차 보고.

**추가 자료 없음** · 현재까지의 분석입니다.

**실험 조건** · SoccerNet-GAR 테스트 분할, 5개 랜덤 시드, GIN 백본, MaxPool 시간 집계

### 핵심 결과

포지션얼 에지 연결이 균형 정확도 77.8±0.7%, 매크로 F1 57.0±0.9%로 7가지 연결 방식 중 최고 성능을 기록했으며, 두 번째로 좋은 완전 연결(71.4±2.4% / 49.8±1.6%)보다 각각 +6.4%p, +7.2%p 높았다. 무에지(68.9±2.7% / 47.0±3.1%)와 모든 기하학적 변형(볼 거리 r=20m: 68.6±1.0% / 45.3±1.3%; 볼 KNN k=8: 67.0±0.9% / 45.9±1.0%; 거리 r=15m: 68.0±1.1% / 45.4±1.3%; KNN k=8: 66.7±1.4% / 46.4±1.6%)는 66.7%\~71.4% 범위로 클러스터링되어, 부적절한 에지는 독립 노드 처리보다 거의 이득이 없음을 시사한다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **데이터셋 분할** · SoccerNet-GAR 테스트 분할 (shared) · p007\_b020, p007\_b021, p007\_b027
- **랜덤 시드 수** · 5 (shared) · p007\_b020, p007\_b021, p007\_b027
- **백본 아키텍처** · 20-layer DeepGCN with GIN layers (shared) · p005\_b013, p007\_b020, p007\_b021
- **시간 집계** · MaxPool (shared) · p005\_b013, p007\_b020, p007\_b021
- **파라미터 수** · 180K (shared) · p005\_b013, p007\_b020, p007\_b021
- **노드 특성 차원** · 8 (shared) · p005\_b013, p007\_b020, p007\_b021
- **노드 임베딩 차원** · 128 (shared) · p005\_b013, p007\_b020, p007\_b021
- **클래서 hidden dimension** · 256 (shared) · p005\_b013, p007\_b020, p007\_b021
- **클래서 출력 차원** · 10 (shared) · p005\_b013, p007\_b020, p007\_b021
- **옵티마이저** · Adam (shared) · p005\_b013
- **학습률** · 10^-3 (shared) · p005\_b013
- **학습률 스케줄러** · ReduceLROnPlateau (shared) · p005\_b013
- **배치 크기** · 32 (shared) · p005\_b013
- **클래스당 에포크 샘플 수** · 4,000 (shared) · p005\_b013
- **그래디언트 클리핑 최대 노름** · 1.0 (shared) · p005\_b013
- **데이터 증강 (추적)** · 팀 플립, 공간 플립, 시간 지터링 (shared) · p005\_b013
- **누락 엔티티 처리** · 센티널 좌표 (-2.0, 정규화 후) 및 그래프 메시지 전달에서 제외 (shared) · p005\_b010, p005\_b012
- **에지 연결 방식** · 에지 없음 (독립 노드 처리) (No Edges) · p005\_b010, p007\_b020
- **에지 연결 방식** · 완전 연결 (모든 노드 연결) (Fully Connected) · p005\_b010, p007\_b020
- **에지 연결 방식** · 볼 중심 거리 기반 (반경 r=20m) (Ball Distance (r=20m)) · p005\_b010, p007\_b020
- **에지 연결 방식** · 볼 중심 KNN (k=8) (Ball KNN (k=8)) · p005\_b010, p007\_b020
- **에지 연결 방식** · 거리 기반 (반경 r=15m) (Distance (r=15m)) · p005\_b010, p007\_b020
- **에지 연결 방식** · KNN (k=8) (KNN (k=8)) · p005\_b010, p007\_b020
- **에지 연결 방식** · 포지션얼 (전술 역할 기반: 골키퍼-수비수-미드필더-포워드 인접 라인 연결, 볼은 모든 엔티티에 연결) (Positional) · p005\_b012, p007\_b020

</details>

### 이 실험이 뒷받침하는 주장

- **Table 5 캡션과 본문(p007\_b027)은 포지션얼 에지가 모든 대안을 두 지표에서 실질적으로 앞선다고 주장하며, 두 번째로 좋은 에지 타입(완전 연결)보다 균형 정확도 +6.4%p, F1 +7.2%p 높다고 명시한다.**
  - 포지션얼 에지가 균형 정확도 77.8±0.7%, 매크로 F1 57.0±0.9%로 최고 성능을 기록했고, 완전 연결이 71.4±2.4% / 49.8±1.6%로 두 번째로 높았다.
  - 실험 결과는 이 주장을 직접 뒷받침한다. 포지션얼(77.8±0.7% / 57.0±0.9%)은 완전 연결(71.4±2.4% / 49.8±1.6%)보다 각각 +6.4%p, +7.2%p 높으며, 모든 기하학적 변형과 무에지 조건보다도 월등히 높다. 단, 표준편차 범위 내에서는 완전 연결과 일부 기하학적 변형 간 차이가 유의미하지 않을 수 있으므로 '실질적 우위'는 평균 기준의 상대적 비교로 한정해야 한다. · p007\_b020, p007\_b021, p007\_b027

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 5에 평균±표준편차만 제시됨.
  - 표준편차만 보고되고 유의성 검정(p-value, 신뢰구간 등)은 보고되지 않아 조건 간 성능 차이의 통계적 유의성을 판단할 수 없다.
- **해석 범위** · 아블레이션은 GIN 백본과 MaxPool 시간 집계를 고정한 상태에서 에지 연결 방식만 변경함.
  - 결과는 SoccerNet-GAR 데이터셋과 GIN+MaxPool 고정 조건에서만 얻어진 것으로, 다른 데이터셋이나 백본/집계 조합으로 일반화하기 어렵다.
- **미확인 사항** · p007\_b028의 텍스트가 불완전함.
  - 본문 마지막 문장(p007\_b028)이 'posi-'에서 잘려 있어 기하학적 에지가 판별 구조를 희석시킨다는 주장의 완전한 문맥을 확인할 수 없다.

### 추가 확인이 필요한 사항

- p007\_b028 본문이 단절되어 기하학적 에지 해석의 완전한 문맥을 확인할 수 없음
- 조건 간 성능 차이의 통계적 유의성(p-value 등) 미보고

## E005

**시간 집계 전략(AvgPool, MaxPool, Attention, TCN, BiLSTM)이 추적 모델 성능과 파라미터 효율성에 미치는 영향은 무엇인가?**

**비교 설계** · temporal\_aggregation\_ablation

**평가 절차** · Table 6 아블레이션. 모든 모델은 GIN 백본과 포지션얼 에지 사용, 4.5초 관측 창. 평균±표준편차 보고.

**추가 자료 없음** · 현재까지의 분석입니다.

**실험 조건** · 시간 집계 전략: AvgPool, MaxPool, Attention, TCN, BiLSTM

### 핵심 결과

MaxPool이 균형 정확도 77.8±0.7%로 가장 높으며 파라미터도 180K로 가장 효율적이다. Attention(77.3±0.9%, 197K)과 TCN(75.5±0.3%, 205K)은 균형 정확도는 낮지만 매크로 F1은 각각 58.3±1.2%, 58.4±0.6%로 MaxPool(57.0±0.9%)을 소폭 상회한다. BiLSTM은 350K 파라미터로 가장 비효율적이며 성능도 75.3±2.6% 균형 정확도, 57.9±1.0% F1로 낮다. AvgPool은 66.6±0.9% 균형 정확도로 가장 낮다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **Backbone** · GIN (shared) · p005\_b009, p005\_b013, p006\_b007, p007\_b026, p008\_b018
- **Edge connectivity** · Positional edges (shared) · p007\_b026, p008\_b018
- **Observation window** · 4.5 seconds (shared) · p008\_b018
- **Optimizer** · Adam (shared) · p005\_b013
- **Learning rate** · 10^-3 (shared) · p005\_b013
- **Scheduler** · ReduceLROnPlateau (shared) · p005\_b013
- **Batch size** · 32 (shared) · p005\_b013
- **Weighted random sampling** · 4,000 samples per class per epoch (shared) · p005\_b013
- **Data augmentation (tracking)** · team flip, spatial flips, temporal jittering (shared) · p006\_b007
- **Gradient clipping** · 1.0 max norm (shared) · p006\_b007
- **Metrics** · balanced accuracy, macro F1 (shared) · p006\_b007, p007\_b026
- **Random seeds** · 5 (shared) · p007\_b026
- **Temporal aggregation strategy** · AvgPool, MaxPool, Attention, TCN, BiLSTM (varied) · p007\_b025, p007\_b026, p008\_b018

</details>

### 이 실험이 뒷받침하는 주장

- **MaxPool achieves the highest balanced accuracy while Attention and TCN achieve higher macro F1; simple temporal pooling remains competitive with learnable alternatives.**
  - MaxPool: 77.8±0.7% Bal. Acc., 57.0±0.9% F1, 180K 파라미터; Attention: 77.3±0.9% Bal. Acc., 58.3±1.2% F1, 197K 파라미터; TCN: 75.5±0.3% Bal. Acc., 58.4±0.6% F1, 205K 파라미터
  - Table 6 결과는 MaxPool이 균형 정확도 77.8%로 가장 높고, Attention(58.3%)과 TCN(58.4%)이 매크로 F1에서 MaxPool(57.0%)을 소폭 상회함을 보여준다. 이는 단순 풀링이 학습 가능한 대안과 경쟁력 있음을 지지한다. · p007\_b025, p007\_b026, p008\_b018, p008\_b026
- **TCN, Attention, and BiLSTM yield slightly higher macro F1 scores despite lower overall balanced accuracy; learnable temporal modules better balance per-class recall.**
  - TCN: 75.5±0.3% Bal. Acc., 58.4±0.6% F1; Attention: 77.3±0.9% Bal. Acc., 58.3±1.2% F1; BiLSTM: 75.3±2.6% Bal. Acc., 57.9±1.0% F1
  - 논문 본문은 TCN(58.4%), Attention(58.3%), BiLSTM(57.9%)이 MaxPool(57.0%)보다 매크로 F1이 약간 높다고 명시하며, 이는 전체 균형 정확도는 낮더라도 클래스 간 리콜 균형이 더 나음을 시사한다. · p008\_b026
- **MaxPool is retained as default temporal aggregation for its simplicity, parameter efficiency, and strong balanced accuracy.**
  - MaxPool: 77.8±0.7% Bal. Acc., 57.0±0.9% F1, 180K 파라미터
  - 저자는 MaxPool을 단순성, 파라미터 효율성(180K), 강한 균형 정확도(77.8%)를 이유로 기본값으로 유지한다고 명시한다. · p008\_b026
- **Tracking modality backbone has room for improvement; exploring more expressive temporal and spatio-temporal architectures is a promising direction.**
  - BiLSTM: 350K 파라미터, 75.3±2.6% Bal. Acc., 57.9±1.0% F1; TCN: 205K 파라미터, 75.5±0.3% Bal. Acc., 58.4±0.6% F1
  - 학습 가능한 모듈의 경쟁적 F1 향상에도 불구하고 전체 균형 정확도가 낮아, 추적 모델 백본에 개선 여지가 있다고 결론짓는다. · p008\_b026

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 6는 파라미터 수와 평균±표준편차만 보고하며, 학습 가능한 집계 모듈의 내부 설정은 명시하지 않는다.
  - Attention, TCN, BiLSTM의 구체적 하이퍼파라미터(예: Attention 헤드 수, TCN 커널 크기/확장, BiLSTM 은닉 차원/층 수)는 표에 보고되지 않아 재현이 제한적이다.
- **해석 범위** · Table 6 캡션과 본문은 모든 모델이 GIN 백본과 포지션얼 에지를 사용하며 4.5초 관측 창을 따른다고 명시한다.
  - 결과는 SoccerNet-GAR 테스트 분할, GIN 백본, 포지션얼 에지, 4.5초 관측 창 조건에 한정되며 다른 백본이나 에지 유형으로 일반화할 수 없다.
- **미확인 사항** · BiLSTM은 75.3±2.6% 균형 정확도로 다른 조건 대비 표준편차가 현저히 크다.
  - 표준편차가 큰 BiLSTM(±2.6% 균형 정확도)의 성능 변동 원인(시드 민감성, 학습 불안정 등)은 논문에서 설명되지 않았다.

### 추가 확인이 필요한 사항

- Attention, TCN, BiLSTM의 구체적 아키텍처 하이퍼파라미터(헤드 수, 커널 크기, 은닉 차원 등)가 보고되지 않음
- BiLSTM의 높은 표준편차(±2.6%) 원인 미상

## 논문 분석 범위와 한계

- 부록(appendix)에 독립적으로 실행된 추가 실험이나 휴먼 연구, 직접 표현 분석이 텍스트에 명시되지 않아 누락 가능성 있음. Figure 4의 클래스별 결과와 Figure 5의 파라미터-정확도 산점도는 Table 2 및 아블레이션과 동일한 실행에서 파생된 보조 뷰로 처리함.

---

이 보고서는 Agent가 PDF에서 추출한 분석입니다. 완료 상태는 처리 진행도를 뜻합니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
