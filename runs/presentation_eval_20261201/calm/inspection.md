# calm — 논문 실험 분석

**부분 완료** · 찾은 실험 10개 · 분석 완료 1/10개 · 추가 읽기 후 재분석 2회

## 논문 개요

CALM learns a conditional adversarial latent motion representation and low-level policy, then a high-level policy for direction control, enabling zero-shot task solving via FSM. Empirical comparisons are concentrated in Section 8 (Tables 1–2, user study) and Appendix E/F (Table 3 ablation, Figures 7–10 qualitative and latent analyses).

## 실험 목록

- [E001 — Does CALM's pre-trained encoder and low-level policy outperform ASE in encoder quality, diversity, and controllability?](#e001) · 추가 자료 없음
- [E002 — How accurately does CALM perform directional motion control (heading) and zero-shot location/strike tasks across locomotion styles and finishing motions?](#e002) · 추가 확인 한도 도달
- [E003 — Does CALM achieve higher perceived generation accuracy than ASE in a human user study?](#e003) · 분석 완료
- [E004 — Does removing negative samples or latent regularization from CALM pre-training degrade encoder quality, diversity, and accuracy?](#e004) · 추가 확인 한도 도달
- [E005 — Can the CALM low-level controller transition naturally between skills on demand in a long episode?](#e005) · 추가 확인 한도 도달
- [E006 — Can a high-level policy directly solve standard hierarchical tasks (block, reach, location, strike) with task-specific rewards without style conditioning?](#e006) · 추가 확인 한도 도달
- [E007 — Does CALM cluster semantically similar motion classes closer in latent space than ASE?](#e007) · 추가 확인 한도 도달
- [E008 — Does CALM smoothly interpolate between semantically connected motions (sprint to crouching idle)?](#e008) · 추가 확인 한도 도달
- [E009 — Can CALM solve unseen multi-step tasks (location, strike) zero-shot via FSM without further training?](#e009) · 추가 확인 한도 도달
- [E010 — Does CALM enable style-constrained locomotion (heading) via a single high-level controller across run/walk/crouch-walk?](#e010) · 추가 확인 한도 도달

## E001

**Does CALM's pre-trained encoder and low-level policy outperform ASE in encoder quality, diversity, and controllability?**

**비교 설계** · CALM vs ASE on pre-training quantitative metrics

**평가 절차** · Train CALM and ASE low-level encoders/policies on the same 160-clip motion dataset; evaluate Fisher's concentration coefficient (encoder quality), Inception Score (diversity from random latents), and generation accuracy via human raters (40 references × 3 generations each). Report means and standard errors where applicable.

**추가 자료 없음** · 현재까지의 분석입니다.

**실험 조건** · CALM vs ASE

### 핵심 결과

CALM outperforms ASE on all three pre-training metrics: lower Fisher’s concentration coefficient (0.23 vs 0.68, lower better), higher Inception Score (19.8±0.1 vs 18.6±0.4), and higher human-rated generation accuracy (78% vs 35%).

<details>
<summary>논문에 명시된 재현 설정</summary>

- **Encoder architecture** · Standard MLP mapping E(M) ↦ z (shared) · `p006_b006`
- **Policy architecture** · MLP π(s, H(z)) ↦ a, a∈R31 (shared) · `p006_b006`
- **Conditional discriminator architecture** · Additional input head H(z) for latent parsing, followed by MLP (shared) · `p006_b006`
- **Diversity latent sampling** · Randomly sampled latents z \~ Z (shared) · `p006_b017`
- **Controllability user study references** · 40 reference motions (shared) · `p006_b020`
- **Controllability generations per reference** · 3 generations per reference (shared) · `p006_b020`
- **Encoder quality** · 0.23 (CALM) · `p006_b004`
- **Encoder quality** · 0.68 (ASE) · `p006_b004`
- **Diversity** · 19.8±0.1 (CALM) · `p006_b004`
- **Diversity** · 18.6±0.4 (ASE) · `p006_b004`
- **Controllability** · 78 % (CALM) · `p006_b004`
- **Controllability** · 35 % (ASE) · `p006_b004`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Dataset size/count not verified in supplied text.
  - The design mentions a 160-clip motion dataset, but the supplied page 6 text does not explicitly state the dataset size or name; only Section 5 reference dataset is referenced.
- **해석 범위** · Controllability relies solely on user study accuracy.
  - Controllability is measured only via human raters on similarity classification; no automated controllability metric is reported.

### 추가 확인이 필요한 사항

- Dataset size (160-clip) not explicitly verified in supplied page 6 text; only Section 5 reference dataset is mentioned.

## E002

**How accurately does CALM perform directional motion control (heading) and zero-shot location/strike tasks across locomotion styles and finishing motions?**

**비교 설계** · CALM directional control and zero-shot task solution by locomotion style and finishing motion

**평가 절차** · Use the pre-trained CALM low-level policy and high-level heading policy. For heading, condition on a fixed style and vary direction at random timesteps; measure style success via human raters and direction via cosine distance. For zero-shot location and strike, compose motions via FSM without further training; report success/accuracy per style and finishing motion (stand idle, celebrate, crouch idle, kick, shield charge, sword swipe).

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · Three locomotion styles: run, walk, crouch-walk. Heading: fixed style, direction changed at random timesteps; style success by human raters, direction by cosine distance between requested and actual movement direction. Zero-shot location: endings stand idle (♂), celebrate arms-up (·), crouch idle (l). Zero-shot strike: endings kick (ê), shield charge (æ), sword swipe (s). Composed via FSM without further training; reported as per-ending scores.

### 핵심 결과

CALM achieves high directional control and zero-shot task scores across styles. Heading style success: run 1, walk 0.81, crouch-walk 0.94; heading direction scores: run 0.92, walk 0.92, crouch-walk 0.91. Location scores by style: run 0.98/0.99/0.96 (stand idle/celebrate/crouch idle), walk 0.99/1/0.97, crouch-walk 0.98/0.99/0.97. Strike scores by style: run 0.96/1/0.99 (kick/shield charge/sword swipe), walk 0.98/1/0.96, crouch-walk 0.99/1/0.99. Walk heading style success is the weakest result (0.81), and several strike/location endings fall short of 1.00, indicating strong but imperfect control.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **Encoder architecture** · standard MLP mapping E(M) ↦ z (shared) · `p006_b006`, `p007_b000`
- **Policy and conditional discriminator input head** · additional input head H(z) for latent parsing, followed by MLP π(s, H(z)) ↦ a (shared) · `p006_b006`, `p007_b000`
- **Action dimension** · a ∈ R^31 (shared) · `p006_b006`, `p007_b000`
- **Heading styles** · run, walking with raised shield, walk crouching (jointly learned) (shared) · `p006_b018`, `p006_b019`, `p007_b000`
- **Heading evaluation protocol** · high-level policy conditioned on fixed style; direction changed at random timesteps (shared) · `p006_b018`, `p006_b019`, `p007_b000`
- **Heading style metric** · success in generating requested style, measured using human raters (shared) · `p006_b018`, `p006_b019`, `p007_b000`
- **Heading direction metric** · cosine distance between requested and actual movement direction (shared) · `p006_b018`, `p006_b019`, `p007_b000`
- **Zero-shot task composition** · FSM without further training (shared) · `p006_b008`, `p007_b000`
- **Location finishing motions** · stand idle (♂), celebrate arms-up (·), crouch idle (l) (shared) · `p006_b008`, `p007_b000`
- **Strike finishing motions** · kick (ê), shield charge (æ), sword swipe (s) (shared) · `p006_b008`, `p007_b000`
- **Heading style success** · 1 (run) · `p006_b003`, `p007_b000`
- **Heading direction score** · 0.92 (run) · `p006_b003`, `p007_b000`
- **Location score — stand idle** · 0.98 (run) · `p006_b003`, `p007_b000`
- **Location score — celebrate arms-up** · 0.99 (run) · `p006_b003`, `p007_b000`
- **Location score — crouch idle** · 0.96 (run) · `p006_b003`, `p007_b000`
- **Strike score — kick** · 0.96 (run) · `p006_b003`, `p007_b000`
- **Strike score — shield charge** · 1 (run) · `p006_b003`, `p007_b000`
- **Strike score — sword swipe** · 0.99 (run) · `p006_b003`, `p007_b000`
- **Heading style success** · 0.81 (walk) · `p006_b005`, `p007_b000`
- **Heading direction score** · 0.92 (walk) · `p006_b005`, `p007_b000`
- **Location score — stand idle** · 0.99 (walk) · `p006_b005`, `p007_b000`
- **Location score — celebrate arms-up** · 1 (walk) · `p006_b005`, `p007_b000`
- **Location score — crouch idle** · 0.97 (walk) · `p006_b005`, `p007_b000`
- **Strike score — kick** · 0.98 (walk) · `p006_b005`, `p007_b000`
- **Strike score — shield charge** · 1 (walk) · `p006_b005`, `p007_b000`
- **Strike score — sword swipe** · 0.96 (walk) · `p006_b005`, `p007_b000`
- **Heading style success** · 0.94 (crouch-walk) · `p006_b008`, `p007_b000`
- **Heading direction score** · 0.91 (crouch-walk) · `p006_b008`, `p007_b000`
- **Location score — stand idle** · 0.98 (crouch-walk) · `p006_b008`, `p007_b000`
- **Location score — celebrate arms-up** · 0.99 (crouch-walk) · `p006_b008`, `p007_b000`
- **Location score — crouch idle** · 0.97 (crouch-walk) · `p006_b008`, `p007_b000`
- **Strike score — kick** · 0.99 (crouch-walk) · `p006_b008`, `p007_b000`
- **Strike score — shield charge** · 1 (crouch-walk) · `p006_b008`, `p007_b000`
- **Strike score — sword swipe** · 0.99 (crouch-walk) · `p006_b008`, `p007_b000`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Only mean-style scores and per-ending scores are reported; trial counts and variance for Table 2 are absent.
  - Table 2 gives per-ending scores but does not state the number of episodes/trials per style-finishing combination, confidence intervals, or whether human-rater style success and cosine distance were aggregated across the same trials.
- **해석 범위** · Generalization beyond the tested styles/finishing motions is not demonstrated in Table 2.
  - Heading high-level policy was conditioned on jointly learning run, walking with raised shield, and walk crouching; zero-shot results are limited to the six listed finishing motions and three locomotion styles, not arbitrary styles or tasks.

### 추가 확인이 필요한 사항

- Exact number of episodes/trials per style-finishing combination for Table 2
- Variance or confidence intervals for Table 2 heading and zero-shot scores

## E003

**Does CALM achieve higher perceived generation accuracy than ASE in a human user study?**

**비교 설계** · CALM vs ASE controllability via human rater accuracy

**평가 절차** · Present raters with 40 reference motions and 3 generated motions per reference for each model; ask raters to classify generated motion as similar or not to the reference; report percentage of accurate generations.

**실험 조건** · CALM vs ASE

### 핵심 결과

CALM achieved 78% perceived generation accuracy versus ASE 35% in the human user study, a 43 percentage point difference favoring CALM.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **Reference motions per model** · 40 (shared) · `p006_b020`
- **Generations per reference** · 3 (shared) · `p006_b020`
- **Rater classification task** · classify generated motion as similar or not to reference (shared) · `p006_b020`
- **Textual description source** · Juravsky et al. \[2022\] (shared) · `p006_b020`
- **Metric** · percentage of accurate generations % (shared) · `p006_b020`, `p006_b004`
- **Model** · CALM (CALM) · `p006_b004`, `p006_b020`
- **Model** · ASE (ASE) · `p006_b004`, `p006_b020`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Only aggregate accuracy percentages (78% vs 35%) are reported.
  - The paper does not report the number of human raters, inter-rater agreement, or statistical significance for the user study.

### 추가 확인이 필요한 사항

- Number of human raters not reported
- Inter-rater agreement not reported
- Statistical significance not reported

## E004

**Does removing negative samples or latent regularization from CALM pre-training degrade encoder quality, diversity, and accuracy?**

**비교 설계** · Ablation: full CALM vs w/o negative samples vs w/o negative samples and w/o regularization

**평가 절차** · Train ablated pre-training variants on the same motion dataset; evaluate concentration coefficient (↓), generation score (↑), and accuracy (↑) as in Table 1 metrics.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · full CALM; w/o negative samples; w/o negative samples, w/o regularization

### 핵심 결과

Removing negative samples degrades all metrics (Concentration 0.23→0.24, Generation 19.8±0.11→15.7±0.07, Accuracy 78%→62%). Removing both negative samples and latent regularization degrades further (Concentration 0.35, Generation 12.8±0.05, Accuracy 61%). The full model achieves the best encoder quality (lowest concentration), diversity (highest generation), and accuracy (78%).

<details>
<summary>논문에 명시된 재현 설정</summary>

- **ablation condition** · full CALM (shared) · `p011_b027`, `p011_b028`, `p011_b029`, `p012_b001`, `image:page_012`
- **ablation condition** · w/o negative samples (shared) · `p011_b027`, `p011_b028`, `p011_b029`, `p012_b001`, `image:page_012`
- **ablation condition** · w/o negative samples, w/o regularization (shared) · `p011_b027`, `p011_b028`, `p011_b029`, `p012_b001`, `image:page_012`
- **removed component** · negative samples from discriminator training (shared) · `p011_b028`, `p012_b001`, `image:page_012`
- **removed component** · latent space regularization term (shared) · `p011_b028`, `p012_b001`, `image:page_012`
- **reference motions selected for generation evaluation** · 40 motions randomly selected from the dataset (shared) · `p011_b022`, `p011_b023`, `p012_b001`, `image:page_012`
- **generated motions per reference clip** · 3 (shared) · `p011_b022`, `p011_b023`, `p012_b001`, `image:page_012`
- **initial state sampling** · randomly sampled from the data (shared) · `p011_b022`, `p011_b023`, `p012_b001`, `image:page_012`
- **evaluation rater task** · human raters classify each generated motion (shared) · `p011_b022`, `p011_b023`, `p012_b001`, `image:page_012`
- **concentration coefficient formula** · coeff(M) = (sum over Mi,Mj in M of \|\|E(Mi)-E(Mj)\|\|) / (\|M\|^2) divided by (sum over Mi in M, Mk in M' of \|\|E(Mi)-E(Mk)\|\|) / (\|M\|·\|M'\|); reported as average over motion files (shared) · `p011_b009`, `p011_b010`, `p011_b011`, `p011_b012`, `p011_b013`, `p011_b014`, `p011_b015`, `p011_b016`, `p011_b017`, `p011_b018`, `p011_b019`, `p011_b020`, `p012_b001`, `image:page_012`
- **metric direction** · Concentration ↓, Generation ↑, Accuracy ↑ (shared) · `p012_b001`, `image:page_012`
- **evaluation phase** · pre-training phase ablation (shared) · `p011_b027`, `p011_b028`, `p011_b029`, `p012_b001`, `image:page_012`
- **dataset** · same motion dataset used for pre-training (not further specified in supplied text) (shared) · `p011_b027`, `p011_b028`, `p011_b029`, `p012_b001`, `image:page_012`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Only three conditions are reported: full CALM, w/o negative samples, and w/o negative samples + w/o regularization. No 'w/o regularization only' row exists in Table 3.
  - The ablation isolates two design knobs (negative samples, latent regularization) but does not report a separate condition for removing regularization alone, so the individual contribution of regularization cannot be isolated from the combined removal condition.
- **해석 범위** · Accuracy reflects human classification agreement; Generation is a scalar score with ± standard error but no explicit unit or formula provided in the ablation text.
  - Accuracy is based on human rater classification of generated motions against reference clips (40 motions, 3 per clip), not an automated classifier; Generation score lacks a defined unit in the supplied text.

### 추가 확인이 필요한 사항

- pre-training hyperparameters (learning rate, batch size, number of epochs, optimizer) for the ablation runs are not reported in the supplied text
- exact definition/unit of the Generation score is not provided in the supplied text
- whether the 40-motion / 3-per-clip / human-rater protocol from section C.2 applies identically to the Table 3 ablation is not explicitly confirmed
- no separate condition for removing latent regularization alone is reported, so its individual effect cannot be isolated

## E005

**Can the CALM low-level controller transition naturally between skills on demand in a long episode?**

**비교 설계** · Sequential skill transitions within a single long CALM episode

**평가 절차** · Run the low-level policy on a long episode; every 3 seconds sample a new motion clip from the reference dataset and condition the low-level policy on its latent; record sequential transitions.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 단일 장기 에피소드에서 3초마다 참조 데이터셋에서 새로운 모션 클립을 샘플링하고 저수준 정책을 해당 잠재 표현으로 조건화하여 순차적 기술 전환을 기록함

### 핵심 결과

단일 장기 에피소드에서 3초마다 새로운 모션 클립을 샘플링해 저수준 정책을 조건화한 결과, Figure 7에 idle/battle ready, sprint, walk slow, bounce walking, attack combo, shield charge, sword swipe left, walk backward, kick, run forward shield raised, turn left, roar hands up, crouch idle, crouch walk 등 15개 기술이 순차적으로 수행된 시연이 제시되었다. p012\_b008은 '에이전트가 복잡한 동작 간 전환을 학습했다'고 서술한다. 정량적 성공/실패 지표는 보고되지 않았다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **실행 모드** · 저수준 정책을 단일 장기 에피소드에서 실행 (shared) · `p011_b030`, `p012_b004`, `p013_b006`
- **모션 클립 샘플링 간격** · 3 초 (shared) · `p013_b006`
- **조건화 대상** · 샘플된 모션 클립의 해당 잠재 표현 (shared) · `p011_b030`, `p012_b004`, `p013_b006`
- **모션 클립 출처** · 참조 데이터셋 (shared) · `p011_b030`, `p012_b004`
- **에피소드 구성** · 단일 장기 에피소드에서 모션을 순차적으로 수행 (shared) · `p013_b006`
- **시연 기술** · Idle, battle ready (idle/battle ready) · `p013_b001`, `p013_b006`
- **시연 기술** · Sprint (sprint) · `p013_b002`, `p013_b006`
- **시연 기술** · Walk slow (walk slow) · `p013_b003`, `p013_b006`
- **시연 기술** · Bounce walking (bounce walking) · `p013_b004`, `p013_b006`
- **시연 기술** · Attack combo (attack combo) · `p013_b004`, `p013_b006`
- **시연 기술** · Shield charge (shield charge) · `p013_b004`, `p013_b006`
- **시연 기술** · Sword swipe left (sword swipe left) · `p013_b005`, `p013_b006`
- **시연 기술** · Attack combo (attack combo) · `p013_b005`, `p013_b006`
- **시연 기술** · Walk backward (walk backward) · `p013_b005`, `p013_b006`
- **시연 기술** · Kick (kick) · `p013_b005`, `p013_b006`
- **시연 기술** · Run forward, shield raised (run forward shield raised) · `p013_b005`, `p013_b006`
- **시연 기술** · Turn left (turn left) · `p013_b005`, `p013_b006`
- **시연 기술** · Roar, hands up (roar hands up) · `p013_b005`, `p013_b006`
- **시연 기술** · Crouch, idle (crouch idle) · `p013_b005`, `p013_b006`
- **시연 기술** · Crouch, walk (crouch walk) · `p013_b005`, `p013_b006`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 7 캡션과 p012\_b008은 전환이 발생했음을 서술하지만, 측정 가능한 결과 수치는 없다.
  - 전환의 자연스러움이나 성공 여부를 정량화한 지표(예: 전환 실패률, 프레임 단위 연속성, 인간 평가 점수)가 보고되지 않았으며, Figure 7은 정성적 시연만 제공한다.

### 추가 확인이 필요한 사항

- 에피소드 총 길이(초 또는 프레임)
- 참조 데이터셋의 구체적 이름/구성
- 무작위 시드
- 저수준 정책의 네트워크 아키텍처 및 하이퍼파라미터
- 전환 자연스러움을 평가한 정량적 지표(예: 인간 평가 점수, 전환 실패률)

## E006

**Can a high-level policy directly solve standard hierarchical tasks (block, reach, location, strike) with task-specific rewards without style conditioning?**

**비교 설계** · Direct reward-based high-level control on block, reach, location, strike tasks

**평가 절차** · Train a high-level policy directly on each task with task-specific reward (e.g., projectile blocked by shield, sword tip to goal, root to goal, strike target) and termination conditions; evaluate task solution qualitatively and via learned behavior.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · block, reach, location, strike

### 핵심 결과

고수준 정책이 스타일 컨디셔닝 없이 태스크별 보상과 종료 조건으로 직접 학습되어 블록, 리치, 로케이션, 스트라이크 태스크를 해결하는 장면이 Figure 8에 정성적으로 제시되었다. 블록은 방패로 투사체 차단, 리치는 검 끝을 목표 위치에 도달, 로케이션은 루트를 목표 위치에 도달, 스트라이크는 대상을 타격하는 동작을 학습했다. 정량적 성공률이나 학습 곡선은 보고되지 않았다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **보상 함수** · r\_block^t = 1(projectile blocked by shield) (block) · `p012_b014`, `p012_b015`, `p012_b016`, `p012_b017`
- **종료 조건** · 투사체가 방패에 맞으면 성공 종료 (block) · `p012_b011`, `p012_b012`
- **보상 함수** · r\_reach^t = -4\|\|x\_sword^t - x\*\|\|^2 (reach) · `p012_b018`, `p012_b019`, `p012_b020`, `p012_b021`, `p012_b022`, `p012_b023`, `p012_b024`, `p012_b025`, `p012_b026`, `p012_b027`, `p012_b028`, `p012_b029`
- **종료 조건** · 검 끝이 목표 위치 x\*에 도달 (reach) · `p012_b018`
- **보상 함수** · r\_location^t = exp(-0.5\|\|x\* - x\_root^t\|\|^2) (location) · `p012_b029`, `p012_b030`, `p012_b031`, `p012_b032`, `p012_b033`, `p012_b034`, `p012_b035`, `p012_b036`, `p012_b037`, `p012_b038`, `p012_b039`, `p012_b040`, `p012_b041`
- **종료 조건** · 루트가 목표 위치 x\*에 도달 (location) · `p012_b029`
- **보상 함수** · r\_strike^t = 1 - u\_up · u\* (strike) · `p012_b003`, `p012_b004`, `p012_b005`, `p012_b006`, `p012_b007`, `p012_b008`, `p012_b009`, `p012_b010`, `p012_b011`, `p012_b012`, `p012_b013`
- **종료 조건** · 검 이외의 요소로 대상을 터치하면 환경 종료 (strike) · `p012_b011`
- **스타일 컨디셔닝** · 사용 안 함 (shared) · `p012_b012`, `p012_b013`
- **고수준 정책 학습 방식** · 저수준 정책을 직접 제어하며 태스크별 목적 함수 최적화 (shared) · `p012_b012`, `p012_b013`
- **평가 단위** · 태스크 에피소드 task episodes (shared) · `p013_b007`, `p013_b008`, `p013_b009`
- **결과 제시 방식** · Figure 8 정성적 시연 이미지 (a) Block, (b) Reach, (c) Location, (d) Strike (shared) · `p013_b007`, `p013_b008`, `p013_b009`
- **참조 그림** · Figure 8 (shared) · `p012_b012`
- **부록 섹션** · E.3 Downstream tasks (shared) · `p012_b010`
- **태스크 설명** · 투사체가 에이전트에게 던져지고 방패로 차단해야 함 (shared) · `p012_b014`, `p012_b015`, `p012_b016`, `p012_b017`
- **태스크 설명** · 검 끝을 지정된 x\* 위치로 가져가야 함 (shared) · `p012_b018`, `p012_b019`
- **태스크 설명** · 캐릭터가 목표 위치 x\*에 도달해야 함 (shared) · `p012_b029`, `p012_b030`
- **태스크 설명** · 대상을 검으로 타격해야 함 (shared) · `p012_b042`, `p012_b013`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 8의 네 서브피겨는 각 태스크에서 고수준 정책이 저수준 정책을 제어하는 장면을 보여준다.
  - Figure 8은 정성적 시연만 제공하며, 성공률, 에피소드 수, 학습 곡선 등 정량적 결과는 보고되지 않았다.
- **해석 범위** · 텍스트는 네 태스크 모두에서 고수준 정책이 태스크별 보상을 최적화하며 동작을 학습한다고 서술한다.
  - 고수준 정책이 태스크별 보상으로 직접 학습할 수 있음을 시사하지만, 정량적 성능 지표 부재로 일반화 가능성이나 신뢰도를 판단할 수 없다.

### 추가 확인이 필요한 사항

- 고수준 정책의 학습 하이퍼파라미터(학습률, 네트워크 아키텍처, 에피소드 수 등)가 보고되지 않음
- 각 태스크의 정량적 성공률 또는 성능 지표가 보고되지 않음
- 학습 곡선이나 수렴 여부가 보고되지 않음
- 보상 수식의 일부 조각이 누락되어 정확한 수식을 완전히 재구성하기 어려움

## E007

**Does CALM cluster semantically similar motion classes closer in latent space than ASE?**

**비교 설계** · CALM vs ASE latent-space class proximity

**평가 절차** · Encode each reference motion with each method's encoder; compute average pairwise distance between motion groups; compare diagonal (within-class) distances and inspect t-SNE of CALM representation.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · CALM vs ASE latent-space encoders applied to the same reference motion dataset; motion classes split into roughly 5 categories: Walking motions, Sword attacks, Shield attacks, Turning motions, Idle motions.

### 핵심 결과

CALM shows lower within-class (diagonal) pairwise latent distances than ASE in Figure 9, consistent with CALM clustering semantically similar motion classes closer; ASE does not maintain semantic relations between motion classes. CALM t-SNE (Figure 10) qualitatively shows same-clip sub-sequences in proximity, but t-SNE does not preserve global structure and no ASE t-SNE is shown. Outcomes are qualitative; exact distances and significance are not reported.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **Reference motion dataset categories** · Walking motions, Sword attacks, Shield attacks, Turning motions, Idle motions (roughly 5 categories) (shared) · `p014_b003`
- **Number of motions in reference dataset** · approximately 180 (shared) · `p014_b002`, `p014_b003`
- **Encoding procedure** · Encode each motion in the reference dataset using each method's respective encoder (shared) · `p014_b003`
- **Distance metric** · Average pairwise distance between motion groups (shared) · `p014_b003`
- **Figure 9 color scale meaning** · Darker colors represent higher pairwise-latent-space proximity (lower distance) between the two motion classes (shared) · `p014_b003`, `image:page_015`
- **CALM colorbar range** · 1.00 to 1.25 (CALM) · `image:page_015`
- **ASE colorbar range** · 1.15 to 1.40 (ASE) · `image:page_015`
- **t-SNE method** · t-SNE \[Van der Maaten and Hinton 2008\] (CALM) · `p014_b004`, `image:page_015`
- **t-SNE labeling scope** · Only a subset of motions labeled for clarity (CALM) · `p014_b004`
- **Comparison basis** · Diagonal (within-class) distances in Figure 9 (shared) · `p014_b003`
- **Interpretation of lower diagonal distance** · Stronger semantic meaning – similar motions clustered closely within latent space (shared) · `p014_b003`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 9 provides heatmaps and colorbars but no cell-level numeric values; text states ASE does not maintain semantic relations without quoting distances.
  - No exact pairwise distance values, no statistical significance test, and no ASE t-SNE panel are reported; ASE conclusion is textual only.
- **해석 범위** · Figure 10 is CALM-only t-SNE with labeled subset of \~180 motions; authors explicitly note the global-structure limitation.
  - t-SNE does not preserve global structure, so Figure 10 cannot by itself establish cross-class semantic clustering; it only suggests same-clip sub-sequence proximity.
- **미확인 사항** · Text truncation at p014\_b004 prevents full capture of the ASE semantic-relation statement.
  - The sentence about ASE distances is cut off in the supplied text ('...between motion'), so the exact ASE finding wording is incomplete.

### 추가 확인이 필요한 사항

- Exact ASE sentence after 'between motion' is truncated in supplied text (p014\_b004).
- Exact pairwise distance values for CALM and ASE cells are not reported; only heatmap colors/colorbars are visible.
- No statistical significance test or confidence intervals for the distance comparison are reported.
- No ASE t-SNE panel is provided for comparison with CALM Figure 10.

## E008

**Does CALM smoothly interpolate between semantically connected motions (sprint to crouching idle)?**

**비교 설계** · Latent interpolation demonstration within CALM

**평가 절차** · Encode 'sprint' and 'crouching idle' motions; linearly interpolate between their latents over time; condition the low-level policy on the interpolated latents and observe motion transition.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · interpolation parameter from sprint encoding (0.0) to crouching idle encoding (1.0)

### 핵심 결과

CALM produces a continuous, human-like transition from sprinting to crouching idle as the latent interpolation parameter moves from 0.0 to 1.0, with speed and height decreasing while the character maintains a walking-like motion throughout.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **encoder architecture** · standard MLP mapping E(M) ↦ z (shared) · `p006_b006`
- **policy input head** · additional input head H(z) for latent parsing, followed by MLP π(s, H(z)) ↦ a (shared) · `p006_b006`
- **action dimension** · a∈R31 (shared) · `p006_b006`
- **source motion** · sprint (sprint encoding) · `p006_b013`
- **source motion** · crouching idle (crouching idle encoding) · `p006_b013`
- **interpolation parameter range** · 0.0 to 1.0 (interpolated encodings over time) · `p006_b013`, `p007_b004`
- **interpolation method** · linear interpolation between encodings over time (interpolated encodings over time) · `p006_b013`
- **conditioning target** · low-level policy conditioned on interpolated latents (interpolated encodings over time) · `p006_b013`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · No quantitative outcome values are reported for the interpolation; only visual/qualitative description is given.
  - The paper provides only a qualitative demonstration (Figure 3e) with no reported quantitative metric, statistical test, or exact numeric values for speed/height at specific interpolation points. The graph axes lack precise tick labels for the height curve, so exact values cannot be extracted.

### 추가 확인이 필요한 사항

- exact numeric values of velocity and height at specific interpolation points (graph axes not precisely labeled in supplied image)
- whether interpolation is explicitly linear or another schedule (text says 'interpolate between their encodings over time' without specifying linear)

## E009

**Can CALM solve unseen multi-step tasks (location, strike) zero-shot via FSM without further training?**

**비교 설계** · Zero-shot FSM task solving on location and strike

**평가 절차** · Combine the pre-trained low-level controller and high-level locomotion policy; use an FSM to sequence reference motions (e.g., run toward target then kick/sword/shield) without task-specific training or reward redesign; evaluate task completion qualitatively and via Table 2 scores.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 두 조건: location task(목표 지점에 도달해 머무름, 마무리 동작: stand idle/celebrate/crouch idle), strike task(대상에 도달해 쓰러뜨림, 마무리 동작: kick/shield charge/sword swipe). 두 조건 모두 사전 학습된 저수준 컨트롤러와 고수준 이동 정책을 결합하고, FSM이 참조 동작 시퀀스를 순서대로 명령하며, 추가 학습이나 태스크별 보상 재설계 없음.

### 핵심 결과

Figure 5의 질적 예시 6개(location 2개, strike 4개)가 추가 학습 없이 FSM으로 태스크를 해결함을 보여줌. Table 2 정량 결과는 인용되었으나 제공된 텍스트에서 조건별 수치를 판독할 수 없어 정량적 완료율은 확인 불가. 저자는 추가 학습/보상 재설계 없이 FSM 순차 명령으로 인간 같은 동작 구성이 태스크를 해결한다고 주장함.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **사전 학습된 저수준 컨트롤러 + 고수준 이동 정책 재사용** · 추가 학습 없이 재사용 (shared) · `p008_b003`
- **작업 순서 결정 방식** · FSM(유한 상태 기계) 시퀀싱 (shared) · `p008_b003`
- **태스크별 보상 재설계** · 없음(off) (shared) · `p008_b003`
- **추가 학습** · 없음(zero-shot) (shared) · `p008_b003`
- **목표 조건** · 목표 위치(깃발 주변 원)에 도달해 머무름 (location) · `p006_b002`, `p008_b003`
- **마무리 동작 후보** · stand idle, celebrate(arms-up), crouch idle (location) · `p006_b002`
- **목표 조건** · 대상에 도달해 쓰러뜨림 (strike) · `p006_b002`, `p008_b003`
- **마무리 동작 후보** · kick, shield charge, sword swipe (strike) · `p006_b002`
- **방향 입력 표현** · 캐릭터 로컬 좌표계의 목표 위치 방향 벡터 (shared) · `p008_b003`
- **근접 시 저수준 정책 입력** · 요청 동작에 해당하는 latent 직접 제공 (shared) · `p008_b003`
- **액션 차원** · 31 (shared) · `p006_b006`
- **인코더/정책/판별자 구조** · 인코더 MLP E(M)↦z; 정책과 조건 판별자는 추가 입력 헤드 H(z) 뒤 MLP π(s,H(z))↦a (shared) · `p006_b006`
- **시연 변형** · (a) Run, then Crouch-idle; (b) Crouch-walk, then Roar (location) · `image:page_007`
- **시연 변형** · (c) Crouch-walk, then Sword-swing left; (d) Run, then Shield-charge; (e) Crouch-walk, then Shield-swipe; (f) Walk, then Kick (strike) · `image:page_007`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 2 헤더와 일부 행만 부분적으로 추출 가능; location/strike 전용 정량 점수는 판독 불가.
  - Table 2가 location/strike 정량 결과를 인용하지만, 제공된 텍스트에서 표 내용이 깨져 있어 조건별 수치(성공률, 방향 코사인 거리 등)를 확인할 수 없음.
- **해석 범위** · FSM 로버스트니스 한계: 훈련과 역학이 크게 다른 태스크(계단, 불규칙 지형)는 해결 능력 제한.
  - 저자들은 계단 오르기나 불규칙 지형처럼 학습 시 역학과 크게 다른 태스크는 FSM만으로 풀기 어려울 수 있으며 추가 학습이 필요할 수 있다고 제한을 명시함.
- **미확인 사항** · Figure 5는 6가지 변형을 질적으로 보여주지만, 태스크 완료 정량 지표는 누락.
  - 에피소드 단위 성공/실패 비율, 시도 횟수, 마무리 동작별 성패 등 조건별 정량 결과가 제공된 텍스트/이미지에서 확인되지 않음.
- **보고상 확인 사항** · FSM 시퀀싱 규칙의 수치적 임계값(범위, 타이밍 등) 미제공.
  - FSM 전환 조건(예: '목표 범위 내 진입 시 latent 직접 제공')은 서술로만 제시되고 구체적 임계값이나 거리 기준은 명시되지 않음.

### 추가 확인이 필요한 사항

- Table 2의 location/strike 조건별 정량 점수(성공률, 방향 코사인 거리 등) 판독 불가
- FSM 전환 임계값(목표 범위 거리, 타이밍 등) 수치 미제공
- 에피소드 단위 시도/성공 횟수 미제공

## E010

**Does CALM enable style-constrained locomotion (heading) via a single high-level controller across run/walk/crouch-walk?**

**비교 설계** · Single high-level controller heading control across styles

**평가 절차** · Train one high-level policy jointly on run, walk with raised shield, and crouch-walk; condition on fixed style and vary direction at random timesteps; quantify style success (human raters) and direction (cosine distance).

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · run; walk with shield up; crouch-walk

### 핵심 결과

Figure 4 qualitatively shows a single high-level controller producing heading for run, walk with shield up, and crouch-walk; the text states the high-level policy was jointly conditioned on these three styles and that evaluation uses human-rater style success and cosine-distance direction, but no numeric per-style outcomes are verifiable from the supplied evidence.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **high-level policy training scope** · jointly conditioned on run, walking with a raised shield, and walk crouching (shared) · `p006_b018`
- **evaluation style conditioning** · fixed style per episode (shared) · `p006_b019`
- **direction variation** · changed at random timesteps (shared) · `p006_b019`
- **style success metric** · human raters (shared) · `p006_b019`
- **direction metric** · cosine distance between requested and actual movement direction (shared) · `p006_b019`
- **heading style** · run (run) · `p007_b007`
- **heading style** · walk, shield up (walk with shield up) · `p007_b008`
- **heading style** · crouch-walk (crouch-walk) · `p007_b009`

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · No numeric heading outcomes (human-rater style success or cosine distance) are present in the supplied text or legible in the supplied page image.
  - The paper references Table 2 Heading column for quantification and names human-rater style success and cosine-distance direction as metrics, but the supplied page 6 text does not include the Table 2 numeric values and the page 7 image does not make Table 2 legible. Whether heading succeeded quantitatively per style is therefore not confirmed by the supplied evidence.
- **해석 범위** · Only run, walk with shield up, and crouch-walk are varied conditions for this heading experiment.
  - The design covers exactly three locomotion styles (run, walk with raised shield, crouch-walk) under one jointly trained high-level controller; results do not generalize to other styles or to zero-shot task solving, which is a separate comparison.

### 추가 확인이 필요한 사항

- Table 2 Heading column numeric values (human-rater style success and cosine distance) for run, walk with shield up, and crouch-walk are not legible in the supplied page image and not included in the supplied text.

## 논문 분석 범위와 한계

- Table 2 appears to report CALM-only scores across styles/finishing motions rather than a direct CALM-vs-ASE row comparison; the ASE comparison is explicit in Table 1 and the user-study accuracy paragraph. Some qualitative figures (Figures 3, 4, 5, 7, 8) are demonstrations rather than controlled comparisons with baselines. Exact numeric values for several Table 2 cells are not fully legible in the supplied text, so those cells are retained as designs with image pages linked but values left for analysis.

---

이 보고서는 Agent가 PDF에서 추출한 분석입니다. 완료 상태는 처리 진행도를 뜻합니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
