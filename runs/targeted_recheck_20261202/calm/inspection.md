# calm — 논문 실험 분석

**찾은 실험 10개 · 분석 완료 10/10개** · 추가 확인 호출 2회

**추가 확인 상태** · 추가 확인 한도 도달 6건 · 추가 자료 없음 1건

## 논문 개요

CALM learns a conditional adversarial latent motion representation and low-level policy, then a high-level policy for direction control, enabling zero-shot task solving via FSM. Empirical comparisons are concentrated in Section 8 (Tables 1–2, user study) and Appendix E/F (Table 3 ablation, Figures 7–10 qualitative and latent analyses).

## 실험 목록

- [E001 — Does CALM's pre-trained encoder and low-level policy outperform ASE in encoder quality, diversity, and controllability?](#e001) · 분석 완료 · 추가 자료 없음
- [E002 — How accurately does CALM perform directional motion control (heading) and zero-shot location/strike tasks across locomotion styles and finishing motions?](#e002) · 분석 완료
- [E003 — Does CALM achieve higher perceived generation accuracy than ASE in a human user study?](#e003) · 분석 완료
- [E004 — Does removing negative samples or latent regularization from CALM pre-training degrade encoder quality, diversity, and accuracy?](#e004) · 분석 완료 · 추가 확인 한도 도달
- [E005 — Can the CALM low-level controller transition naturally between skills on demand in a long episode?](#e005) · 분석 완료 · 추가 확인 한도 도달
- [E006 — Can a high-level policy directly solve standard hierarchical tasks (block, reach, location, strike) with task-specific rewards without style conditioning?](#e006) · 분석 완료 · 추가 확인 한도 도달
- [E007 — Does CALM cluster semantically similar motion classes closer in latent space than ASE?](#e007) · 분석 완료 · 추가 확인 한도 도달
- [E008 — Does CALM smoothly interpolate between semantically connected motions (sprint to crouching idle)?](#e008) · 분석 완료 · 추가 확인 한도 도달
- [E009 — Can CALM solve unseen multi-step tasks (location, strike) zero-shot via FSM without further training?](#e009) · 분석 완료
- [E010 — Does CALM enable style-constrained locomotion (heading) via a single high-level controller across run/walk/crouch-walk?](#e010) · 분석 완료 · 추가 확인 한도 도달

## E001

**Does CALM's pre-trained encoder and low-level policy outperform ASE in encoder quality, diversity, and controllability?**

**비교 설계** · CALM vs ASE on pre-training quantitative metrics

**평가 절차** · Train CALM and ASE low-level encoders/policies on the same 160-clip motion dataset; evaluate Fisher's concentration coefficient (encoder quality), Inception Score (diversity from random latents), and generation accuracy via human raters (40 references × 3 generations each). Report means and standard errors where applicable.

**추가 자료 없음** · 확보한 분석을 표시합니다.

**실험 조건** · CALM vs ASE

### 핵심 결과

CALM outperforms ASE on all three pre-training metrics: lower Fisher’s concentration coefficient (0.23 vs 0.68, lower better), higher Inception Score (19.8±0.1 vs 18.6±0.4), and higher human-rated generation accuracy (78% vs 35%).

### 이 실험이 뒷받침하는 주장

- **CALM learns to encode motions into representations with much better separation (Fisher’s class separability metric).**
  - CALM 0.23, ASE 0.68
  - CALM 0.23 vs ASE 0.68 on Fisher’s concentration coefficient (lower is better), supporting the claim.
- **CALM significantly improves the diversity of generated motion (Inception Score over randomly sampled latents).**
  - CALM 19.8±0.1, ASE 18.6±0.4
  - CALM 19.8±0.1 vs ASE 18.6±0.4, supporting the claim.
- **CALM enables better control over generated motions compared to ASE, increasing accuracy of perceived generation from 35% to 78%.**
  - CALM 78%, ASE 35%
  - Human-rater generation accuracy: CALM 78% vs ASE 35%, directly supporting the claim.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Dataset size/count not verified in supplied text.
  - The design mentions a 160-clip motion dataset, but the supplied page 6 text does not explicitly state the dataset size or name; only Section 5 reference dataset is referenced.
- **해석 범위** · Controllability relies solely on user study accuracy.
  - Controllability is measured only via human raters on similarity classification; no automated controllability metric is reported.

### 논문에 명시된 재현 설정

- **Encoder architecture** · Standard MLP mapping E(M) ↦ z (shared)
- **Policy architecture** · MLP π(s, H(z)) ↦ a, a∈R31 (shared)
- **Conditional discriminator architecture** · Additional input head H(z) for latent parsing, followed by MLP (shared)
- **Diversity latent sampling** · Randomly sampled latents z \~ Z (shared)
- **Controllability user study references** · 40 reference motions (shared)
- **Controllability generations per reference** · 3 generations per reference (shared)
- **Encoder quality** · 0.23 (CALM)
- **Encoder quality** · 0.68 (ASE)
- **Diversity** · 19.8±0.1 (CALM)
- **Diversity** · 18.6±0.4 (ASE)
- **Controllability** · 78 % (CALM)
- **Controllability** · 35 % (ASE)

### 추가 확인이 필요한 사항

- Dataset size (160-clip) not explicitly verified in supplied page 6 text; only Section 5 reference dataset is mentioned.

## E002

**How accurately does CALM perform directional motion control (heading) and zero-shot location/strike tasks across locomotion styles and finishing motions?**

**비교 설계** · CALM directional control and zero-shot task solution by locomotion style and finishing motion

**평가 절차** · Use the pre-trained CALM low-level policy and high-level heading policy. For heading, condition on a fixed style and vary direction at random timesteps; measure style success via human raters and direction via cosine distance. For zero-shot location and strike, compose motions via FSM without further training; report success/accuracy per style and finishing motion (stand idle, celebrate, crouch idle, kick, shield charge, sword swipe).

**실험 조건** · Three locomotion styles: run, walk, crouch-walk. Heading: fixed style, direction changed at random timesteps; style success by human raters, direction by cosine distance between requested and actual movement direction. Zero-shot location: endings stand idle (♂), celebrate arms-up (·), crouch idle (l). Zero-shot strike: endings kick (ê), shield charge (æ), sword swipe (s). Composed via FSM without further training; reported as per-ending scores.

### 핵심 결과

CALM achieves high directional control and zero-shot task scores across styles. Heading style success: run 1.00, walk 0.81, crouch-walk 0.94; heading direction scores: run 0.92, walk 0.92, crouch-walk 0.91. Location scores by style: run 0.98/0.99/0.96 (stand idle/celebrate/crouch idle), walk 0.99/1.00/0.97, crouch-walk 0.98/0.99/0.97. Strike scores by style: run 0.96/1/0.99 (kick/shield charge/sword swipe), walk 0.98/1.00/0.96, crouch-walk 0.99/1.00/0.99. Walk heading style success is the weakest result (0.81), and several strike/location endings fall short of 1.00, indicating strong but imperfect control.

### 이 실험이 뒷받침하는 주장

- **CALM learns a semantically meaningful latent representation and a directable policy; high-level policy controls direction of style-constrained locomotion (run, walk with raised shield, walk crouching) without further training for unseen tasks.**
  - Heading: Run style 1.00 / score 0.92; Walk style 0.81 / score 0.92; Crouch-walk style 0.94 / score 0.91. Location per style: Run 0.98/0.99/0.96; Walk 0.99/1.00/0.97; Crouch-walk 0.98/0.99/0.97. Strike per style: Run 0.96/1/0.99; Walk 0.98/1.00/0.96; Crouch-walk 0.99/1.00/0.99.
  - Table 2 and Section 8.2.1 report style success (human raters) and direction cosine distance for heading, plus per-ending scores for zero-shot location and strike across run/walk/crouch-walk and six finishing motions. Results are high but not perfect (e.g., Walk heading style 0.81; some strike/location endings below 1.0), supporting the claim while qualifying that control is strong yet style- and ending-dependent.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Only mean-style scores and per-ending scores are reported; trial counts and variance for Table 2 are absent.
  - Table 2 gives per-ending scores but does not state the number of episodes/trials per style-finishing combination, confidence intervals, or whether human-rater style success and cosine distance were aggregated across the same trials.
- **해석 범위** · Generalization beyond the tested styles/finishing motions is not demonstrated in Table 2.
  - Heading high-level policy was conditioned on jointly learning run, walking with raised shield, and walk crouching; zero-shot results are limited to the six listed finishing motions and three locomotion styles, not arbitrary styles or tasks.
- **미확인 사항** · Symbol-to-score alignment in Table 2 needs confirmation from the page image.
  - The raw table text interleaves symbols and numbers; exact mapping of each symbol to its score for some cells is ambiguous from the supplied text alone (e.g., whether Run strike ê=1 and æ=0.99 vs. other ordering).

### 논문에 명시된 재현 설정

- **Encoder architecture** · standard MLP mapping E(M) ↦ z (shared)
- **Policy and conditional discriminator input head** · additional input head H(z) for latent parsing, followed by MLP π(s, H(z)) ↦ a (shared)
- **Action dimension** · a ∈ R^31 (shared)
- **Heading styles** · run, walking with raised shield, walk crouching (jointly learned) (shared)
- **Heading evaluation protocol** · high-level policy conditioned on fixed style; direction changed at random timesteps (shared)
- **Heading style metric** · success in generating requested style, measured using human raters (shared)
- **Heading direction metric** · cosine distance between requested and actual movement direction (shared)
- **Zero-shot task composition** · FSM without further training (shared)
- **Location finishing motions** · stand idle (♂), celebrate arms-up (·), crouch idle (l) (shared)
- **Strike finishing motions** · kick (ê), shield charge (æ), sword swipe (s) (shared)
- **Heading style success** · 1 (run)
- **Heading direction score** · 0.92 (run)
- **Location score — stand idle** · 0.98 (run)
- **Location score — celebrate arms-up** · 0.99 (run)
- **Location score — crouch idle** · 0.96 (run)
- **Strike score — kick** · 1 (run)
- **Strike score — shield charge** · 0.99 (run)
- **Strike score — sword swipe** · 0.99 (run)
- **Heading style success** · 0.81 (walk)
- **Heading direction score** · 0.92 (walk)
- **Location score — stand idle** · 0.99 (walk)
- **Location score — celebrate arms-up** · 1 (walk)
- **Location score — crouch idle** · 0.97 (walk)
- **Strike score — kick** · 0.98 (walk)
- **Strike score — shield charge** · 1 (walk)
- **Strike score — sword swipe** · 0.96 (walk)
- **Heading style success** · 0.94 (crouch-walk)
- **Heading direction score** · 0.91 (crouch-walk)
- **Location score — stand idle** · 0.98 (crouch-walk)
- **Location score — celebrate arms-up** · 0.99 (crouch-walk)
- **Location score — crouch idle** · 0.99 (crouch-walk)
- **Strike score — kick** · 0.99 (crouch-walk)
- **Strike score — shield charge** · 1 (crouch-walk)
- **Strike score — sword swipe** · 0.99 (crouch-walk)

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

### 이 실험이 뒷받침하는 주장

- **CALM enables better control over generated motions compared to ASE, increasing accuracy of perceived generation from 35% to 78%**
  - CALM 78%, ASE 35%
  - The user study result directly supports the claim: CALM 78% vs ASE 35% accuracy in human rater classification of generated motion similarity to reference.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Only aggregate accuracy percentages (78% vs 35%) are reported.
  - The paper does not report the number of human raters, inter-rater agreement, or statistical significance for the user study.

### 논문에 명시된 재현 설정

- **Reference motions per model** · 40 (shared)
- **Generations per reference** · 3 (shared)
- **Rater classification task** · classify generated motion as similar or not to reference (shared)
- **Textual description source** · Juravsky et al. \[2022\] (shared)
- **Metric** · percentage of accurate generations % (shared)
- **Model** · CALM (CALM)
- **Model** · ASE (ASE)

### 추가 확인이 필요한 사항

- Number of human raters not reported
- Inter-rater agreement not reported
- Statistical significance not reported

## E004

**Does removing negative samples or latent regularization from CALM pre-training degrade encoder quality, diversity, and accuracy?**

**비교 설계** · Ablation: full CALM vs w/o negative samples vs w/o negative samples and w/o regularization

**평가 절차** · Train ablated pre-training variants on the same motion dataset; evaluate concentration coefficient (↓), generation score (↑), and accuracy (↑) as in Table 1 metrics.

**추가 확인 한도 도달** · 확보한 분석을 표시합니다.

**실험 조건** · full CALM; w/o negative samples; w/o negative samples, w/o regularization

### 핵심 결과

Removing negative samples degrades all metrics (Concentration 0.23→0.24, Generation 19.8±0.11→15.7±0.07, Accuracy 78%→62%). Removing both negative samples and latent regularization degrades further (Concentration 0.35, Generation 12.8±0.05, Accuracy 61%). The full model achieves the best encoder quality (lowest concentration), diversity (highest generation), and accuracy (78%).

### 이 실험이 뒷받침하는 주장

- **Adding each design element (negative samples, latent regularization) further improves generation quality of the model.**
  - Full CALM: Concentration 0.23, Generation 19.8±0.11, Accuracy 78%. w/o negative samples: Concentration 0.24, Generation 15.7±0.07, Accuracy 62%. w/o negative samples, w/o regularization: Concentration 0.35, Generation 12.8±0.05, Accuracy 61%. Both removals degrade all three metrics; removing both degrades most severely.
  - Table 3 shows monotonic improvement across all three metrics as design elements are added: Concentration decreases (0.35 → 0.24 → 0.23), Generation increases (12.8±0.05 → 15.7±0.07 → 19.8±0.11), Accuracy increases (61% → 62% → 78%). This supports the claim, though the gap between full CALM and w/o negative samples is small for Concentration (0.23 vs 0.24).

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Only three conditions are reported: full CALM, w/o negative samples, and w/o negative samples + w/o regularization. No 'w/o regularization only' row exists in Table 3.
  - The ablation isolates two design knobs (negative samples, latent regularization) but does not report a separate condition for removing regularization alone, so the individual contribution of regularization cannot be isolated from the combined removal condition.
- **해석 범위** · Accuracy reflects human classification agreement; Generation is a scalar score with ± standard error but no explicit unit or formula provided in the ablation text.
  - Accuracy is based on human rater classification of generated motions against reference clips (40 motions, 3 per clip), not an automated classifier; Generation score lacks a defined unit in the supplied text.

### 논문에 명시된 재현 설정

- **ablation condition** · full CALM (shared)
- **ablation condition** · w/o negative samples (shared)
- **ablation condition** · w/o negative samples, w/o regularization (shared)
- **removed component** · negative samples from discriminator training (shared)
- **removed component** · latent space regularization term (shared)
- **reference motions selected for generation evaluation** · 40 motions randomly selected from the dataset (shared)
- **generated motions per reference clip** · 3 (shared)
- **initial state sampling** · randomly sampled from the data (shared)
- **evaluation rater task** · human raters classify each generated motion (shared)
- **concentration coefficient formula** · coeff(M) = (sum over Mi,Mj in M of \|\|E(Mi)-E(Mj)\|\|) / (\|M\|^2) divided by (sum over Mi in M, Mk in M' of \|\|E(Mi)-E(Mk)\|\|) / (\|M\|·\|M'\|); reported as average over motion files (shared)
- **metric direction** · Concentration ↓, Generation ↑, Accuracy ↑ (shared)
- **evaluation phase** · pre-training phase ablation (shared)
- **dataset** · same motion dataset used for pre-training (not further specified in supplied text) (shared)

### 추가 확인이 필요한 사항

- pre-training hyperparameters (learning rate, batch size, number of epochs, optimizer) for the ablation runs are not reported in the supplied text
- exact definition/unit of the Generation score is not provided in the supplied text
- whether the 40-motion / 3-per-clip / human-rater protocol from section C.2 applies identically to the Table 3 ablation is not explicitly confirmed
- no separate condition for removing latent regularization alone is reported, so its individual effect cannot be isolated

## E005

**Can the CALM low-level controller transition naturally between skills on demand in a long episode?**

**비교 설계** · Sequential skill transitions within a single long CALM episode

**평가 절차** · Run the low-level policy on a long episode; every 3 seconds sample a new motion clip from the reference dataset and condition the low-level policy on its latent; record sequential transitions.

**추가 확인 한도 도달** · 확보한 분석을 표시합니다.

**실험 조건** · 단일 장기 에피소드에서 3초마다 참조 데이터셋에서 새로운 모션 클립을 샘플링하고 저수준 정책을 해당 잠재 표현으로 조건화하여 순차적 기술 전환을 기록함

### 핵심 결과

단일 장기 에피소드에서 3초마다 새로운 모션 클립을 샘플링해 저수준 정책을 조건화한 결과, Figure 7에 idle/battle ready, sprint, walk slow, bounce walking, attack combo, shield charge, sword swipe left, walk backward, kick, run forward shield raised, turn left, roar hands up, crouch idle, crouch walk 등 15개 기술이 순차적으로 수행된 시연이 제시되었다. PDF 12쪽은 '에이전트가 복잡한 동작 간 전환을 학습했다'고 서술한다. 정량적 성공/실패 지표는 보고되지 않았다.

### 이 실험이 뒷받침하는 주장

- **CALM의 저수준 컨트롤러가 자연스럽고 요구에 따라 기술 간 전환을 수행할 수 있다**
  - Figure 7의 15개 3초 세그먼트가 단일 장기 에피소드에서 순차적으로 수행된 기술 전환을 시각적으로 보여준다.
  - 저자 주장은 PDF 11쪽의 실험 설계 문장과 PDF 12쪽의 'Figure 7에서 에이전트가 복잡한 동작 간 전환을 학습한다'는 진술, 그리고 PDF 13쪽의 Figure 7 캡션(단일 장기 에피소드에서 3초마다 새로운 동작을 샘플링해 순차적으로 수행)에 의해 뒷받침된다. 정량적 성공/실패 지표가 보고되지 않아 지원 정도는 정성적 시연 수준에 국한된다.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 7 캡션과 PDF 12쪽은 전환이 발생했음을 서술하지만, 측정 가능한 결과 수치는 없다.
  - 전환의 자연스러움이나 성공 여부를 정량화한 지표(예: 전환 실패률, 프레임 단위 연속성, 인간 평가 점수)가 보고되지 않았으며, Figure 7은 정성적 시연만 제공한다.

### 논문에 명시된 재현 설정

- **실행 모드** · 저수준 정책을 단일 장기 에피소드에서 실행 (shared)
- **모션 클립 샘플링 간격** · 3 초 (shared)
- **조건화 대상** · 샘플된 모션 클립의 해당 잠재 표현 (shared)
- **모션 클립 출처** · 참조 데이터셋 (shared)
- **에피소드 구성** · 단일 장기 에피소드에서 모션을 순차적으로 수행 (shared)
- **시연 기술** · Idle, battle ready (idle/battle ready)
- **시연 기술** · Sprint (sprint)
- **시연 기술** · Walk slow (walk slow)
- **시연 기술** · Bounce walking (bounce walking)
- **시연 기술** · Attack combo (attack combo)
- **시연 기술** · Shield charge (shield charge)
- **시연 기술** · Sword swipe left (sword swipe left)
- **시연 기술** · Attack combo (attack combo)
- **시연 기술** · Walk backward (walk backward)
- **시연 기술** · Kick (kick)
- **시연 기술** · Run forward, shield raised (run forward shield raised)
- **시연 기술** · Turn left (turn left)
- **시연 기술** · Roar, hands up (roar hands up)
- **시연 기술** · Crouch, idle (crouch idle)
- **시연 기술** · Crouch, walk (crouch walk)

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

**추가 확인 한도 도달** · 확보한 분석을 표시합니다.

**실험 조건** · block, reach, location, strike

### 핵심 결과

고수준 정책이 스타일 컨디셔닝 없이 태스크별 보상과 종료 조건으로 직접 학습되어 블록, 리치, 로케이션, 스트라이크 태스크를 해결하는 장면이 Figure 8에 정성적으로 제시되었다. 블록은 방패로 투사체 차단, 리치는 검 끝을 목표 위치에 도달, 로케이션은 루트를 목표 위치에 도달, 스트라이크는 대상을 타격하는 동작을 학습했다. 정량적 성공률이나 학습 곡선은 보고되지 않았다.

### 이 실험이 뒷받침하는 주장

- **고수준 정책이 스타일 컨디셔닝 없이 태스크별 보상으로 블록, 리치, 로케이션, 스트라이크 태스크를 직접 해결할 수 있다.**
  - Figure 8 (a)-(d)는 네 태스크 각각에서 고수준 정책이 저수준 정책을 제어하는 장면을 보여준다. 텍스트는 블록(방패 투사체 차단), 리치(검 끝 목표 위치 도달), 로케이션(루트 목표 위치 도달), 스트라이크(대상 타격) 보상과 종료 조건을 명시한다.
  - Figure 8의 네 서브피겨는 고수준 정책이 저수준 정책을 직접 제어하며 태스크별 목적 함수를 최적화함을 시각적으로 보여준다. 텍스트는 각 태스크의 보상과 종료 조건을 명시하고, 블록과 리치에서 구체적 동작 학습을 서술한다. 그러나 정량적 성공률, 에피소드 수, 학습 곡선은 보고되지 않아 정성적 시연 수준의 증거에 그친다.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 8의 네 서브피겨는 각 태스크에서 고수준 정책이 저수준 정책을 제어하는 장면을 보여준다.
  - Figure 8은 정성적 시연만 제공하며, 성공률, 에피소드 수, 학습 곡선 등 정량적 결과는 보고되지 않았다.
- **해석 범위** · 텍스트는 네 태스크 모두에서 고수준 정책이 태스크별 보상을 최적화하며 동작을 학습한다고 서술한다.
  - 고수준 정책이 태스크별 보상으로 직접 학습할 수 있음을 시사하지만, 정량적 성능 지표 부재로 일반화 가능성이나 신뢰도를 판단할 수 없다.

### 논문에 명시된 재현 설정

- **보상 함수** · r\_block^t = 1(projectile blocked by shield) (block)
- **종료 조건** · 투사체가 방패에 맞으면 성공 종료 (block)
- **보상 함수** · r\_reach^t = -4\|\|x\_sword^t - x\*\|\|^2 (reach)
- **종료 조건** · 검 끝이 목표 위치 x\*에 도달 (reach)
- **보상 함수** · r\_location^t = exp(-0.5\|\|x\* - x\_root^t\|\|^2) (location)
- **종료 조건** · 루트가 목표 위치 x\*에 도달 (location)
- **보상 함수** · r\_strike^t = 1 - u\_up · u\* (strike)
- **종료 조건** · 검 이외의 요소로 대상을 터치하면 환경 종료 (strike)
- **스타일 컨디셔닝** · 사용 안 함 (shared)
- **고수준 정책 학습 방식** · 저수준 정책을 직접 제어하며 태스크별 목적 함수 최적화 (shared)
- **평가 단위** · 태스크 에피소드 task episodes (shared)
- **결과 제시 방식** · Figure 8 정성적 시연 이미지 (a) Block, (b) Reach, (c) Location, (d) Strike (shared)
- **참조 그림** · Figure 8 (shared)
- **부록 섹션** · E.3 Downstream tasks (shared)
- **태스크 설명** · 투사체가 에이전트에게 던져지고 방패로 차단해야 함 (shared)
- **태스크 설명** · 검 끝을 지정된 x\* 위치로 가져가야 함 (shared)
- **태스크 설명** · 캐릭터가 목표 위치 x\*에 도달해야 함 (shared)
- **태스크 설명** · 대상을 검으로 타격해야 함 (shared)

### 추가 확인이 필요한 사항

- 고수준 정책의 학습 하이퍼파라미터(학습률, 네트워크 아키텍처, 에피소드 수 등)가 보고되지 않음
- 각 태스크의 정량적 성공률 또는 성능 지표가 보고되지 않음
- 학습 곡선이나 수렴 여부가 보고되지 않음
- 보상 수식의 일부 조각이 누락되어 정확한 수식을 완전히 재구성하기 어려움

## E007

**Does CALM cluster semantically similar motion classes closer in latent space than ASE?**

**비교 설계** · CALM vs ASE latent-space class proximity

**평가 절차** · Encode each reference motion with each method's encoder; compute average pairwise distance between motion groups; compare diagonal (within-class) distances and inspect t-SNE of CALM representation.

**추가 확인 한도 도달** · 확보한 분석을 표시합니다.

**실험 조건** · CALM vs ASE latent-space encoders applied to the same reference motion dataset; motion classes split into roughly 5 categories: Walking motions, Sword attacks, Shield attacks, Turning motions, Idle motions.

### 핵심 결과

CALM shows lower within-class (diagonal) pairwise latent distances than ASE in Figure 9, consistent with CALM clustering semantically similar motion classes closer; ASE does not maintain semantic relations between motion classes. CALM t-SNE (Figure 10) qualitatively shows same-clip sub-sequences in proximity, but t-SNE does not preserve global structure and no ASE t-SNE is shown. Outcomes are qualitative; exact distances and significance are not reported.

### 이 실험이 뒷받침하는 주장

- **CALM clusters motion groups closer in latent space than ASE, shown by lower diagonal (within-class) distances in Figure 9, indicating stronger semantic meaning where similar motions are clustered closely.**
  - CALM within-class distances are lower (darker diagonal) than ASE; ASE does not maintain semantic relations between motion classes.
  - Figure 9 heatmaps show CALM diagonal cells darker (lower distance/higher proximity) than ASE diagonal cells; ASE off-diagonal cells are comparably dark, indicating ASE does not preserve semantic relations between classes. Supports the claim qualitatively; no exact numeric distances or statistical test are reported.
- **CALM t-SNE (Figure 10) suggests sub-sequences from the same motion clip receive similar representations and reside in proximity.**
  - Qualitative proximity of same-clip sub-sequences in CALM t-SNE, with global-structure caveat.
  - Authors caveat that t-SNE does not preserve global structure; the proximity observation is qualitative and limited to sub-sequences of the same clip, not cross-class semantic clustering.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 9 provides heatmaps and colorbars but no cell-level numeric values; text states ASE does not maintain semantic relations without quoting distances.
  - No exact pairwise distance values, no statistical significance test, and no ASE t-SNE panel are reported; ASE conclusion is textual only.
- **해석 범위** · Figure 10 is CALM-only t-SNE with labeled subset of \~180 motions; authors explicitly note the global-structure limitation.
  - t-SNE does not preserve global structure, so Figure 10 cannot by itself establish cross-class semantic clustering; it only suggests same-clip sub-sequence proximity.
- **미확인 사항** · Text truncation at PDF 14쪽 prevents full capture of the ASE semantic-relation statement.
  - The sentence about ASE distances is cut off in the supplied text ('...between motion'), so the exact ASE finding wording is incomplete.

### 논문에 명시된 재현 설정

- **Reference motion dataset categories** · Walking motions, Sword attacks, Shield attacks, Turning motions, Idle motions (roughly 5 categories) (shared)
- **Number of motions in reference dataset** · approximately 180 (shared)
- **Encoding procedure** · Encode each motion in the reference dataset using each method's respective encoder (shared)
- **Distance metric** · Average pairwise distance between motion groups (shared)
- **Figure 9 color scale meaning** · Darker colors represent higher pairwise-latent-space proximity (lower distance) between the two motion classes (shared)
- **CALM colorbar range** · 1.00 to 1.25 (CALM)
- **ASE colorbar range** · 1.15 to 1.40 (ASE)
- **t-SNE method** · t-SNE \[Van der Maaten and Hinton 2008\] (CALM)
- **t-SNE labeling scope** · Only a subset of motions labeled for clarity (CALM)
- **Comparison basis** · Diagonal (within-class) distances in Figure 9 (shared)
- **Interpretation of lower diagonal distance** · Stronger semantic meaning – similar motions clustered closely within latent space (shared)

### 추가 확인이 필요한 사항

- Exact ASE sentence after 'between motion' is truncated in supplied text.
- Exact pairwise distance values for CALM and ASE cells are not reported; only heatmap colors/colorbars are visible.
- No statistical significance test or confidence intervals for the distance comparison are reported.
- No ASE t-SNE panel is provided for comparison with CALM Figure 10.

## E008

**Does CALM smoothly interpolate between semantically connected motions (sprint to crouching idle)?**

**비교 설계** · Latent interpolation demonstration within CALM

**평가 절차** · Encode 'sprint' and 'crouching idle' motions; linearly interpolate between their latents over time; condition the low-level policy on the interpolated latents and observe motion transition.

**추가 확인 한도 도달** · 확보한 분석을 표시합니다.

**실험 조건** · interpolation parameter from sprint encoding (0.0) to crouching idle encoding (1.0)

### 핵심 결과

CALM produces a continuous, human-like transition from sprinting to crouching idle as the latent interpolation parameter moves from 0.0 to 1.0, with speed and height decreasing while the character maintains a walking-like motion throughout.

### 이 실험이 뒷받침하는 주장

- **CALM smoothly transitions between sprint and crouching idle, decreasing both speed and height while continuously performing a form of walking motion.**
  - Figure 3e shows a continuous sequence of humanoid frames transitioning from sprinting to crouching idle, with the graph below showing velocity dropping from \~6 to \~0 and height dropping as the interpolation parameter goes from 0.0 to 1.0.
  - The authors' qualitative claim is directly supported by Figure 3e and its accompanying graph, which show continuous frame-by-frame transition and monotonic decreases in velocity and height across the interpolation parameter from 0.0 to 1.0. No statistical test or quantitative metric is reported for this demonstration.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · No quantitative outcome values are reported for the interpolation; only visual/qualitative description is given.
  - The paper provides only a qualitative demonstration (Figure 3e) with no reported quantitative metric, statistical test, or exact numeric values for speed/height at specific interpolation points. The graph axes lack precise tick labels for the height curve, so exact values cannot be extracted.

### 논문에 명시된 재현 설정

- **encoder architecture** · standard MLP mapping E(M) ↦ z (shared)
- **policy input head** · additional input head H(z) for latent parsing, followed by MLP π(s, H(z)) ↦ a (shared)
- **action dimension** · a∈R31 (shared)
- **source motion** · sprint (sprint encoding)
- **source motion** · crouching idle (crouching idle encoding)
- **interpolation parameter range** · 0.0 to 1.0 (interpolated encodings over time)
- **interpolation method** · linear interpolation between encodings over time (interpolated encodings over time)
- **conditioning target** · low-level policy conditioned on interpolated latents (interpolated encodings over time)

### 추가 확인이 필요한 사항

- exact numeric values of velocity and height at specific interpolation points (graph axes not precisely labeled in supplied image)
- whether interpolation is explicitly linear or another schedule (text says 'interpolate between their encodings over time' without specifying linear)

## E009

**Can CALM solve unseen multi-step tasks (location, strike) zero-shot via FSM without further training?**

**비교 설계** · Zero-shot FSM task solving on location and strike

**평가 절차** · Combine the pre-trained low-level controller and high-level locomotion policy; use an FSM to sequence reference motions (e.g., run toward target then kick/sword/shield) without task-specific training or reward redesign; evaluate task completion qualitatively and via Table 2 scores.

**실험 조건** · 두 조건: location task(목표 지점에 도달해 머무름, 마무리 동작: stand idle/celebrate/crouch idle), strike task(대상에 도달해 쓰러뜨림, 마무리 동작: kick/shield charge/sword swipe). 두 조건 모두 사전 학습된 저수준 컨트롤러와 고수준 이동 정책을 결합하고, FSM이 참조 동작 시퀀스를 순서대로 명령하며, 추가 학습이나 태스크별 보상 재설계 없음.

### 핵심 결과

Figure 5의 질적 예시 6개(location 2개, strike 4개)가 추가 학습 없이 FSM으로 태스크를 해결함을 보여줌. Table 2 정량 결과는 location 태스크 0.96\~0.99, strike 태스크 0.96\~1.00, heading 태스크 0.91\~0.92로 보고되어 정량적 완료율을 확인할 수 있음. 저자는 추가 학습/보상 재설계 없이 FSM 순차 명령으로 인간\_like 동작 구성이 태스크를 해결한다고 주장함.

### 이 실험이 뒷받침하는 주장

- **CALM solves unseen multi-step tasks zero-shot via FSM without further training or task-specific reward design**
  - Qualitative success shown in Figure 5 for all six location/strike variants; Table 2 reports quantitative scores: location 0.96–0.99 across run/walk/crouch-walk and stand idle/celebrate/crouch idle endings, strike 0.96–1.00 across kick/shield charge/sword swipe endings, and heading scores 0.91–0.92.
  - Authors claim zero-shot task solving via FSM sequencing of pre-trained motions; Figure 5 qualitatively shows six location/strike variants and Table 2 quantitatively confirms high scores (location 0.96–0.99, strike 0.96–1.00, heading 0.91–0.92), providing both qualitative and quantitative support.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 2 헤더와 전 행을 판독 가능. Location: Run(♂ 0.98, · 0.99, l 0.96), Walk(♂ 0.99, · 1, l 0.97), Crouch Walk(♂ 0.98, · 0.99, l 0.97). Strike: Run(ê 0.96, æ 1, s 0.99), Walk(ê 0.98, æ 1, s 0.96), Crouch Walk(ê 0.99, æ 1, s 0.99). Heading: Run(Style 1, Score 0.92), Walk(Style 0.81, Score 0.92), Crouch Walk(Style 0.94, Score 0.91).
  - Table 2가 location/strike 정량 결과를 제공하며, 조건별 수치(성공률/스타일 생성 정확도 및 방향 cosine distance 유사도)를 확인할 수 있음. 모든 점수가 0.96 이상으로 높은 성능을 보임.
- **해석 범위** · FSM 로버스트니스 한계: 훈련과 역학이 크게 다른 태스크(계단, 불규칙 지형)는 해결 능력 제한.
  - 저자들은 계단 오르기나 불규칙 지형처럼 학습 시 역학과 크게 다른 태스크는 FSM만으로 풀기 어려울 수 있으며 추가 학습이 필요할 수 있다고 제한을 명시함.
- **미확인 사항** · Figure 5는 6가지 변형을 질적으로 보여주지만, 태스크 완료 정량 지표는 누락.
  - 에피소드 단위 성공/실패 비율, 시도 횟수, 마무리 동작별 성패 등 조건별 정량 결과가 제공된 텍스트/이미지에서 확인되지 않음.
- **보고상 확인 사항** · FSM 시퀀싱 규칙의 수치적 임계값(범위, 타이밍 등) 미제공.
  - FSM 전환 조건(예: '목표 범위 내 진입 시 latent 직접 제공')은 서술로만 제시되고 구체적 임계값이나 거리 기준은 명시되지 않음.

### 논문에 명시된 재현 설정

- **사전 학습된 저수준 컨트롤러 + 고수준 이동 정책 재사용** · 추가 학습 없이 재사용 (shared)
- **작업 순서 결정 방식** · FSM(유한 상태 기계) 시퀀싱 (shared)
- **태스크별 보상 재설계** · 없음(off) (shared)
- **추가 학습** · 없음(zero-shot) (shared)
- **목표 조건** · 목표 위치(깃발 주변 원)에 도달해 머무름 (location)
- **마무리 동작 후보** · stand idle, celebrate(arms-up), crouch idle (location)
- **목표 조건** · 대상에 도달해 쓰러뜨림 (strike)
- **마무리 동작 후보** · kick, shield charge, sword swipe (strike)
- **방향 입력 표현** · 캐릭터 로컬 좌표계의 목표 위치 방향 벡터 (shared)
- **근접 시 저수준 정책 입력** · 요청 동작에 해당하는 latent 직접 제공 (shared)
- **액션 차원** · 31 (shared)
- **인코더/정책/판별자 구조** · 인코더 MLP E(M)↦z; 정책과 조건 판별자는 추가 입력 헤드 H(z) 뒤 MLP π(s,H(z))↦a (shared)
- **시연 변형** · (a) Run, then Crouch-idle; (b) Crouch-walk, then Roar (location)
- **시연 변형** · (c) Crouch-walk, then Sword-swing left; (d) Run, then Shield-charge; (e) Crouch-walk, then Shield-swipe; (f) Walk, then Kick (strike)

### 추가 확인이 필요한 사항

- FSM 전환 임계값(목표 범위 거리, 타이밍 등) 수치 미제공
- 에피소드 단위 시도/성공 횟수 미제공

## E010

**Does CALM enable style-constrained locomotion (heading) via a single high-level controller across run/walk/crouch-walk?**

**비교 설계** · Single high-level controller heading control across styles

**평가 절차** · Train one high-level policy jointly on run, walk with raised shield, and crouch-walk; condition on fixed style and vary direction at random timesteps; quantify style success (human raters) and direction (cosine distance).

**추가 확인 한도 도달** · 확보한 분석을 표시합니다.

**실험 조건** · run; walk with shield up; crouch-walk

### 핵심 결과

Figure 4 qualitatively shows a single high-level controller producing heading for run, walk with shield up, and crouch-walk; the text states the high-level policy was jointly conditioned on these three styles and that evaluation uses human-rater style success and cosine-distance direction, but no numeric per-style outcomes are verifiable from the supplied evidence.

### 이 실험이 뒷받침하는 주장

- **A single high-level controller can learn to control the low-level policy for Heading, producing motions with similar characteristics in the requested direction across run, walk with raised shield, and crouch-walk.**
  - Figure 4 shows heading examples for all three styles; text states high-level policy was conditioned on jointly learning run, walking with raised shield, and walk crouching.
  - The authors state this method choice and show qualitative examples in Figure 4; Table 2 heading column is referenced for quantification but its numeric values are not legible in the supplied page image, so the strength of quantitative support cannot be verified from the supplied text alone.
- **Evaluation reports style success using human raters and direction using cosine distance between requested and actual movement direction.**
  - Protocol described; metrics named but values not supplied.
  - This is the stated evaluation protocol; no numeric human-rater success or cosine-distance values are visible in the supplied text/image, so outcomes remain unverified quantitatively.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · No numeric heading outcomes (human-rater style success or cosine distance) are present in the supplied text or legible in the supplied page image.
  - The paper references Table 2 Heading column for quantification and names human-rater style success and cosine-distance direction as metrics, but the supplied page 6 text does not include the Table 2 numeric values and the page 7 image does not make Table 2 legible. Whether heading succeeded quantitatively per style is therefore not confirmed by the supplied evidence.
- **해석 범위** · Only run, walk with shield up, and crouch-walk are varied conditions for this heading experiment.
  - The design covers exactly three locomotion styles (run, walk with raised shield, crouch-walk) under one jointly trained high-level controller; results do not generalize to other styles or to zero-shot task solving, which is a separate comparison.

### 논문에 명시된 재현 설정

- **high-level policy training scope** · jointly conditioned on run, walking with a raised shield, and walk crouching (shared)
- **evaluation style conditioning** · fixed style per episode (shared)
- **direction variation** · changed at random timesteps (shared)
- **style success metric** · human raters (shared)
- **direction metric** · cosine distance between requested and actual movement direction (shared)
- **heading style** · run (run)
- **heading style** · walk, shield up (walk with shield up)
- **heading style** · crouch-walk (crouch-walk)

### 추가 확인이 필요한 사항

- Table 2 Heading column numeric values (human-rater style success and cosine distance) for run, walk with shield up, and crouch-walk are not legible in the supplied page image and not included in the supplied text.

## 논문 분석 범위와 한계

- Table 2 appears to report CALM-only scores across styles/finishing motions rather than a direct CALM-vs-ASE row comparison; the ASE comparison is explicit in Table 1 and the user-study accuracy paragraph. Some qualitative figures (Figures 3, 4, 5, 7, 8) are demonstrations rather than controlled comparisons with baselines. Exact numeric values for several Table 2 cells are not fully legible in the supplied text, so those cells are retained as designs with image pages linked but values left for analysis.

---

분석 완료는 형식과 출처 검사를 통과해 보고서에 표시할 수 있는 분석이 있다는 뜻입니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
