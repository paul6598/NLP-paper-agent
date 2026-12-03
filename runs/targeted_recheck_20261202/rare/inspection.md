# rare — 논문 실험 분석

**찾은 실험 8개 · 분석 완료 8/8개** · 추가 확인 호출 2회

**추가 확인 상태** · 추가 확인 한도 도달 1건 · 추가 자료 없음 1건 · 재분석 실패 1건

## 논문 개요

RARe (Risk-Aware Repetition) replaces greedy terminal bootstrapping in open-loop action repetition with expected skip evaluation under a skip-evaluation policy πe. Empirical comparisons span six grid worlds and four continuous-control environments, plus ablations, non-stationary grid conditions, a TAAC loop-type comparison, and dummy-environment timing benchmarks.

## 실험 목록

- [E001 — Does expected skip evaluation improve reward AUC, risk per step, and risk-aware optimal decisions versus fixed-frequency and open-loop baselines on grid worlds?](#e001) · 분석 완료
- [E002 — Does expected skip evaluation improve reward AUC versus fixed-frequency, open-loop, and closed-loop baselines on continuous-control and Safe RL tasks?](#e002) · 분석 완료 · 추가 확인 한도 도달
- [E003 — Does the separate evaluation critic or the expected skip backup explain RARe's gains, and is expected skip evaluation distinct from Expected SARSA on the action critic?](#e003) · 분석 완료 · 추가 자료 없음
- [E004 — Does expected skip evaluation remain useful under non-stationary grid dynamics compared to UTE?](#e004) · 분석 완료 · 재분석 실패
- [E005 — How do open-loop RARe-se and closed-loop TAAC compare in reward AUC across action dimensions (Pendulum vs HalfCheetah)?](#e005) · 분석 완료
- [E006 — What is the training and inference computational cost of each method on dummy data?](#e006) · 분석 완료
- [E007 — How many parameters do the methods use at inference and during training?](#e007) · 분석 완료
- [E008 — What are the reference scores (random and expert) used for normalized AUC normalization?](#e008) · 분석 완료

## E001

**Does expected skip evaluation improve reward AUC, risk per step, and risk-aware optimal decisions versus fixed-frequency and open-loop baselines on grid worlds?**

**비교 설계** · RARe-sh and RARe-se vs DDQN, TempoRL, UTE on six grid environments (Cliff, Bridge, ZigZag, RCliff, RBridge, RZigZag)

**평가 절차** · Train each method on each grid environment for its budget (Table 7); evaluate without exploration every 1% of training over all start–goal cases; summarize with interquartile mean and 95% bootstrap CI; RARe-sh uses behavior ϵ for πe, RARe-se uses independent πe schedule (Table 7).

**실험 조건** · Six grid environments: Cliff, Bridge, ZigZag (standard); RCliff, RBridge, RZigZag (randomized). Methods: DDQN, TempoRL, UTE, RARe-sh, RARe-se.

### 핵심 결과

RARe variants (RARe-sh, RARe-se) achieve the highest normalized reward AUC in all six grid environments compared to DDQN, TempoRL, and UTE. Both RARe variants also achieve lower risk per step and higher RODR than TempoRL and UTE in all six environments, with the text claiming paired 95% CIs exclude zero in every comparison. On RBridge, RARe-se significantly improves AUC (.397→.495), risk (7.64→6.50), and RODR (.149→.357) over TempoRL. On CliffWalking, RARe-se matches TempoRL reward while reducing risk (3.70→2.97) and improving RODR (.291→.411).

### 이 실험이 뒷받침하는 주장

- **RARe variants achieve highest normalized AUC in all six grid environments**
  - RARe-se highest on Cliff (.705), ZigZag (.685), RBridge (.495), RZigZag (.369); RARe-sh highest on Bridge (.766), RCliff (.763).
  - Table 1 shows RARe-se or RARe-sh has the highest mean AUC in every column (Cliff, Bridge, ZigZag, RCliff, RBridge, RZigZag). Text in PDF 7쪽 confirms this statement.
- **Both RARe variants incur lower Risk per step and achieve higher RODR than TempoRL and UTE in all six environments, with paired 95% CI excluding zero in every comparison**
  - Risk per step: RARe-sh/RARe-se lower than TempoRL/UTE in all 6 envs. RODR: RARe-sh/RARe-se higher than TempoRL/UTE in all 6 envs.
  - Tables 2 and 3 show RARe-sh and RARe-se values are consistently lower (risk) and higher (RODR) than TempoRL and UTE across all six columns. Text in PDF 8쪽 explicitly states the CI exclusion claim.
- **RARe-se raises normalized AUC of TempoRL from .397 to .495 on RBridge, reduces Risk per step from 7.64 to 6.50, and more than doubles RODR from .149 to .357**
  - Confirmed by Table values.
  - Specific numeric comparison cited in text PDF 8쪽 matches values in Tables 1, 2, 3.
- **On CliffWalking, RARe-se matches the reward of TempoRL while reducing Risk per step from 3.70 to 2.97 and raising RODR from .291 to .411**
  - Confirmed by Table values.
  - Text PDF 8쪽 cites these values; Tables confirm RARe-se AUC .705 vs TempoRL .699 (close), Risk 2.97 vs 3.70, RODR .411 vs .291.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table cells show mean\[CI\] but no significance stars or markers.
  - Tables report IQM with 95% bootstrap CI but do not explicitly mark which pairwise comparisons are statistically significant in the table cells themselves; significance claims are made in the text.
- **해석 범위** · Risk and RODR metrics require known dynamics and exact Qπ, limiting direct applicability to unknown environments.
  - Results are specific to grid worlds with known dynamics where exact Qπ is available for risk computation; continuous control results are separate.

### 논문에 명시된 재현 설정

- **Random seeds** · 20 (shared)
- **Summary statistic** · interquartile mean (IQM) with 95% bootstrap confidence intervals (shared)
- **Evaluation checkpoints** · every 1% of training over post-warm-up period (shared)
- **Evaluation policy** · without exploration (shared)
- **Evaluation cases** · all start–goal cases (shared)
- **Grid size** · 8 × 12 (shared)
- **Actions** · 4 (shared)
- **Episode limit** · 100 steps (shared)
- **Step reward** · -1 (shared)
- **Hazard reward** · -100 (shared)
- **Maximum skip J** · 6 (shared)
- **Optimizer** · Adam (shared)
- **Learning rate** · 1 × 10−3 (shared)
- **Batch size** · 64 (shared)
- **Discount γ** · 0.99 (shared)
- **Polyak τ** · 0.005 (shared)
- **Hidden layers** · 2 (shared)
- **Hidden width** · 64 (shared)
- **Critic loss** · Huber (shared)
- **Behavior exploration decay** · ϵ: 1→0 linearly over remaining training steps after warm-up (shared)
- **Warm-up behavior** · actions and skip lengths sampled uniformly (shared)
- **Skip network hidden width** · 64 (shared)
- **Skip replay** · shared across open-loop methods; stores contiguous sub-segments (shared)
- **Training steps** · 15,000 (Cliff)
- **Warm-up steps** · 2,000 (Cliff)
- **Replay size** · 15,000 (Cliff)
- **Skip replay size** · 45,000 (Cliff)
- **Cases** · 1 (Cliff)
- **ϵ of πe (RARe-se)** · .2→.01 (first half) (Cliff)
- **Training steps** · 40,000 (Bridge)
- **Warm-up steps** · 3,000 (Bridge)
- **Replay size** · 40,000 (Bridge)
- **Skip replay size** · 120,000 (Bridge)
- **Cases** · 1 (Bridge)
- **ϵ of πe (RARe-se)** · .2→.01 (Bridge)
- **Training steps** · 50,000 (ZigZag)
- **Warm-up steps** · 3,000 (ZigZag)
- **Replay size** · 50,000 (ZigZag)
- **Skip replay size** · 150,000 (ZigZag)
- **Cases** · 1 (ZigZag)
- **ϵ of πe (RARe-se)** · .3→.01 (first half) (ZigZag)
- **Training steps** · 50,000 (RCliffWalking)
- **Warm-up steps** · 2,000 (RCliffWalking)
- **Replay size** · 50,000 (RCliffWalking)
- **Skip replay size** · 150,000 (RCliffWalking)
- **Cases** · 16 (RCliffWalking)
- **ϵ of πe (RARe-se)** · .1→.01 (RCliffWalking)
- **Training steps** · 150,000 (RBridge)
- **Warm-up steps** · 3,000 (RBridge)
- **Replay size** · 100,000 (RBridge)
- **Skip replay size** · 300,000 (RBridge)
- **Cases** · 256 (RBridge)
- **ϵ of πe (RARe-se)** · .2→.01 (RBridge)
- **Training steps** · 200,000 (RZigZag)
- **Warm-up steps** · 3,000 (RZigZag)
- **Replay size** · 100,000 (RZigZag)
- **Skip replay size** · 300,000 (RZigZag)
- **Cases** · 256 (RZigZag)
- **ϵ of πe (RARe-se)** · .2→.01 (RZigZag)
- **πe policy** · behavior ϵ (matches behavior exploration level) (RARe-sh)
- **πe policy** · independent schedule (Table 7) (RARe-se)
- **Loop model** · ✗ (fixed-frequency) (DDQN)
- **Loop model** · OPEN (TempoRL)
- **Loop model** · OPEN (UTE)
- **Loop model** · OPEN (RARe-sh)
- **Loop model** · OPEN (RARe-se)
- **Skip networks** · 10 (UTE)
- **Bootstrap mask probability** · 0.5 (UTE)
- **λ** · -1.5 (UTE)
- **UCB** · over 9 values (UTE)
- **Evaluation critic** · added; same architecture and learning rate as base critic; used only to build training targets (RARe-se)
- **Evaluation critic** · none; uses base critic (RARe-sh)

## E002

**Does expected skip evaluation improve reward AUC versus fixed-frequency, open-loop, and closed-loop baselines on continuous-control and Safe RL tasks?**

**비교 설계** · RARe-sh and RARe-se vs DDPG, TAAC, TempoRL, UTE on four continuous environments (MountainCar, PointMaze, Goal, Button)

**평가 절차** · Train each method on each continuous environment for its budget (Table 8); evaluate without exploration at the schedule in Table 8; normalize scores using Table 15 references; summarize with IQM and 95% bootstrap CI; scalarized reward ˜R = wr·R − wc·C for Goal/Button.

**추가 확인 한도 도달** · 확보한 분석을 표시합니다.

**실험 조건** · Four continuous environments: MountainCar, PointMaze (continuous control); Goal, Button (Safe RL). Methods: DDPG (fixed-frequency), TAAC (closed-loop), TempoRL (open-loop), UTE (open-loop), RARe-sh (open-loop, expected skip with base critic), RARe-se (open-loop, expected skip with evaluation critic).

### 핵심 결과

RARe-se achieves the highest normalized reward AUC in all four environments (MountainCar .675\[.649,.703\], PointMaze .687\[.566,.750\], Goal .685\[.523,.793\], Button .656\[.540,.754\]). RARe-sh is close behind on all four (.664\[.626,.694\], .642\[.557,.697\], .596\[.481,.740\], .597\[.529,.681\]). Both RARe variants significantly exceed DDPG and TAAC on Goal and Button; on PointMaze both RARe variants significantly exceed DDPG while TempoRL/UTE/TAAC CIs against DDPG include zero. On MountainCar, RARe-se and TempoRL are effectively tied. Across all four environments, both RARe variants separate from DDPG and TAAC more consistently than TempoRL and UTE, and neither RARe variant is significantly worse than any baseline. RARe-se scores above RARe-sh on all four tasks, though not significantly.

### 이 실험이 뒷받침하는 주장

- **Expected skip evaluation (RARe-sh and RARe-se) improves normalized reward AUC versus fixed-frequency, open-loop, and closed-loop baselines on continuous-control and Safe RL tasks.**
  - RARe-se AUC: MountainCar .675\[.649,.703\], PointMaze .687\[.566,.750\], Goal .685\[.523,.793\], Button .656\[.540,.754\]. RARe-sh AUC: MountainCar .664\[.626,.694\], PointMaze .642\[.557,.697\], Goal .596\[.481,.740\], Button .597\[.529,.681\]. Baselines: DDPG .017/.511/.298/.386; TAAC .523/.604/.401/.327; TempoRL .674/.613/.588/.545; UTE .632/.607/.567/.636 (order: MountainCar, PointMaze, Goal, Button).
  - Table 4 shows RARe-se highest in all four environments; RARe-sh is second-highest on MountainCar, PointMaze, Goal, and Button. Both RARe variants significantly exceed DDPG and TAAC on Goal/Button and separate from DDPG/TAAC more consistently than TempoRL/UTE. RARe-se is not significantly worse than any baseline and is above RARe-sh on all four tasks (not significant). RARe-se and TempoRL are effectively tied on MountainCar, so the improvement over open-loop baselines is not uniform across every environment.
- **Scalarized reward ˜R = wr·R − wc·C is used for Goal/Button Safe RL tasks.**
  - wr=10.0; wc=0.1 (Goal), wc=0.05 (Button).
  - Method choice confirmed in text; wr=10.0 both, wc=1×10⁻¹ Goal, wc=5×10⁻² Button. This is a setting, not an outcome.
- **All main results computed over 20 random seeds with IQM and 95% bootstrap CI.**
  - 20 seeds per method per environment; IQM with 95% bootstrap CI.
  - Evaluation protocol stated in Section 5 and reflected in Table 4 CI brackets.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · No explicit p-values or paired-test statistics are given for the continuous-environment comparisons.
  - Table 4 reports IQM with 95% bootstrap CI but does not report p-values or exact paired-test statistics; significance claims in the text are qualitative (CI excludes zero / includes zero).
- **해석 범위** · MountainCar: RARe-se .675\[.649,.703\] vs TempoRL .674\[.638,.696\] — effectively tied per text.
  - RARe-se and TempoRL are effectively tied on MountainCar, so expected skip evaluation does not improve over every open-loop baseline in every environment; the advantage is clearer on PointMaze, Goal, and Button.
- **미확인 사항** · Figure 7 learning curves are present as an image but no numeric per-checkpoint data is extractable from supplied text.
  - The figure on page 27 (Figure 7) is referenced as a supporting view but its exact per-checkpoint values are not legible from the supplied text; only Table 4 numeric AUC values are usable.

### 논문에 명시된 재현 설정

- **Random seeds** · 20 per method per environment (HalfCheetah uses 3, not in this table) seeds (shared)
- **Metric** · Normalized reward AUC: integrate normalized score over post-warm-up evaluation checkpoints t1..tK, AUC\_norm = 1/(tK−t1) ∫\_\{t1\}^\{tK\} score\_norm(t) dt (shared)
- **Summary statistic** · Interquartile mean (IQM) with 95% bootstrap confidence intervals (shared)
- **Training steps** · MountainCar 50,000; PointMaze 200,000; Goal 52,000; Button 65,000 steps (shared)
- **Warm-up steps** · MountainCar 5,000; PointMaze 5,000; Goal 2,000; Button 5,000 steps (shared)
- **Episode limit** · MountainCar 999; PointMaze 600; Goal 1,000; Button 1,000 steps (shared)
- **Hidden width** · MountainCar 64; PointMaze 128; Goal 64; Button 64 (shared)
- **Maximum skip J** · MountainCar 10; PointMaze 10; Goal 5; Button 5 (shared)
- **Learning rate schedule** · constant for MountainCar, PointMaze, Goal, Button (shared)
- **Replay size** · MountainCar 50,000; PointMaze 200,000; Goal 52,000; Button 65,000 transitions (shared)
- **Skip replay size** · MountainCar 120,000; PointMaze 305,000; Goal 100,000; Button 120,000 transitions (shared)
- **Skip ε decay steps** · MountainCar 45,000; PointMaze 100,000; Goal 50,000; Button 60,000 steps (shared)
- **σe (RARe-se)** · MountainCar .1→.001; PointMaze .2→0; Goal .05→.005; Button .02→0 (RARe-se)
- **σe (RARe-sh)** · Behavior exploration noise (behavior σ) (RARe-sh)
- **Evaluation interval** · MountainCar 250; PointMaze 1,000; Goal 1,000; Button 1,200 steps (shared)
- **Evaluation episodes** · MountainCar 5; PointMaze 4; Goal 1; Button 1 episodes (shared)
- **Optimizer** · Adam (shared)
- **Learning rate** · 1×10⁻³ (shared)
- **Batch size** · 64 (shared)
- **Discount γ** · 0.99 (shared)
- **Polyak τ** · 0.005 (shared)
- **Hidden layers** · 2 (shared)
- **Critic loss** · Huber (shared)
- **Behavior exploration** · σ: .1→0 (shared)
- **Warm-up sampling** · Actions and skip lengths sampled uniformly during warm-up (shared)
- **Behavior exploration decay** · Decays linearly over remaining training steps after warm-up (shared)
- **Random skip length probability** · Decays linearly from 1 to 0 after warm-up (shared)
- **Skip network hidden width** · Table 8 width in continuous control (shared)
- **Skip replay** · Shared skip replay; repetition stored with contiguous sub-segments labeled as skips of their own length (shared)
- **Extended buffer for episode end** · For every length from actual end of episode to selected length, store return of steps actually executed with zero bootstrap discount; episode time limits treated as absorbing (shared)
- **Evaluation critic** · Added with same architecture and learning rate as base critic, used only to build training targets (RARe-se)
- **Evaluation critic** · No critic added; uses behavior exploration level for πe (RARe-sh)
- **wr** · 10.0 (Goal)
- **wc** · 1×10⁻¹ (Goal)
- **wr** · 10.0 (Button)
- **wc** · 5×10⁻² (Button)
- **Compute resources** · Server with eight NVIDIA RTX A6000 GPUs (48GB each), at most four used at a time; each run used a single GPU; NVIDIA driver 545.23.08, CUDA 12.3; dual-socket AMD EPYC 7763 @ 2.45GHz, 128 physical cores, 1TB memory (shared)
- **Safe RL framing** · Tasks used as stress tests for risk-aware temporal abstraction, not as constrained RL benchmarks; all methods compared under same scalarized reward (shared)

### 추가 확인이 필요한 사항

- Exact per-checkpoint values from Figure 7 learning curves are not extractable from supplied text; only Table 4 AUC summaries are available.
- No explicit p-values or paired-test statistics are reported; significance claims are qualitative (CI excludes zero / includes zero).

## E003

**Does the separate evaluation critic or the expected skip backup explain RARe's gains, and is expected skip evaluation distinct from Expected SARSA on the action critic?**

**비교 설계** · TD-backup ablation arms on grid environments: shared vs separate critic × greedy vs expected action backup × greedy vs expected skip backup

**평가 절차** · Run each ablation arm with the budget of its matching RARe variant (Table 7); only the backup rule changes; Expected SARSA uses behavior ϵ; expected skip backups use the matching RARe variant's πe; report normalized AUC.

**추가 자료 없음** · 확보한 분석을 표시합니다.

**실험 조건** · 공유 비평가(Shared) vs 별도 평가 비평가(Separate) × 탐욕적(G) vs 예상(E) 액션 백업 × 탐욕적(G) vs 예상(E) 스킵 백업. 8개 팔: Shared E/G, Shared E/E, TempoRL(Shared G/G), RARe-sh(Shared G/E), Separate E/G, Separate E/E, Separate G/G, RARe-se(Separate G/E).

### 핵심 결과

별도 평가 비평가만으로는 RARe의 이득을 설명하지 못함(탐욕적 스킵에서 TempoRL과 유의미한 차이 없음). 예상 스킵 백업이 공유 비평가(RCliffWalking, RBridge)와 별도 비평가(CliffWalking, RBridge)에서 유의미한 이득을 제공하며, RARe-se와 RARe-sh는 유사한 보상을 달성하고 일관된 승자가 없음. 예상 스킵 평가는 Expected SARSA와 동등하지 않음: 예상 액션 백업은 모든 환경에서 정규화 AUC를 .18\~.33 유의미하게 낮추며, 스킵 백업만 변경하는 효과는 제한적임(공유 비평가에서는 유의미하지 않음, 별도 비평가에서는 CliffWalking과 RBridge에서만 유의미).

### 이 실험이 뒷받침하는 주장

- **별도 평가 비평가만으로는 RARe의 이득을 설명할 수 없다**
  - 별도 비평가 + 탐욕적 스킵(G/G)은 TempoRL과 유의미한 차이 없음(모든 환경). RARe-se(G/E)는 RARe-sh(G/E)와 유사한 보상을 달성하며 일관된 승자 없음.
  - 탐욕적 액션 비평가에서 별도 평가 비평가와 탐욕적 스킵 백업을 교차했을 때, 별도 비평가는 TempoRL과 유의미한 차이를 보이지 않으며 추가 비평가만으로는 RARe의 이득을 설명하지 못함.
- **예상 스킵 백업은 Expected SARSA와 동등하지 않다**
  - 예상 액션 백업은 모든 환경에서 RARe 대비 정규화 AUC를 .18\~.33 유의미하게 낮춤. 스킵 백업을 탐욕에서 예상으로 변경하는 효과는 공유 비평가에서는 유의미하지 않으며, 별도 비평가에서는 CliffWalking과 RBridge에서만 유의미함.
  - Expected SARSA는 매 스텝 액션 비평가에서 기대를 적용하는 반면, RARe는 액션 비평가를 탐욕적으로 유지하고 스킵 시간 부트스트랩에만 기대를 적용함. 기대가 적용되는 위치에 따라 이득이 달라짐.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 표 5는 6개 그리드 환경(CliffWalking, Bridge, ZigZag, RCliffWalking, RBridge, RZigZag)에서 8개 팔의 정규화 AUC를 평균\[신뢰구간\]으로 보고함. 텍스트는 특정 비교에서 '유의미한 이득' 또는 '유의미한 차이 없음'을 서술함.
  - 표 5의 모든 팔에 대해 정규화 AUC 평균과 신뢰구간이 명시되어 있으나, 유의성 검정의 p-값이나 효과 크기는 보고되지 않아 '유의미함/유의미하지 않음'이라는 저자의 서술에만 의존해야 함.
- **해석 범위** · 텍스트: 'Since RARe-se also uses an independent πe schedule, this comparison reflects both the critic and the schedule.'
  - RARe-se는 독립적인 πe 스케줄을 사용하므로, 별도 비평가와 스킵 백업 비교는 비평가와 스케줄을 혼합하여 반영함. 따라서 별도 평가 비평가의 순수한 효과만 분리하기 어려움.

### 논문에 명시된 재현 설정

- **예상 스킵 백업에 사용되는 πe** · 매칭된 RARe 변형의 πe (shared)
- **예상 액션 백업에 사용되는 행동 정책** · ϵ-greedy (행동 ϵ) (shared)
- **예산** · Table 7의 해당 RARe 변형과 동일 (shared)
- **변경되는 요소** · 백업 규칙만 변경 (shared)
- **시드 수** · 팔당 그리드 환경당 20개 랜덤 시드 (shared)
- **그리드 환경 추론 파라미터 수** · DDQN 10,628 / TempoRL 21,642 / UTE 120,768 / RARe-sh 21,642 / RARe-se 21,642 (shared)
- **그리드 환경 학습 파라미터 수** · DDQN 21,256 / TempoRL 32,270 / UTE 131,396 / RARe-sh 32,270 / RARe-se 53,526 (shared)
- **정규화 AUC 계산 방식** · 평가 체크포인트 사이의 사다리꼴 적분으로 정규화된 학습 곡선 아래 면적; 그리드 환경은 각 시작-목표 사례 c에 대해 clip((Rc(t)+100)/(R\*\_c+100), 0, 1)로 정규화 (shared)
- **평가 일정** · 탐색 없이, 그리드 환경에서는 학습의 1%마다, 랜덤화된 버전에서는 모든 시작-목표 쌍에서 평가; 체크포인트는 워밍업 이후 시작 (shared)
- **스킵 부트스트랩** · 액션 비평가(공유) 또는 평가 비평가(별도) (shared)
- **액션 백업** · 탐욕적(G) 또는 예상(E) (shared)
- **스킵 백업** · 탐욕적(G) 또는 예상(E) (shared)
- **비평가 유형** · 공유(Shared) 또는 별도(Separate) 평가 비평가 (shared)

### 추가 확인이 필요한 사항

- 유의성 검정의 구체적 p-값이나 효과 크기가 보고되지 않아 '유의미함' 판단의 근거를 직접 확인할 수 없음
- 표 7의 예산 값이 제공되지 않아 각 팔의 정확한 학습 예산을 알 수 없음
- 표 5의 모든 팔에 대한 신뢰구간이 겹치는지 여부를 통계적으로 검증할 수 없음

## E004

**Does expected skip evaluation remain useful under non-stationary grid dynamics compared to UTE?**

**비교 설계** · RARe-sh and RARe-se vs UTE on six non-stationary grid conditions (WindShift, Random, Episodic, and shift-count sweep 1/3/5)

**평가 절차** · Train on hazard-free windy 10×10 grids with gust probability changes; evaluate post-change AUC of 1 − length/max steps over steps 20k–40k; IQM with 95% bootstrap CI; hidden width 64, J=6, 40k training steps.

**재분석 실패** · 확보한 분석을 표시합니다.

**실험 조건** · Six non-stationary grid conditions: WindShift (opposite corners fixed, wind east .10 → west .35, limit 80), Random (Manhattan distance ≥9, wind east or north .15 → any direction .45, limit 90), Episodic (corner start, distance ≥9, wind east .15 → north .35, limit 90), and shift-count sweep extending WindShift with 1, 3, or 5 shifts at steps 20k; 20k/27k/33k; 20k/24k/28k/32k/36k respectively.

### 핵심 결과

Both RARe variants numerically match or exceed UTE in all six conditions. Significant improvements over UTE (paired 95% CI excludes zero): RARe-se on Random (.558 vs .516) and three shifts (.569 vs .511); RARe-sh at one (.653 vs .595), three (.580 vs .511), and five (.599 vs .545) shifts. Not significant: WindShift and Episodic for both variants; neither variant significantly outperforms the other. Mixed support for expected skip evaluation under non-stationarity.

### 이 실험이 뒷받침하는 주장

- **Expected skip evaluation remains useful when dynamics change during training; RARe variants match or exceed UTE in all six non-stationary conditions.**
  - RARe-sh: WindShift .605\[.58,.63\], Random .539\[.51,.57\], Episodic .402\[.38,.42\], shifts 1 .653\[.60,.68\], 3 .580\[.52,.63\], 5 .599\[.56,.63\]. RARe-se: WindShift .631\[.60,.65\], Random .558\[.53,.59\], Episodic .406\[.38,.44\], shifts 1 .610\[.56,.65\], 3 .569\[.51,.63\], 5 .581\[.53,.62\]. UTE: WindShift .593\[.56,.63\], Random .516\[.49,.54\], Episodic .400\[.38,.42\], shifts 1 .595\[.54,.64\], 3 .511\[.43,.56\], 5 .545\[.46,.60\].
  - Table 17 shows RARe-sh and RARe-se numerically match or exceed UTE across WindShift, Random, Episodic, and shift-count sweeps 1/3/5. Significance is mixed: paired 95% CI excludes zero for RARe-se on Random and three shifts, and for RARe-sh at one, three, and five shifts; WindShift and Episodic differences are not significant, and neither variant significantly outperforms the other. This partially supports the claim—expected skip evaluation is not harmed and sometimes significantly helps, but not universally across all conditions.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Paired 95% CI exclusion statements are given qualitatively in text but numeric paired CI bounds are not tabulated.
  - Table 17 reports IQM point estimates with bootstrap CIs but does not report the paired CI bounds for each comparison, so exact significance margins cannot be reconstructed from the table alone.
- **해석 범위** · Non-stationary evaluation is restricted to hazard-free windy grids of Appendix B.2.
  - All conditions are hazard-free 10×10 windy grids; results may not generalize to hazardous or continuous non-stationary domains.
- **미확인 사항** · No head-to-head significance values between RARe-sh and RARe-se are provided.
  - The text states neither RARe variant significantly outperforms the other, but no direct RARe-sh vs RARe-se paired CI values are reported, so the magnitude of any difference between variants is unknown.
- **보고상 확인 사항** · Table 17 layout in extracted text does not clearly delimit which numeric block belongs to which shift-count column for every row.
  - Table 17 cell alignment in the supplied text is ambiguous for some shift-count values; exact pairing of RARe-se values to shift counts 1/3/5 relies on visual table structure rather than explicit labels.

### 논문에 명시된 재현 설정

- **Grid size** · 10 × 10 (shared)
- **Actions** · 4 (shared)
- **Hazards** · hazard-free (shared)
- **Wind gust mechanism** · After each intended move, a wind gust moves the agent one further cell in the wind direction with a given probability (shared)
- **Observation** · Agent position, goal position, wind direction, gust probability (shared)
- **Reward** · −0.01 per step and 1 on reaching the goal, plus 0.1 times the decrease in Manhattan distance to the goal (shared)
- **Training steps** · 40,000 steps (shared)
- **Warm-up steps** · 2,000 steps (shared)
- **Replay size** · 40,000 (shared)
- **Skip replay size** · 120,000 (shared)
- **Maximum skip J** · 6 (shared)
- **Hidden width** · 64 (shared)
- **Evaluation interval** · 1,000 steps (shared)
- **Evaluation episodes** · 20 episodes (shared)
- **Seeds** · 20 (WindShift, Random, Episodic)
- **Seeds** · 10 (shift-count sweep (1/3/5))
- **Metric** · Post-change AUC of 1 − length/max steps over 20k–40k steps (shared)
- **Aggregation** · IQM with 95% bootstrap CI (shared)
- **Start and goal** · opposite corners, fixed (WindShift)
- **Wind before** · east, .10 (WindShift)
- **Wind after** · west, .35 (WindShift)
- **Limit** · 80 (WindShift)
- **Start and goal** · Manhattan distance ≥9 (Random)
- **Wind before** · east or north, .15 (Random)
- **Wind after** · any direction, .45 (Random)
- **Limit** · 90 (Random)
- **Start and goal** · corner start, distance ≥9 (Episodic)
- **Wind before** · east, .15 (Episodic)
- **Wind after** · north, .35 (Episodic)
- **Limit** · 90 (Episodic)
- **Additional dynamics** · At step 12 of every episode the wind also rotates and the goal moves to the farthest other corner (Episodic)
- **Initial condition** · eastward gusts probability .10 (shift-count sweep)
- **Post-change winds** · alternates between equally strong west and south winds with probability .35 at each change (shift-count sweep)
- **Change steps** · 20k steps (shift-count sweep, 1 shift)
- **Change steps** · 20k, 27k, 33k steps (shift-count sweep, 3 shifts)
- **Change steps** · 20k, 24k, 28k, 32k, 36k steps (shift-count sweep, 5 shifts)
- **Compared methods** · RARe-sh, RARe-se vs UTE (shared)
- **UTE description** · uncertainty-based skip selection (shared)
- **GPU** · NVIDIA RTX A6000, 48GB memory (at most four used at a time, single GPU per run) (shared)
- **CUDA / driver** · CUDA 12.3 with NVIDIA driver 545.23.08 (shared)
- **CPU** · dual-socket AMD EPYC 7763 @ 2.45GHz, 128 physical cores, 2 NUMA nodes × 64 cores, 1TB memory (shared)
- **Significance criterion** · paired 95% confidence interval excludes zero (shared)
- **Significance outcome** · RARe-se significant on Random and three shifts; RARe-sh significant at one, three, and five shifts; WindShift and Episodic not significant; neither variant significantly outperforms the other (shared)

### 추가 확인이 필요한 사항

- Exact paired CI bounds for each method comparison are not reported numerically; only qualitative exclusion statements are given.
- Table 17 cell alignment for shift-count columns in extracted text is ambiguous for some values.
- No direct RARe-sh vs RARe-se paired significance values are reported.

## E005

**How do open-loop RARe-se and closed-loop TAAC compare in reward AUC across action dimensions (Pendulum vs HalfCheetah)?**

**비교 설계** · RARe-se vs TAAC on Pendulum (action dim 1, 17K steps) and HalfCheetah (action dim 6, 3M steps)

**평가 절차** · Train TAAC and RARe-se on Pendulum and HalfCheetah with their respective budgets (Table 8); report normalized reward AUC; note tasks differ in action dimension and budget so loop type is not isolated.

**실험 조건** · Pendulum: action dim 1, 17K training steps, closed-loop TAAC vs open-loop RARe-se; HalfCheetah: action dim 6, 3M training steps, closed-loop TAAC vs open-loop RARe-se.

### 핵심 결과

On Pendulum (action dim 1, 17K steps), open-loop RARe-se (.877, 95% CI \[.86, .89\]) exceeds closed-loop TAAC (.848, 95% CI \[.83, .86\]) in normalized reward AUC; IQM over 20 seeds with bootstrap CI, intervals do not overlap. On HalfCheetah (action dim 6, 3M steps), closed-loop TAAC (.605, seed range \[.53, .68\]) far exceeds open-loop RARe-se (.250, seed range \[.21, .27\]); mean over 3 seeds with seed range. The authors caution that action dimension and budget co-vary with loop type, so the loop effect is not isolated.

### 이 실험이 뒷받침하는 주장

- **Table 16 compares closed-loop TAAC with RARe-se: RARe-se scores higher on Pendulum, whereas TAAC scores higher on HalfCheetah; the two tasks differ in both action dimension and budget, so this comparison does not isolate the effect of the loop type.**
  - Pendulum: TAAC .848\[.83, .86\] vs RARe-se .877\[.86, .89\] (RARe-se higher); HalfCheetah: TAAC .605\[.53, .68\] vs RARe-se .250\[.21, .27\] (TAAC higher). CIs do not overlap on Pendulum; on HalfCheetah the ranges are clearly separated.
  - The authors explicitly state the directional result and caveat that action dimension and training budget are confounded with loop type.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 16 gives IQM/CI for Pendulum and mean/range for HalfCheetah, but no per-seed table for these two models.
  - The paper reports aggregate AUC only; per-seed values and raw curves for this specific TAAC vs RARe-se comparison are not separately tabulated beyond Figure 7 and Table 16.
- **해석 범위** · Authors state the comparison does not isolate loop type; results are mixed by task.
  - Because Pendulum and HalfCheetah differ simultaneously in action dimension (1 vs 6) and training budget (17K vs 3M steps), the loop-type effect cannot be causally isolated from these confounds.
- **미확인 사항** · Reference scores for Pendulum and HalfCheetah are listed in Table 15, which is not in the supplied pages.
  - Table 15 reference scores are cited but not supplied in the provided text, so normalized AUC cannot be re-derived or checked against raw references.

### 논문에 명시된 재현 설정

- **Training steps** · 17,000 steps (Pendulum)
- **Training steps** · 3,000,000 steps (HalfCheetah)
- **Warm-up steps** · 2,000 steps (Pendulum)
- **Warm-up steps** · 50,000 steps (HalfCheetah)
- **Episode limit** · 200 steps (Pendulum)
- **Episode limit** · 1,000 steps (HalfCheetah)
- **Hidden width** · 64 (Pendulum)
- **Hidden width** · 256 (HalfCheetah)
- **Maximum skip J** · 10 (Pendulum)
- **Maximum skip J** · 5 (HalfCheetah)
- **Learning rate schedule** · cosine (Pendulum)
- **Learning rate schedule** · constant (HalfCheetah)
- **Replay size** · 17,000 (Pendulum)
- **Replay size** · 100,000 (HalfCheetah)
- **Skip replay size** · 50,000 (Pendulum)
- **Skip replay size** · 300,000 (HalfCheetah)
- **Skip ϵ decay steps** · 15,000 steps (Pendulum)
- **Skip ϵ decay steps** · 2,950,000 steps (HalfCheetah)
- **σe (RARe-se)** · .05→.001 (Pendulum)
- **σe (RARe-se)** · .05→.001 (HalfCheetah)
- **Evaluation interval** · 150 steps (Pendulum)
- **Evaluation interval** · 5,000 steps (HalfCheetah)
- **Evaluation episodes** · 5 (Pendulum)
- **Evaluation episodes** · 3 (HalfCheetah)
- **Seeds / aggregation** · 20 seeds, IQM with 95% bootstrap CI (Pendulum)
- **Seeds / aggregation** · 3 seeds, mean with seed range (HalfCheetah)
- **GPU** · NVIDIA RTX A6000, 48GB memory; at most four used at a time; each run used a single GPU (shared)
- **CUDA / driver** · CUDA 12.3 with NVIDIA driver 545.23.08 (shared)
- **CPU** · dual-socket AMD EPYC 7763 @ 2.45GHz, 128 physical cores, 2 NUMA nodes × 64 cores, 1TB memory (shared)
- **Action space** · one-dimensional torque in \[−2, 2\] (Pendulum)
- **Action space** · six joint torques (HalfCheetah)
- **Reward** · dense reward penalizing angle, angular velocity, and torque every step (Pendulum)
- **Reward** · forward velocity minus control cost 0.1∥a∥² (HalfCheetah)
- **Hidden activation** · ReLU (shared)
- **Critic loss** · Huber loss (shared)

### 추가 확인이 필요한 사항

- Table 15 reference scores used for normalization are cited but not supplied in the provided pages.
- Per-seed values for the TAAC vs RARe-se comparison are not reported; only aggregates are available.

## E006

**What is the training and inference computational cost of each method on dummy data?**

**비교 설계** · Dummy-environment timing benchmark: DDQN, TempoRL, UTE, RARe-sh, RARe-se (discrete; RBridge sizes) and DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se (continuous; Goal sizes)

**평가 절차** · Run the actual training loop on a dummy environment returning random observations/rewards, keeping network and batch sizes of the RBridge (discrete) and Goal (continuous) runs; measure training time per interaction step after warm-up (action selection, replay writes, all updates, excluding compilation) and inference time for one frozen policy decision at batch size 1 in a compiled loop (excluding \~90 µs host dispatch).

**실험 조건** · discrete (RBridge sizes): DDQN, TempoRL, UTE, RARe-sh, RARe-se; continuous (Goal sizes): DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se

### 핵심 결과

디스크립트(RBridge 크기): DDQN 학습 0.178±0.004 ms/step, 추론 8.12±0.01 µs/결정; TempoRL 학습 0.379±0.002 ms/step, 추론 12.82±0.02 µs; UTE 학습 0.441±0.002 ms/step, 추론 14.64±0.27 µs; RARe-sh 학습 0.381±0.002 ms/step (+0.4% vs TempoRL), 추론 12.82±0.02 µs; RARe-se 학습 0.447±0.001 ms/step (+17.9% vs TempoRL), 추론 12.81±0.02 µs. 연속(Goal 크기): DDPG 학습 0.228±0.003 ms/step, 추론 7.37±0.02 µs; TAAC 학습 0.319±0.002 ms/step, 추론 7.52±0.02 µs; TempoRL 학습 0.700±0.012 ms/step, 추론 12.20±0.04 µs; UTE 학습 0.785±0.014 ms/step, 추론 13.85±0.05 µs; RARe-sh 학습 0.715±0.014 ms/step (+2.3% vs TempoRL), 추론 12.19±0.02 µs; RARe-se 학습 0.780±0.011 ms/step (+11.5% vs TempoRL), 추론 12.16±0.04 µ스. 모든 값은 5시드 평균±표준편차이며 시뮬레이션은 제외됨.

### 이 실험이 뒷받침하는 주장

- **RARe-sh trains at nearly the speed of TempoRL (+0.4% and +2.3%), while RARe-se pays for its evaluation critic (+17.9% and +11.5%) and costs about as much as UTE. Expected skip evaluation runs only during training, so a RARe decision takes the same time as a TempoRL decision and about 12% less than a UTE decision.**
  - Table 13: RARe-sh 0.381±0.002 ms/step (+0.4% vs TempoRL), RARe-se 0.447±0.001 ms/step (+17.9% vs TempoRL); inference RARe-sh 12.82±0.02 µs, RARe-se 12.81±0.02 µs. Table 14: RARe-sh 0.715±0.014 ms/step (+2.3% vs TempoRL), RARe-se 0.780±0.011 ms/step (+11.5% vs TempoRL); inference RARe-sh 12.19±0.02 µs, RARe-se 12.16±0.04 µs.
  - Table 13 and Table 14 quantitatively confirm the qualitative summary in PDF 22쪽: RARe-sh training overhead vs TempoRL is +0.4% (discrete) and +2.3% (continuous); RARe-se overhead vs TempoRL is +17.9% (discrete) and +11.5% (continuous). RARe-se training is close to UTE (+1.3% discrete, -0.7% continuous). Inference for RARe-sh/RARe-se matches TempoRL (12.82/12.81 µs discrete; 12.19/12.16 µs continuous vs TempoRL 12.82/12.20 µs), supporting the claim that expected skip evaluation runs only during training.

### 논문에 명시된 재현 설정

- **환경** · 무작위 관측과 보상을 반환하는 더미 환경 (shared)
- **네트워크 및 배치 크기** · RBridge 실행(이산)과 Goal 실행(연속)의 크기 유지 (shared)
- **하드웨어** · 단일 RTX A6000 GPU (shared)
- **작업 스케줄링** · 작업을 한 번에 하나씩 실행 (shared)
- **시드 수** · 5 (shared)
- **학습 시간 측정 범위** · 워밍업 후 상호작용 스텝당; 행동 선택, 재생 기록, 모든 업데이트 포함, 컴파일 제외 (shared)
- **추론 시간 측정 범위** · 배치 크기 1에서 컴파일된 루프 내의 한 번 frozen 정책 결정; 호스트 디스패치 제외(메서드당 약 90 µs) (shared)
- **모델** · DDQN, TempoRL, UTE, RARe-sh, RARe-se (이산: DDQN, TempoRL, UTE, RARe-sh, RARe-se)
- **모델** · DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se (연속: DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)

## E007

**How many parameters do the methods use at inference and during training?**

**비교 설계** · Parameter count comparison: DDQN, TempoRL, UTE, RARe-sh, RARe-se on grid and continuous environments

**평가 절차** · Count inference parameters (action network + skip network + TAAC critic where applicable) and training parameters (online + target critics, RARe-se evaluation critic, excluding optimizer states); Tables 11 and 12.

**실험 조건** · DDQN, TempoRL, UTE, RARe-sh, RARe-se

### 핵심 결과

Table 11 (discrete): Grid inference: DDQN 10,628; TempoRL 21,642; UTE 120,768; RARe-sh 21,642; RARe-se 21,642. Grid training: DDQN 21,256; TempoRL 32,270; UTE 131,396; RARe-sh 32,270; RARe-se 53,526. Non-stationary inference: UTE 31,522; RARe-sh 10,250; RARe-se 10,250. Non-stationary training: UTE 36,454; RARe-sh 15,182; RARe-se 25,046. Table 12 (continuous): Inference MountainCar: DDPG 4,417; TAAC 8,962; TempoRL 9,483; UTE 55,077; RARe-sh 9,483; RARe-se 9,483. Training MountainCar: DDPG 17,796; TAAC 17,925; TempoRL 22,862; UTE 68,456; RARe-sh 22,862; RARe-se 31,824. HalfCheetah compares TAAC and RARe-se only: TAAC inference 145,671 / training 291,343; RARe-se inference 145,163 / training 505,877.

### 이 실험이 뒷받침하는 주장

- **RARe-sh and RARe-se require exactly the same number of inference parameters as TempoRL, so expected skip evaluation adds no inference overhead.**
  - Supported
  - Table 11 and Table 12 confirm identical inference counts for TempoRL, RARe-sh, and RARe-se across all listed environments.
- **During training, RARe-sh also matches TempoRL, while RARe-se adds the evaluation critic and its target network.**
  - Supported
  - Table 11 and Table 12 show RARe-se training counts are higher than RARe-sh/TempoRL by exactly the size of an additional critic pair (e.g., Grid: 53,526 vs 32,270; MountainCar: 31,824 vs 22,862).
- **UTE is larger because it keeps its whole ensemble.**
  - Supported
  - UTE inference and training counts are significantly higher than TempoRL/RARe variants in all environments (e.g., Grid inference 120,768 vs 21,642).
- **TAAC is close to the other methods because it uses the same hidden width.**
  - Supported
  - TAAC counts are comparable to DDPG/TempoRL/RARe-sh in continuous environments (e.g., MountainCar inference 8,962 vs 9,483), except HalfCheetah where only TAAC and RARe-se are compared.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 11 and Table 12 contain dashes for method/environment combinations outside the comparison scope.
  - DDQN and TempoRL are not compared on non-stationary grid environments (dashes in Table 11). TAAC, DDQN, TempoRL, UTE, RARe-sh are not compared on Pendulum/HalfCheetah (dashes in Table 12).
- **해석 범위** · Tables 11 and 12 captions state training counts exclude optimizer states.
  - Parameter counts exclude optimizer states as per the paper's counting protocol.

### 논문에 명시된 재현 설정

- **Inference parameter scope** · action network and skip network, plus the critic of TAAC (shared)
- **Training parameter scope** · online and target critics, RARe-se evaluation critic (shared)
- **Excluded items** · optimizer states (shared)
- **Grid inference parameters** · DDQN 10,628; TempoRL 21,642; UTE 120,768; RARe-sh 21,642; RARe-se 21,642 parameters (DDQN, TempoRL, UTE, RARe-sh, RARe-se)
- **Grid training parameters** · DDQN 21,256; TempoRL 32,270; UTE 131,396; RARe-sh 32,270; RARe-se 53,526 parameters (DDQN, TempoRL, UTE, RARe-sh, RARe-se)
- **Non-stationary inference parameters** · UTE 31,522; RARe-sh 10,250; RARe-se 10,250 parameters (UTE, RARe-sh, RARe-se)
- **Non-stationary training parameters** · UTE 36,454; RARe-sh 15,182; RARe-se 25,046 parameters (UTE, RARe-sh, RARe-se)
- **MountainCar inference parameters** · DDPG 4,417; TAAC 8,962; TempoRL 9,483; UTE 55,077; RARe-sh 9,483; RARe-se 9,483 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **PointMaze inference parameters** · DDPG 17,922; TAAC 36,227; TempoRL 37,132; UTE 210,022; RARe-sh 37,132; RARe-se 37,132 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **Goal inference parameters** · DDPG 8,194; TAAC 16,579; TempoRL 16,711; UTE 93,364; RARe-sh 16,711; RARe-se 16,711 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **Button inference parameters** · DDPG 9,218; TAAC 18,627; TempoRL 18,759; UTE 104,628; RARe-sh 18,759; RARe-se 18,759 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **Pendulum inference parameters** · TAAC 9,090; RARe-se 9,611 parameters (TAAC, RARe-se)
- **HalfCheetah inference parameters** · TAAC 145,671; RARe-se 145,163 parameters (TAAC, RARe-se)
- **MountainCar training parameters** · DDPG 17,796; TAAC 17,925; TempoRL 22,862; UTE 68,456; RARe-sh 22,862; RARe-se 31,824 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **PointMaze training parameters** · DDPG 71,942; TAAC 72,455; TempoRL 91,152; UTE 264,042; RARe-sh 91,152; RARe-se 127,250 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **Goal training parameters** · DDPG 32,902; TAAC 33,159; TempoRL 41,419; UTE 118,072; RARe-sh 41,419; RARe-se 57,933 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **Button training parameters** · DDPG 36,998; TAAC 37,255; TempoRL 46,539; UTE 132,408; RARe-sh 46,539; RARe-se 65,101 parameters (DDPG, TAAC, TempoRL, UTE, RARe-sh, RARe-se)
- **Pendulum training parameters** · TAAC 18,181; RARe-se 32,272 parameters (TAAC, RARe-se)
- **HalfCheetah training parameters** · TAAC 291,343; RARe-se 505,877 parameters (TAAC, RARe-se)

## E008

**What are the reference scores (random and expert) used for normalized AUC normalization?**

**비교 설계** · Reference score specification (not an empirical run; static reference values)

**평가 절차** · Specify floor/random and expert reference scores per environment (Table 15); expert is a reference, not an upper bound; HalfCheetah expert is final score of a Brax PPO reference.

**실험 조건** · CliffWalking, Bridge, ZigZag, RCliffWalking, RBridge, RZigZag, MountainCar, PointMaze, Goal, Button, Pendulum, HalfCheetah

### 핵심 결과

Table 15 specifies fixed lower and expert references for normalized AUC: grid environments use Floor −100 with expert optimal returns (−13, −17, −19 for deterministic; ranges \[−15, −11\], \[−18, −9\], \[−20, −10\] for randomized); continuous environments use Random (−1.7, 17, −6, −12, −1400, −65.5) and Expert (99, 400, 100, 50, −173, 4936) for MountainCar, PointMaze, Goal, Button, Pendulum, HalfCheetah respectively. The expert is a reference, not an upper bound, so normalized scores can exceed 1.

### 이 실험이 뒷받침하는 주장

- **Table 15 provides fixed reference scores (floor/random and expert) for normalized AUC normalization across all environments.**
  - Reference scores are: CliffWalking Floor −100 / Expert −13; Bridge Floor −100 / Expert −17; ZigZag Floor −100 / Expert −19; RCliffWalking Floor −100 / Expert \[−15, −11\]; RBridge Floor −100 / Expert \[−18, −9\]; RZigZag Floor −100 / Expert \[−20, −10\]; MountainCar Random −1.7 / Expert 99; PointMaze Random 17 / Expert 400; Goal Random −6 / Expert 100; Button Random −12 / Expert 50; Pendulum Random −1400 / Expert −173; HalfCheetah Random −65.5 / Expert 4936.
  - The table explicitly lists Floor/Random and Expert values for each environment, with randomized grid environments showing expert ranges over start–goal cases.
- **The expert score is a reference, not an upper bound, so normalized scores can exceed 1.**
  - Normalized AUC can exceed 1 when the agent outperforms the expert reference.
  - Page 22 states the expert is a reference, not an upper bound; page 24 repeats that the HalfCheetah expert is not an upper bound.
- **HalfCheetah expert is the final score of a Brax PPO reference.**
  - HalfCheetah expert = 4936.
  - Table 15 caption states this explicitly.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · CliffWalking/Bridge/ZigZag/RCliffWalking/RBridge/RZigZag all have Floor −100; expert values are −13, −17, −19, \[−15, −11\], \[−18, −9\], \[−20, −10\] respectively.
  - Grid environments use "Floor" rather than "Random" as the lower reference; all grid floors are −100. Randomized grid environments report expert as a range over start–goal cases rather than a single value.
- **해석 범위** · Grid case-level normalization uses optimal return per start–goal case, not the table's single floor/expert pair directly.
  - On grid environments, normalization is case-specific: clip((R\_c(t)+100)/(R\*\_c+100), 0, 1), where R\*\_c is the optimal return of the case. This differs from the global floor/expert formula used elsewhere.

### 논문에 명시된 재현 설정

- **Normalized score formula** · scorenorm(t) = max(score\_agent(t), score\_random) − score\_random / score\_expert − score\_random (shared)
- **Expert score interpretation** · Reference, not an upper bound; normalized score can exceed 1 (shared)
- **Floor score** · −100 (CliffWalking, Bridge, ZigZag, RCliffWalking, RBridge, RZigZag)
- **Expert score** · −13 (CliffWalking)
- **Expert score** · −17 (Bridge)
- **Expert score** · −19 (ZigZag)
- **Expert score** · \[−15, −11\] (RCliffWalking)
- **Expert score** · \[−18, −9\] (RBridge)
- **Expert score** · \[−20, −10\] (RZigZag)
- **Random score** · −1.7 (MountainCar)
- **Expert score** · 99 (MountainCar)
- **Random score** · 17 (PointMaze)
- **Expert score** · 400 (PointMaze)
- **Random score** · −6 (Goal)
- **Expert score** · 100 (Goal)
- **Random score** · −12 (Button)
- **Expert score** · 50 (Button)
- **Random score** · −1400 (Pendulum)
- **Expert score** · −173 (Pendulum)
- **Random score** · −65.5 (HalfCheetah)
- **Expert score** · 4936 (HalfCheetah)
- **Expert score source** · Final score of a Brax PPO reference (HalfCheetah)
- **Grid case-level normalization** · clip((R\_c(t) + 100) / (R\*\_c + 100), 0, 1) (CliffWalking, Bridge, ZigZag, RCliffWalking, RBridge, RZigZag)
- **Non-stationary grid score** · 1 − length / limit (RCliffWalking, RBridge, RZigZag)
- **AUCnorm integration** · Trapezoidal rule over evaluation checkpoints t1 \< ... \< tK, normalized by (tK − t1) (shared)
- **Evaluation schedule** · Every 1% of training on grid environments and on every start–goal pair of randomized versions; without exploration (shared)
- **Checkpoint start** · After warm-up (except non-stationary grid environments: steps 20k–40k starting at first change) (shared)

## 논문 분석 범위와 한계

- Table 5 ablation arms share runs within each arm but the paper does not explicitly state whether the E/G and E/E shared arms use identical seeds to TempoRL/RARe-sh; treated as separate arms per Table 10. The HalfCheetah TAAC vs RARe-se comparison (Table 16) does not isolate loop type due to differing action dimensions and budgets, as noted in the paper. Computational cost tables (13, 14) use dummy data and are independent of the main training runs. No human studies or trained evaluator comparisons are present in the paper.

---

분석 완료는 형식과 출처 검사를 통과해 보고서에 표시할 수 있는 분석이 있다는 뜻입니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
