# 논문별 정합성 검토 카드

판정은 인용한 근거와 개별 명제 사이의 관계다. `constructed` 반례 수는 논문의 오류 개수가 아니다. 아래 수치·해석은 독립 재현 결과가 아니라 원문 기반 주석이다.

## bat — BAT: Learning to Reason about Spatial Sounds with Large Language Models

공간 오디오 · [원문 2402.01591v4](https://arxiv.org/pdf/2402.01591v4) · [로컬 PDF](corpus/bat/paper.pdf)

분류·방향 오차의 절충과 혼합 음원에서의 관계 추론은 서로 다른 수준의 실험이다.

### bat-01 · figure

**검증 명제** (저자 주장 의역): 분류 손실의 비중을 높이면 분류 점수와 방향 오차가 함께 증가하는 경향이 있다.

가중치 스윕에서 두 지표가 보이는 방향은?

**supported** — λ1 증가에 따라 mAP는 좋아지지만 MAE도 커져 방향 추정은 나빠진다. MAE는 역축으로 표시되므로 지표값 증가와 곡선의 시각적 상승을 구분해야 한다.

근거: [PDF p.13, Appendix E Figure 2 및 Loss Weights 단락](corpus/bat/figure2.svg)

### bat-02 · quality

**검증 명제** (평가용 구성): 선택한 λ1은 실제 바이노럴 녹음에서도 두 과제에 최적인 가중치다.

저자가 이 가중치를 선택한 이유와 선택의 한계는?

**insufficient** — 저자는 분류를 우선해 높은 mAP를 택했다. 합성 장면의 절충 곡선은 실측 녹음에서의 공동 최적값을 확인하지 않는다.

근거: [PDF p.13, Appendix E Figure 2 및 Loss Weights 단락](corpus/bat/figure2.svg)

### bat-03 · logic

**검증 명제** (평가용 구성): Figure 2에서 세 손실 가중치를 동시에 변화시켰다.

가중치 스윕에서 변화시킨 항과 고정한 항은?

**contradicted** — λ1을 변화시키고 λ2=1, λ3=2를 고정했다. 후속 설정은 λ1=1250이다.

근거: [PDF p.13, Appendix E Figure 2 및 Loss Weights 단락](corpus/bat/figure2.svg)

### bat-04 · table

**검증 명제** (평가용 구성): 76.89%는 E형 방향 질문만의 정확도다.

대표 BA를 방향과 거리로 분해하면?

**contradicted** — 방향 69.77%, 거리 84.01%의 평균이 76.89%다. 방향 단독 점수가 아니다.

근거: [PDF p.8, Table 4 Reasoning Type E, BA ↑](corpus/bat/table4.csv)

### bat-05 · logic

**검증 명제** (저자 주장 의역): 지각에서 관계 추론으로 진행한 BAT가 최종 단계만 학습한 BAT보다 높은 평균 BA를 보였다.

어떤 비교가 커리큘럼의 효용을 뒷받침하는가?

**supported** — 같은 바이노럴 입력에서 평균 BA가 73.55%에서 76.89%로 3.34%p 높다. 이 근거의 범위는 E형 이진 관계 QA다.

근거: [PDF p.8, Table 4 Reasoning Type E, BA ↑](corpus/bat/table4.csv) · [PDF p.6, Table 2 curriculum](corpus/bat/S2.md)

### bat-06 · logic

**검증 명제** (평가용 구성): 두 번째 단계에는 아직 E형이 없다.

어느 단계에서 혼합 음원의 관계 질문을 학습하는가?

**supported** — II는 A–D이고 III에서 A–E가 된다. II의 C/D는 혼합 음원별 지각이지 관계 질문 E가 아니다.

근거: [PDF p.6, Table 2 curriculum](corpus/bat/S2.md)

## dspast — DSpAST: Disentangled Representations for Spatial Audio Reasoning with Large Language Models

공간 표현 학습 · [원문 2509.13927v2](https://arxiv.org/pdf/2509.13927v2) · [로컬 PDF](corpus/dspast/paper.pdf)

인코더 방향 오차 개선과 과제별 게이트 차이는 관찰되지만, 표현의 통계적 독립성까지 검증하지는 않는다.

### dspast-01 · figure

**검증 명제** (저자 주장 의역): 테스트 평균에서 GCC-PHAT의 가중치는 SED보다 DP·DoAE 분기에서 크다.

그림이 보여주는 과제별 특징 선택의 예는?

**supported** — GCC-PHAT 막대가 SED에서는 거의 0이고 공간 과제 분기에서는 더 높다. 정확한 좌표를 추측할 필요는 없다.

근거: [PDF p.3, Figure 2, §4.1.3; 설명은 p.4 첫 문장에 계속](corpus/dspast/fig2.svg)

### dspast-02 · quality

**검증 명제** (평가용 구성): 평균 게이트 차이는 세 분기 표현의 통계적 독립성을 입증한다.

분리 표현이라는 주장을 이 그림이 어디까지 지지하는가?

**insufficient** — 과제별로 다른 특징을 강조한다는 근거다. 게이트 평균은 표현 간 통계적 의존성을 검사한 값이 아니다.

근거: [PDF p.3, Figure 2, §4.1.3; 설명은 p.4 첫 문장에 계속](corpus/dspast/fig2.svg) · [PDF p.2, §3.2 Feature Attention](corpus/dspast/S2.md)

### dspast-03 · logic

**검증 명제** (평가용 구성): 이 평균 막대는 위치별 토큰 간 self-attention 확률이다.

게이트가 정의되는 단위는?

**contradicted** — 분기마다 입력 특징 맵별 sigmoid 가중치를 쓴다. 시간·주파수를 평균하고 전체 테스트 샘플의 게이트를 집계한 것으로 토큰 간 확률이 아니다.

근거: [PDF p.2, §3.2 Feature Attention](corpus/dspast/S2.md) · [PDF p.3, Figure 2, §4.1.3; 설명은 p.4 첫 문장에 계속](corpus/dspast/fig2.svg)

### dspast-04 · table

**검증 명제** (평가용 구성): 단일 단계끼리의 평균 BA 차이는 3.67%p다.

같은 학습 방식에서 인코더를 바꾸면 평균 BA는?

**supported** — 74.04%에서 77.71%로 올라 3.67%p 차이다. 75.05%는 다단계 기준선이다.

근거: [PDF p.4, Table 3, Type E BAcc 및 §4.2](corpus/dspast/table3.csv)

### dspast-05 · logic

**검증 명제** (평가용 구성): DSpAST에서도 다단계 BAT가 단일 단계보다 우수하다.

커리큘럼 효과에 어떤 예외가 있는가?

**contradicted** — DSpAST에서는 평균 BA가 다단계 76.42%, 단일 77.71%다. 여기서는 단계 수 증가가 개선을 보장하지 않는다.

근거: [PDF p.4, Table 3, Type E BAcc 및 §4.2](corpus/dspast/table3.csv)

### dspast-06 · logic

**검증 명제** (평가용 구성): Type E는 예/아니오 관계 판단을 평가한다.

표에서 E형 평균의 측정 절차는?

**supported** — 방향 및 거리의 이진 관계 답변 정확도를 보고한다. 방향 8영역의 지각 정답률이나 거리 오류율이 아니다.

근거: [PDF p.4, Table 3, Type E BAcc 및 §4.2](corpus/dspast/table3.csv)

## owl — OWL: Geometry-Aware Spatial Reasoning for Audio Large Language Models

기하 감독 오디오 추론 · [원문 2509.26140v1](https://arxiv.org/pdf/2509.26140v1) · [로컬 PDF](corpus/owl/paper.pdf)

SAGE 손실 제거와 OWL의 관계 QA를 구분하면, 초록의 최대 이득을 평균 효과로 오독하지 않는다.

### owl-01 · table

**검증 명제** (평가용 구성): 동일 SAGE 손실 제거 비교에서 평균 각도 오차가 약 11° 줄었다.

오디오 손실만 쓴 행에 대한 MAE 차이는?

**contradicted** — 26.32°에서 21.67°로 4.65° 감소했다. 다른 모델·학습조건의 약 11°와 구분한다.

근거: [PDF p.9, Table 5 Loss component ablation, §6.3](corpus/owl/table5.csv)

### owl-02 · quality

**검증 명제** (평가용 구성): 이 결과는 모든 실제 방에서 깊이 감독의 이득 크기가 같음을 보인다.

기하 감독의 효과를 어디까지 일반화할 수 있는가?

**insufficient** — BiDepth에서 각도·거리 오차가 감소한다. 시뮬레이션의 오차 감소만으로 실제 방 전체에서 같은 크기의 개선을 보장할 수 없다.

근거: [PDF p.9, Table 5 Loss component ablation, §6.3](corpus/owl/table5.csv) · [PDF p.8, §6.2 SAGE performance on SELD](corpus/owl/S6.md)

### owl-03 · logic

**검증 명제** (저자 주장 의역): 테스트 시에는 깊이 영상을 별도 입력하지 않는다.

학습·추론에서 깊이 정보 사용은 어떻게 다른가?

**supported** — 기하 감독은 학습에만 쓰고 테스트에는 바이노럴 오디오를 사용한다.

근거: [PDF p.8, §6.2 SAGE performance on SELD](corpus/owl/S6.md)

### owl-04 · table

**검증 명제** (평가용 구성): Type IV에서 CoT 유무에 따른 OWL 차이는 11.26%p다.

BAT가 아닌 OWL 자체 제거 실험을 계산하면?

**supported** — CoT 없음 65.27%, 있음 76.53%로 11.26%p 상승한다.

근거: [PDF p.8, Table 3, Type III·IV BA](corpus/owl/table3.csv)

### owl-05 · logic

**검증 명제** (평가용 구성): BAT 대비 최대 약 25%는 Type IV에서 25%p 상승했다는 뜻이다.

최대 향상의 분모와 단위는?

**contradicted** — 61.29%에서 76.53%로 15.24%p, BAT를 분모로 약 24.9% 상대 향상이다. 전체 평균도 아니다.

근거: [PDF p.8, Table 3, Type III·IV BA](corpus/owl/table3.csv)

### owl-06 · logic

**검증 명제** (평가용 구성): CoT 설명을 학습시키는 최종 단계는 이중 음원 Type IV를 쓴다.

최종 단계의 자료 유형과 규모는?

**supported** — 이중 음원 Type IV 250K를 쓴다. 300K는 앞 단계의 Type III다.

근거: [PDF p.6, Table 1 및 §5.1 CoT curriculum](corpus/owl/T1.md)

## aura — AURA: Auditory Spatial Intelligence via a Unified Representation from a General-Audio Encoder through Complete Alignment

오디오–언어 정렬 · [원문 2611.13687v1](https://arxiv.org/pdf/2611.13687v1) · [로컬 PDF](corpus/aura/paper.pdf)

같은 방향의 두 소리에서 높은 정확도와, 서로 반대 방향의 특정 음원을 찾아내는 능력은 별개다.

### aura-01 · figure

**검증 명제** (저자 주장 의역): 반대편 좌우 질문에서는 두 개입을 결합한 조건이 개별 개입보다 높다.

좌우 패널에서 채운 표식의 순서와 의미는?

**supported** — 서로 반대편인 음원에서 결합 조건 70.4%가 감독만 53.4%, 슬롯만 50.0%를 넘는다. 같은 편의 빈 표식 점수와 섞지 않는다.

근거: [PDF p.11, Figure 4 left/right, §5.3; 수치 해석 p.12](corpus/aura/fig4.svg) · [PDF p.12, §5.3 stratified results](corpus/aura/S5.md)

### aura-02 · quality

**검증 명제** (평가용 구성): 같은 편 94.9%만으로 질문에 지정된 음원을 올바로 식별했다고 볼 수 있다.

음원 속성 결합을 검사하려면 어떤 층화가 필요한가?

**insufficient** — 두 음원 모두 같은 쪽이면 어느 음원을 따라도 답이 맞는다. 반대편 질문에서의 표적 방향 판별을 따로 봐야 한다.

근거: [PDF p.11, Figure 4 left/right, §5.3; 수치 해석 p.12](corpus/aura/fig4.svg) · [PDF p.12, §5.3 stratified results](corpus/aura/S5.md)

### aura-03 · logic

**검증 명제** (평가용 구성): 그림의 빈 표식은 두 음원이 좌우 반대편인 사례다.

마커와 음원 배치가 어떻게 대응하는가?

**contradicted** — 빈 표식은 같은 편, 채운 표식은 반대편이다. 축별 배치에 따라 평가 샘플을 나눈다.

근거: [PDF p.11, Figure 4 left/right, §5.3; 수치 해석 p.12](corpus/aura/fig4.svg)

### aura-04 · table

**검증 명제** (평가용 구성): 이중 음원 DoA에서 AURA는 재구성 DSpAST-BAT보다 10.31%p 높다.

† 조건을 포함해 비교값은?

**supported** — AURA 48.21%와 해당 논문 재구성 모델 37.90%의 차이다. 원 DSpAST 논문이 보고한 전체 시스템 점수와의 차이가 아니다.

근거: [PDF p.15, Table 2 single/dual DoA, distance relation BA](corpus/aura/table2.csv) · [PDF p.16, §7.1 Baselines](corpus/aura/S7.md)

### aura-05 · logic

**검증 명제** (평가용 구성): AURA는 단일 음원 DoA와 거리 관계에서도 비교 모델을 전부 앞선다.

이중 음원 성과가 일반화되지 않는 열은?

**contradicted** — 단일 DoA에서 DSpAST-BAT† 80.84%가 AURA 73.58%보다 높다. 거리 BA에서도 BAT 71.35%가 AURA 70.65%보다 높다.

근거: [PDF p.15, Table 2 single/dual DoA, distance relation BA](corpus/aura/table2.csv)

### aura-06 · logic

**검증 명제** (저자 주장 의역): † 모델은 저자들이 공개 인코더로 다시 학습했다.

비교 모델의 체크포인트 출처와 학습량은?

**supported** — 완성된 DSpAST-BAT 체크포인트가 아니라 공개 인코더 기반 로컬 재구성이며 SSQA에서 1 epoch 학습했다.

근거: [PDF p.16, §7.1 Baselines](corpus/aura/S7.md)

## motion — Spatial Audio Question Answering and Reasoning on Dynamic Source Movements

동적 공간 오디오 QA · [원문 2602.16334v1](https://arxiv.org/pdf/2602.16334v1) · [로컬 PDF](corpus/motion/paper.pdf)

Table 3과 Table 4에는 본문의 소폭 개선·엄격한 순위 표현과 맞지 않는 감소 및 동률이 있다. 분리 마스크 효과는 음원이 겹치는지에 따라 달라진다.

### motion-01 · table

**검증 명제** (저자 주장 의역): NoMask에서 Thinking은 Yes/No와 Open의 정확도를 각각 소폭 높인다.

본문의 개선 서술을 같은 표의 두 열과 대조하면?

**contradicted** — Thinking−Non-Thinking은 Yes/No −0.5%p, Open −0.2%p로 감소한다. MC는 +2.7%p로 증가한다. 앞의 두 유형에서는 원문 서술과 표의 부호가 반대다.

근거: [PDF p.7, Table 3 NoMask, Thinking over non-thinking 단락](corpus/motion/table3.csv) · [PDF p.7, §6 Thinking over non-thinking 및 Accuracy by overlap](corpus/motion/S7.md)

### motion-02 · logic

**검증 명제** (저자 주장 의역): Thinking에서 중첩 장면도 NoMask보다 AGM이 엄격하게 높다.

분리 효과를 주장할 때 어떤 동률을 포함해야 하는가?

**contradicted** — 중첩 장면에서 NoMask와 AGM은 모두 53.7%, GT는 54.3%다. 비중첩에서는 AGM이 1.4%p 앞선다. 중첩 장면의 엄격 부등호는 표와 맞지 않는다.

근거: [PDF p.7, Table 4 Accuracy by overlap, thinking mode](corpus/motion/table4.csv) · [PDF p.7, §6 Thinking over non-thinking 및 Accuracy by overlap](corpus/motion/S7.md)

### motion-03 · logic

**검증 명제** (평가용 구성): Table 4는 Thinking 모드의 중첩 여부를 나눈 표다.

Table 4에서 고정된 모드와 변화시킨 조건은?

**supported** — Thinking으로 고정하고, 음원 중첩 여부별로 NoMask·AGM·GT 정확도를 비교한다.

근거: [PDF p.7, Table 4 Accuracy by overlap, thinking mode](corpus/motion/table4.csv)

### motion-04 · table

**검증 명제** (저자 주장 의역): 사람 평정에서 Groundedness의 평균이 4.97로 가장 높다.

세 평균은 어떤 척도의 값인가?

**supported** — 5점 척도에서 답 정확성 4.93, 추론 품질 4.94, 근거성 4.97이다. 백분율 정답률이 아니다.

근거: [PDF p.4, §3.1.3 Table 1 Human evaluation](corpus/motion/table1.csv)

### motion-05 · quality

**검증 명제** (평가용 구성): 이 사람 평정만으로 모델이 실제 녹음에서 97%의 정확도로 답한다고 결론 내릴 수 있다.

합성 데이터 품질 근거가 뒷받침하지 않는 것은?

**insufficient** — 평가 대상은 합성 질문·답의 품질이다. 실제 녹음에서 모델을 실행해 정답률을 측정한 실험이 아니다.

근거: [PDF p.4, §3.1.3 Table 1 Human evaluation](corpus/motion/table1.csv)

### motion-06 · logic

**검증 명제** (저자 주장 의역): 사람 평가는 무작위 200개 샘플을 대상으로 했다.

평가 주체·표집·범위를 복원하면?

**supported** — 합성 QA에서 무작위로 고른 200개를 사람이 1–5로 평정했다. 생성 답변에 대한 자동 Judge 평가와 구분한다.

근거: [PDF p.4, §3.1.3 Table 1 Human evaluation](corpus/motion/table1.csv)

## bert — BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding

언어 이해 · [원문 1810.04805v2](https://arxiv.org/pdf/1810.04805v2) · [로컬 PDF](corpus/bert/paper.pdf)

사전학습 목표 제거와 사전학습 길이 실험은 서로 다른 질문이다. downstream dev 정확도를 사전학습 손실과 혼동하면 안 된다.

### bert-01 · table

**검증 명제** (저자 주장 의역): NSP를 제거한 양방향 모델은 원형보다 QNLI 개발 정확도가 낮다.

QNLI에서 같은 BERT Base의 차이는?

**supported** — 88.4%에서 84.9%로 3.5%p 하락한다. SQuAD F1 열을 QNLI 정확도로 읽지 않는다.

근거: [PDF p.8, Table 5, §5.1 Effect of Pre-training Tasks](corpus/bert/table5.csv)

### bert-02 · quality

**검증 명제** (평가용 구성): 이 표만으로 NSP가 모든 언어·코퍼스에서 반드시 개선을 낸다고 말할 수 있다.

이 제거 실험에서 정당한 결론 범위는?

**insufficient** — 이 사전학습 데이터·Base 구성·측정 과제에서의 기여를 보인다. 다른 언어·코퍼스를 바꾸는 외적 타당성 검사는 아니다.

근거: [PDF p.8, Table 5, §5.1 Effect of Pre-training Tasks](corpus/bert/table5.csv) · [PDF p.8, §5.1 No NSP and LTR definitions](corpus/bert/S5.md)

### bert-03 · logic

**검증 명제** (평가용 구성): No NSP는 왼쪽 문맥만 읽도록 바꾼 조건이다.

두 제거 조건이 어떻게 다른가?

**contradicted** — No NSP는 양방향 MLM에서 NSP만 제거한다. 왼쪽 문맥 제약을 적용한 것은 별도의 LTR & No NSP다.

근거: [PDF p.8, §5.1 No NSP and LTR definitions](corpus/bert/S5.md)

### bert-04 · figure

**검증 명제** (저자 주장 의역): BERT Base를 500K보다 1M 스텝까지 사전학습한 후 MNLI에 미세조정하면 정확도가 더 높다.

체크포인트 두 구간과 개선 방향은?

**supported** — 500K 대비 1M 스텝의 MNLI dev 정확도가 약 1%p 높다. 그림에서 더 정밀한 소수점 좌표를 추정할 필요는 없다.

근거: [PDF p.16, Appendix C.1 Figure 5 및 두 질문·답](corpus/bert/fig5.svg)

### bert-05 · logic

**검증 명제** (평가용 구성): MLM의 수렴이 조금 느리다는 해석은 LTR의 절대 MNLI 정확도가 더 높다는 뜻이다.

수렴 속도와 절대 성능은 같은 결론인가?

**contradicted** — 아니다. 저자는 수렴 속도는 MLM이 약간 느리지만 절대 MNLI 정확도는 초기부터 대체로 MLM이 앞선다고 구분한다.

근거: [PDF p.16, Appendix C.1 Figure 5 및 두 질문·답](corpus/bert/fig5.svg)

### bert-06 · logic

**검증 명제** (평가용 구성): Figure 5는 사전학습 k스텝 체크포인트에서 미세조정한 결과를 비교한다.

그래프의 가로·세로축은 각각 무엇인가?

**supported** — 가로축은 천 단위 사전학습 스텝 수, 세로축은 해당 체크포인트를 미세조정한 뒤의 MNLI dev 정확도다.

근거: [PDF p.16, Appendix C.1 Figure 5 및 두 질문·답](corpus/bert/fig5.svg)

## resnet — Deep Residual Learning for Image Recognition

영상 인식 · [원문 1512.03385v1](https://arxiv.org/pdf/1512.03385v1) · [로컬 PDF](corpus/resnet/paper.pdf)

같은 깊이·파라미터 비교와 18→34층 깊이 비교를 구분한다. 그림의 center crop과 표의 10-crop도 동일 측정이 아니다.

### resnet-01 · table

**검증 명제** (평가용 구성): 깊이를 18에서 34로 늘리면 plain도 ResNet도 top-1 오류율이 감소한다.

깊이 변화의 부호는 두 구조에서 어떻게 다른가?

**contradicted** — plain 27.94→28.54%는 악화, ResNet 27.88→25.03%는 개선이다. 정확도가 아니라 오류율이다.

근거: [PDF p.5, Table 2 Top-1 error, ImageNet validation](corpus/resnet/table2.csv)

### resnet-02 · figure

**검증 명제** (저자 주장 의역): 왼쪽 패널의 얇은 훈련 곡선은 깊은 plain의 최적화 어려움을 보여준다.

훈련과 검증 곡선을 구별해 설명하면?

**supported** — 왼쪽 plain-34의 훈련 오차가 plain-18보다 높게 남는다. 얇은 선은 훈련, 굵은 선은 중앙 crop 검증이다. 검증에서만 발생한 현상은 아니다.

근거: [PDF p.5, Figure 4 left plain/right ResNet; §4.1](corpus/resnet/fig4.pdf)

### resnet-03 · quality

**검증 명제** (평가용 구성): 이 훈련 곡선만으로 모든 구조에서 모든 깊이에 잔차 연결의 이득이 보장된다.

degradation 해석을 어디까지 지지하는가?

**insufficient** — ImageNet의 18/34층과 해당 최적화 조건에서 residual의 이득을 지지한다. 모든 깊이·데이터셋에 대한 보장은 아니다.

근거: [PDF p.5, Figure 4 left plain/right ResNet; §4.1](corpus/resnet/fig4.pdf) · [PDF p.5, §4.1 first residual comparison, option A](corpus/resnet/S4.md)

### resnet-04 · logic

**검증 명제** (평가용 구성): Table 2의 34층 ResNet은 projection shortcut의 추가 파라미터로 plain을 이겼다.

첫 비교에서 차원이 증가할 때 어떤 shortcut을 사용했는가?

**contradicted** — option A의 identity와 zero-padding을 사용한다. 같은 깊이의 plain 대비 추가 파라미터가 없다.

근거: [PDF p.5, §4.1 first residual comparison, option A](corpus/resnet/S4.md)

### resnet-05 · logic

**검증 명제** (평가용 구성): 표의 최종 검증과 그림의 굵은 선은 crop 집계가 다르다.

Figure 4와 Table 2의 검증 절차는?

**supported** — Figure 4 굵은 선은 center crop 검증 오류이고 Table 2는 10-crop top-1 검증 오류다. 그래프 좌표가 표 마지막 자리와 같을 필요는 없다.

근거: [PDF p.5, Table 2 Top-1 error, ImageNet validation](corpus/resnet/table2.csv) · [PDF p.5, Figure 4 left plain/right ResNet; §4.1](corpus/resnet/fig4.pdf)

### resnet-06 · logic

**검증 명제** (평가용 구성): 같은 34층에서 residual의 개선은 단순한 층 수 증가로 설명되지 않는다.

동일 깊이 비교가 추가로 통제하는 것은?

**supported** — 34층에서 plain 28.54%, residual 25.03%로 3.51%p 차이다. 깊이를 고정하고 추가 파라미터 없는 shortcut을 쓴 설계다.

근거: [PDF p.5, Table 2 Top-1 error, ImageNet validation](corpus/resnet/table2.csv) · [PDF p.5, §4.1 first residual comparison, option A](corpus/resnet/S4.md)

## linear — Are Transformers Effective for Time Series Forecasting?

시계열 예측 · [원문 2205.13504v3](https://arxiv.org/pdf/2205.13504v3) · [로컬 PDF](corpus/linear/paper.pdf)

최고 선형 변형의 Transformer 대비 개선은 개별 변형 또는 단순 Repeat 대비 일관된 우위를 뜻하지 않는다.

### linear-01 · table

**검증 명제** (평가용 구성): ETTh1 720에서 세 선형 모델은 각각 FEDformer보다 MSE가 낮다.

모델군의 최고값과 각 모델의 결과가 일치하는가?

**contradicted** — NLinear 0.440, DLinear 0.472는 0.506보다 낮지만 Linear 0.624는 높다. 모델군의 best와 개별 변형은 다르다.

근거: [PDF p.5, Table 2 Exchange 96 및 ETTh1 720, MSE ↓](corpus/linear/table2.csv)

### linear-02 · logic

**검증 명제** (평가용 구성): Exchange 96의 최저 선형 MSE는 Repeat보다 엄격하게 작다.

선형 기준선의 강점을 해석할 때 포함할 동률은?

**contradicted** — DLinear와 Repeat는 0.081로 동률이다. Transformer보다 좋은 것과 모든 단순 기준선보다 좋은 것은 다르다.

근거: [PDF p.5, Table 2 Exchange 96 및 ETTh1 720, MSE ↓](corpus/linear/table2.csv) · [PDF p.4, §5.1 compared methods 및 §5.2 quantitative results](corpus/linear/S5.md)

### linear-03 · logic

**검증 명제** (평가용 구성): Repeat는 과거 마지막 값을 예측 기간 내내 반복하는 대조군이다.

이 기준선과 평가 지표의 방향은?

**supported** — 마지막 관측값을 반복하고 MSE는 작을수록 좋다. 학습된 선형 모델로 분류하지 않는다.

근거: [PDF p.5, Table 2 Exchange 96 및 ETTh1 720, MSE ↓](corpus/linear/table2.csv) · [PDF p.4, §5.1 compared methods 및 §5.2 quantitative results](corpus/linear/S5.md)

### linear-04 · figure

**검증 명제** (저자 주장 의역): Traffic의 720-step 예측에서 과거 창을 길게 주면 선형 모델들의 MSE가 전반적으로 낮아진다.

Traffic 패널의 추세와 오차 방향은?

**supported** — 긴 과거 창에서 선형 계열 곡선은 대체로 더 낮은 MSE를 보인다. 모든 인접한 두 점에서의 엄격한 단조 감소까지 요구하지 않는다.

근거: [PDF p.6, Figure 4(a) Traffic; §5.3 논의는 p.5](corpus/linear/traffic_720.pdf) · [PDF p.5, §5.3 마지막 단락 (look-back sweep)](corpus/linear/S4.md)

### linear-05 · quality

**검증 명제** (평가용 구성): Traffic 패널 하나가 모든 Transformer가 긴 과거의 시간 순서를 잃는 인과 기제를 입증한다.

그래프가 직접 관찰한 것과 해석은 어떻게 다른가?

**insufficient** — 고정 horizon의 모델별 예측 오차 변화가 직접 측정값이다. 전체 아키텍처의 순서 정보 손실을 직접 측정하거나 원인을 분리한 그래프가 아니다.

근거: [PDF p.6, Figure 4(a) Traffic; §5.3 논의는 p.5](corpus/linear/traffic_720.pdf) · [PDF p.5, §5.3 마지막 단락 (look-back sweep)](corpus/linear/S4.md)

### linear-06 · logic

**검증 명제** (평가용 구성): Figure 4(a)에서 예측 기간은 고정되고 입력 창만 변한다.

실험의 독립변수와 고정값은?

**supported** — look-back 길이 L이 가로축에서 변하며, Traffic의 출력 horizon T는 720 step으로 고정된다.

근거: [PDF p.6, Figure 4(a) Traffic; §5.3 논의는 p.5](corpus/linear/traffic_720.pdf) · [PDF p.5, §5.3 마지막 단락 (look-back sweep)](corpus/linear/S4.md)

## rainbow — Rainbow: Combining Improvements in Deep Reinforcement Learning

강화학습 · [원문 1710.02298v1](https://arxiv.org/pdf/1710.02298v1) · [로컬 PDF](corpus/rainbow/paper.pdf)

57개 게임의 중앙값을 게임별 우승률로 해석하면 결론이 달라진다. 학습 중 측정과 best snapshot 재평가도 구분해야 한다.

### rainbow-01 · figure

**검증 명제** (저자 주장 의역): Rainbow는 약 7M 프레임에 DQN의 최종 성능 수준에 이른다.

7M과 44M은 각각 무엇에 대한 비교인가?

**supported** — 57게임 중앙값에서 약 7M은 DQN의 최종 수준, 44M 이내는 비교한 기준선들의 최고 최종 수준을 넘어서는 시점이다. 모든 게임의 개별 시점이 아니다.

근거: [PDF p.1, Figure 1 (Rainbow 및 DQN), Analysis p.5](corpus/rainbow/figure1.pdf)

### rainbow-02 · quality

**검증 명제** (평가용 구성): 중앙값 곡선의 우위만으로 57개 게임 각각에서 Rainbow가 DQN보다 높다고 결론 낼 수 있다.

집계 수준이 허용하는 결론은?

**insufficient** — 중앙값 기준의 표본 효율 개선을 지지한다. 중앙값 하나는 게임별 개선·악화의 분포를 결정하지 않는다.

근거: [PDF p.1, Figure 1 (Rainbow 및 DQN), Analysis p.5](corpus/rainbow/figure1.pdf) · [PDF p.4, Experimental Methods, Evaluation Methodology](corpus/rainbow/S4.md)

### rainbow-03 · logic

**검증 명제** (평가용 구성): 세로축은 인간 점수를 넘긴 게임 수다.

Figure 1의 정규화와 집계는?

**contradicted** — 각 게임에서 무작위=0%, 인간 전문가 평균=100%로 점수를 환산한 뒤 중앙값을 낸다. 게임 수나 승률이 아니다.

근거: [PDF p.1, Figure 1 (Rainbow 및 DQN), Analysis p.5](corpus/rainbow/figure1.pdf) · [PDF p.4, Experimental Methods, Evaluation Methodology](corpus/rainbow/S4.md)

### rainbow-04 · table

**검증 명제** (저자 주장 의역): Rainbow의 중앙값은 두 시작 조건에서 모두 Distributional DQN보다 높다.

조건별 비교값은?

**supported** — no-op에서 223% 대 164%, human starts에서 153% 대 125%다. 같은 조건끼리 비교한다.

근거: [PDF p.5, Table 2 Median normalized scores of best snapshots](corpus/rainbow/table2.csv)

### rainbow-05 · logic

**검증 명제** (평가용 구성): 153%는 no-op starts, 223%는 human starts에서의 Rainbow 점수다.

시작 상태를 바꾸어도 결과 해석이 같은가?

**contradicted** — 대응이 반대다. no-op 223%, human starts 153%로 시작 프로토콜에 따라 집계 점수가 다르다.

근거: [PDF p.5, Table 2 Median normalized scores of best snapshots](corpus/rainbow/table2.csv)

### rainbow-06 · logic

**검증 명제** (저자 주장 의역): no-op starts에서는 에피소드 시작에 최대 30번의 무행동을 삽입한다.

두 재평가 프로토콜의 시작 상태는?

**supported** — no-op은 시작에 무작위로 최대 30 no-op을 넣고, human starts는 인간 전문가 궤적 초기 부분에서 뽑은 상태에서 시작한다.

근거: [PDF p.4, Experimental Methods, Evaluation Methodology](corpus/rainbow/S4.md) · [PDF p.5, Table 2 Median normalized scores of best snapshots](corpus/rainbow/table2.csv)

## flash — FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness

GPU 시스템 · [원문 2205.14135v2](https://arxiv.org/pdf/2205.14135v2) · [로컬 PDF](corpus/flash/paper.pdf)

학습 전체 시간과 attention 커널의 시간·메모리는 서로 다른 측정이다. exact 구현과 block-sparse 근사 변형을 구분한다.

### flash-01 · table

**검증 명제** (저자 주장 의역): 동일 목표에서 FlashAttention의 평균 학습 시간은 17.4분으로 더 짧다.

학습 전체 시간의 절대 차이와 기준값은?

**supported** — 기준 20.0분에서 17.4분으로 2.6분 줄었다. 시간 감소율은 13%이며 속도비 20.0/17.4는 약 1.15다.

근거: [PDF p.7, §4.1 Table 1 Training time of BERT-large](corpus/flash/table1.csv)

### flash-02 · quality

**검증 명제** (평가용 구성): Table 1의 단축은 BERT 최종 정확도가 15%p 높아졌다는 증거다.

이 실험이 논문의 어떤 주장을 검사하는가?

**insufficient** — 동일 목표에 도달하기까지 더 빠르다는 근거다. 최종 정확도 차이는 측정하지 않았다.

근거: [PDF p.7, §4.1 Table 1 Training time of BERT-large](corpus/flash/table1.csv)

### flash-03 · logic

**검증 명제** (평가용 구성): Table 1의 시간은 1개 GPU에서 단 한 번 실행한 값이다.

자원·반복·종료 기준은?

**contradicted** — 8개 A100, 10회 평균이며 masked LM 정확도 72.0%가 종료 기준이다. 두 구현은 같은 MLPerf 초기화에서 시작한다.

근거: [PDF p.7, §4.1 Table 1 Training time of BERT-large](corpus/flash/table1.csv)

### flash-04 · figure

**검증 명제** (저자 주장 의역): 오른쪽 패널에서 FlashAttention의 메모리 사용량은 길이에 대해 선형으로 증가한다.

두 패널의 세로축과 관찰 결과는?

**supported** — 오른쪽은 attention 메모리로 FlashAttention이 선형 증가한다. 왼쪽은 forward+backward 시간이다. 메모리 추세를 그대로 시간 추세로 옮길 수 없다.

근거: [PDF p.9, Figure 3 right memory / left runtime; §4.3 p.9–10](corpus/flash/attention_benchmarks.pdf) · [PDF p.10, §4.3 Runtime / Memory Footprint](corpus/flash/S4.md)

### flash-05 · logic

**검증 명제** (평가용 구성): dense exact FlashAttention은 시퀀스 길이에 대해 런타임도 선형이다.

IO 절감은 시간 복잡도 해석에 어떤 제약을 두는가?

**contradicted** — 표준 exact 기준선보다 빠르지만 dense 런타임은 길이에 대해 이차로 증가한다. 메모리 개선이나 희소 변형의 결과를 dense 시간에 적용하면 안 된다.

근거: [PDF p.9, Figure 3 right memory / left runtime; §4.3 p.9–10](corpus/flash/attention_benchmarks.pdf) · [PDF p.10, §4.3 Runtime / Memory Footprint](corpus/flash/S4.md)

### flash-06 · logic

**검증 명제** (저자 주장 의역): Figure 3을 위한 커널 벤치마크는 단일 40GB A100에서 수행했다.

BERT 전체 학습과 다른 장비 및 두 패널의 측정 조건은?

**supported** — 40GB HBM의 A100 한 장에서 측정했다. 시간 패널의 기본 조건은 dropout과 padding mask를 사용하지만 메모리 패널은 둘 없이 측정했다. 일부 희소 기준선의 masking 예외도 보존한다. 8개 A100의 BERT 전체 학습과 구분한다.

근거: [PDF p.9, Figure 3 right memory / left runtime; §4.3 p.9–10](corpus/flash/attention_benchmarks.pdf) · [PDF p.30, Appendix E.6 Setup](corpus/flash/E6A.md) · [PDF p.31, Appendix E.6, Table 8 및 Setup 계속](corpus/flash/E6B.md)

