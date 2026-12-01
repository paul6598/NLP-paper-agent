# hlas — 논문 실험 분석

**부분 완료** · 찾은 실험 5개 · 분석 완료 1/5개 · 추가 읽기 후 재분석 2회

## 논문 개요

본 논문은 우주왕복선 재진입 문제를 예시로 삼아 고수준 행동 공간(HLAS) 기반 심층 강화학습(DRL) 궤적 계획 기법을 제안한다. 변수 지속 시간 서브트랙토리 스플라인을 행동으로 사용하고, 정책 그래디언트에서 '액션 윈드업'을 방지하는 손실 항목을 도입한다. 수치 실험은 문제 1(최대 위도 횡단)과 문제 2(잔해 회피 궤적 계획)로 구성되며, NLP 기준 및 여러 DRL 변형과 비교한다.

## 실험 목록

- [E001 — 문제 1에서 HLAS-Output과 HLAS-Control이 NLP 기준 솔루션과 비교해 경로 성능(최종 위도, 단말 오차)에서 어느 정도 성능을 보이는가?](#e001) · 추가 확인 한도 도달
- [E002 — HLAS 구성 요소 제거 변형(고정 τ, 항i윈드업 제거)과 베이스라인 저수준 행동 DRL이 전체 HLAS와 비교해 학습 후 성능(위도, 단말 미스, 에피소드 수익)에서 어떤가?](#e002) · 추가 자료 없음
- [E003 — 문제 2(잔해 회피)에서 HLAS-Control 계획자가 100개 무작위 초기 조건에서 NLP와 비교해 목표 도달 및 장애물 회피에서 어떤 성능을 보이는가?](#e003) · 추가 자료 없음
- [E004 — HLAS 접근법이 표준 DRL 구현과 비교해 훈련 단계 수(정상 상태 도달 시)와 목적 함수 값에서 어떤 개선을 보이는가?](#e004) · 분석 완료
- [E005 — 제안된 항i윈드업 손실 항 Eq. (13)이 정책 평균 수익을 높이는가?](#e005) · 추가 확인 한도 도달

## E001

**문제 1에서 HLAS-Output과 HLAS-Control이 NLP 기준 솔루션과 비교해 경로 성능(최종 위도, 단말 오차)에서 어느 정도 성능을 보이는가?**

**비교 설계** · HLAS-Output vs HLAS-Control vs NLP(IPOPT/Pyomo)

**평가 절차** · PPO(Stable Baselines3), 6개 병렬 환경, 환경당 4096 액션 스텝, 미니배치 128, 은닉층 256×3, ReLU, dt=2초, 학습률 5×10⁻⁵, 클리핑 0.2, 감가율 γ=0.9999. 정책은 행동 평균 µθ(s)로 결정적 평가. NLP는 Pyomo로 모델링하고 IPOPT 내부점 솔버로 풀며, 약 30초 소요. HLAS 정책 추론은 약 0.001초.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · HLAS-Output (ẏdes 표현, 항i윈드업 항 포함), HLAS-Control (u=αcmd, σcmd 직접 표현), NLP 기준 (Pyomo+IPOPT)

### 핵심 결과

NLP 기준은 최종 위도 32.19 deg를 달성하며 약 30초가 소요된다. HLAS-Control은 최종 위도 31.05 deg(NLP의 96%)를 달성하고 단말 오차 h=128.8 m, v=2.14 m/s, γ=0.035 deg를 기록한다. HLAS-Output은 최종 위도 29.96 deg로 약간 더 나쁜 성능을 보인다. HLAS-Control이 HLAS-Output보다 우수하며, 둘 다 NLP에 비해 추론 속도(약 0.001초)에서 큰 이점을 가진다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **PPO 클리핑** · 0.2 (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **학습률** · 5×10⁻⁵ (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **감가율 γ** · 0.9999 (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **은닉층 구조** · 256×3 (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **활성화 함수** · ReLU (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **액션 스텝/프로세스** · 4096 (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **미니배치 크기** · 128 (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **평가 정책** · 행동 평균 µθ(s) 결정적 평가 (shared) · p011\_b041, p011\_b042, p011\_b046, p011\_b047, p013\_b000, p013\_b001, p013\_b002, p013\_b003
- **모델링 언어** · Pyomo (NLP 기준) · p011\_b040, p011\_b046
- **솔버** · IPOPT 내부점 솔버 (NLP 기준) · p011\_b040, p011\_b046
- **해 탐색 시간** · 약 30초 초 (NLP 기준) · p011\_b046
- **추론 시간** · 약 0.001초 초 (HLAS 정책) · p011\_b046
- **행동 표현** · ẏdes(t) = zh(t) (출력 함수 표현) (HLAS-Output) · p011\_b042, p013\_b001
- **항i윈드업 항** · 포함 (Yes) (HLAS-Output) · p011\_b042, p013\_b001
- **τmax, τmin** · 30, 2 s (HLAS-Output) · p011\_b042, p013\_b001
- **VF Coef** · 0.5 (HLAS-Output) · p013\_b001
- **Ent Coef** · 0 (HLAS-Output) · p013\_b001
- **행동 표현** · u=\[αcmd, σcmd\] (제어 입력 직접 표현) (HLAS-Control) · p011\_b047, p013\_b002
- **항i윈드업 항** · 포함 (Yes) (HLAS-Control) · p011\_b047, p013\_b002
- **τmax, τmin** · 30, 2 s (HLAS-Control) · p013\_b002
- **VF Coef** · 0.5 (HLAS-Control) · p013\_b002
- **Ent Coef** · 0 (HLAS-Control) · p013\_b002
- **초기 조건 교란 범위** · \[4km, 390m/s, 2deg, 2deg, 2deg, 2deg, 0, 0\]ᵀ (shared) · p011\_b037, p011\_b038, p011\_b039
- **단말 허용 오차** · htol=500 m, vtol=16 m/s, γtol=0.5 deg (shared) · p011\_b012, p011\_b013, p011\_b014, p011\_b015, p011\_b016, p011\_b017, p011\_b018, p011\_b019, p011\_b020, p011\_b021, p011\_b022, p011\_b023, p011\_b024, p011\_b025, p011\_b026, p011\_b027, p011\_b028, p011\_b029, p011\_b030, p011\_b031
- **단말 목표 상태** · hf=24384 m, vf=762 m/s, γf=-5 deg (shared) · p011\_b012, p011\_b013, p011\_b014, p011\_b015, p011\_b016, p011\_b017, p011\_b018, p011\_b019, p011\_b020, p011\_b021, p011\_b022, p011\_b023, p011\_b024, p011\_b025, p011\_b026, p011\_b027, p011\_b028, p011\_b029, p011\_b030, p011\_b031
- **보상 함수** · Φ = e^φ×1\_\{φ\<0\} + (1+φ)×1\_\{φ≥0\}, L=0 (shared) · p011\_b000, p011\_b001, p011\_b002, p011\_b003, p011\_b004, p011\_b005, p011\_b006, p011\_b007, p011\_b008, p011\_b009, p011\_b010, p011\_b011, p011\_b012
- **시뮬레이션 타임스텝 dt** · 2 초 (shared) · p010\_b003, p010\_b004, p010\_b005, p010\_b006, p010\_b007, p010\_b008, p010\_b009, p010\_b010, p010\_b011, p010\_b012, p010\_b013, p010\_b014, p010\_b015, p010\_b016, p010\_b017, p010\_b018, p010\_b019, p010\_b020, p010\_b021

</details>

### 이 실험이 뒷받침하는 주장

- **HLAS-Control은 NLP 솔루션의 96%에 해당하는 최종 위도(31.05 deg)를 달성하며 단말 오차가 작다(h\_err=128.8 m, v\_err=2.14 m/s, γ\_err=0.035 deg).**
  - HLAS-Control 최종 위도 31.05 deg, 단말 오차 h=128.8 m, v=2.14 m/s, γ=0.035 deg.
  - HLAS-Control이 NLP 기준에 근접한 경로 성능을 보임을 뒷받침한다. · p011\_b046, p011\_b047, p013\_b004, p013\_b005
- **HLAS-Output은 HLAS-Control보다 약간 더 나쁜 성능을 보이며 최종 위도 29.96 deg를 달성한다.**
  - HLAS-Output 최종 위도 29.96 deg.
  - 출력 함수 표현 방식이 직접 제어 입력 표현 방식보다 이 문제에서 열등함을 시사한다. · p011\_b047, p013\_b004
- **NLP 기준은 최종 위도 32.19 deg를 달성하며 단말 조건을 만족하고 약 30초가 소요된다.**
  - NLP 최종 위도 32.19 deg, 해 탐색 약 30초.
  - 최적 해 기준점으로서의 성능과 계산 비용을 제시한다. · p011\_b046

### 결과 해석과 적용 범위

- **보고상 확인 사항** · HLAS-Output의 단말 오차 값이 누락됨.
  - HLAS-Output의 단말 오차(h\_err, v\_err, γ\_err) 수치는 본문에서 명시적으로 보고되지 않았다.
- **해석 범위** · 본문 비교 결과는 단일 명목 궤적 기준임.
  - 결과는 명목 초기 조건에서 단일 궤적 시뮬레이션에 기반하며, 1000개 무작위 초기 조건 교환에 대한 이 실험의 평균 성능은 Table II에 별도로 보고되지만 본문 비교 지표와는 다를 수 있다.
- **미확인 사항** · 병렬 환경 수에 대한 논문 본문 명시 누락.
  - 병렬 환경 수(6개)는 제공된 페이지 텍스트에서 명시적으로 확인되지 않으며, 사용자 제공 설계 설명에만 존재한다.

### 추가 확인이 필요한 사항

- HLAS-Output의 단말 오차(h\_err, v\_err, γ\_err) 수치 누락
- 병렬 환경 수(6개)에 대한 논문 본문 명시 누락

## E002

**HLAS 구성 요소 제거 변형(고정 τ, 항i윈드업 제거)과 베이스라인 저수준 행동 DRL이 전체 HLAS와 비교해 학습 후 성능(위도, 단말 미스, 에피소드 수익)에서 어떤가?**

**비교 설계** · HLAS-Output vs HLAS-Control vs HLAS-Output-Fixed-τ vs HLAS-Output-NoAntiWindUp vs Baseline

**평가 절차** · Table I 하이퍼파라미터 사용. 각 훈련은 합리적 정상 상태 도달 시까지, 최대 약 35시간 실행. 데이터 포인트는 직전 100개 에피소드 평균 수익. 100-에피소드 이동 평균 유지, 신규 최고 값 시 네트워크 저장. Table II에 명시된 지표로 사후 훈련 평가.

**추가 자료 없음** · 현재까지의 분석입니다.

**실험 조건** · HLAS-Output, HLAS-Control, HLAS-Output-Fixed-τ (τ=4초 고정), HLAS-Output-NoAntiWindUp (손실 항 Eq. 13 제거), Baseline (매 타임스텝 자세 명령, 항i윈드업 미포함)

### 핵심 결과

전체 HLAS-Output과 비교해 HLAS-Control은 위도(31.05 deg vs 29.96 deg)와 Φ(0.679 vs 0.305)에서 약간 우수하며 단말 미스는 둘 다 0/1000이다. HLAS-Output-Fixed-τ(τ=4초 고정)는 위도 27.96 deg, Φ 27.78, 단말 미스 955/1000로 현저히 저조하다. HLAS-Output-NoAntiWindUp은 위도 24.72 deg, Φ 2.08, 단말 미스 7/1000로 저조하다. Baseline은 위도 26.39 deg, Φ 1.67, 단말 미스 21/1000이다. 모든 변형은 전체 HLAS-Output보다 성능이 떨어지거나 유사하며, 특히 고정 τ와 항i윈드업 제거가 학습 후 성능을 크게 저하시킨다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **할인 인자 γ** · 0.9999 (shared) · p013\_b000
- **학습률 LR** · 5 × 10⁻⁵ (shared) · p013\_b000
- **PPO Clip** · 0.2 (shared) · p013\_b000
- **τmax, τmin** · 30, 2 s (HLAS-Output) · p013\_b001
- **VF Coef** · 0.5 (HLAS-Output) · p013\_b001
- **Ent Coef** · 0 (HLAS-Output) · p013\_b001
- **AntiWindup** · Yes (HLAS-Output) · p013\_b001
- **Steps / Proc.** · 4096 (HLAS-Output) · p013\_b001
- **Batch Size** · 128 (HLAS-Output) · p013\_b001
- **τmax, τmin** · 30, 2 s (HLAS-Control) · p013\_b001
- **VF Coef** · 0.5 (HLAS-Control) · p013\_b001
- **Ent Coef** · 0 (HLAS-Control) · p013\_b001
- **AntiWindup** · Yes (HLAS-Control) · p013\_b001
- **Steps / Proc.** · 4096 (HLAS-Control) · p013\_b001
- **Batch Size** · 128 (HLAS-Control) · p013\_b001
- **τmax, τmin** · 30, 2 s (HLAS-Output-NoAntiWindUp) · p013\_b001
- **VF Coef** · 0.5 (HLAS-Output-NoAntiWindUp) · p013\_b001
- **Ent Coef** · 0 (HLAS-Output-NoAntiWindUp) · p013\_b001
- **AntiWindup** · No (HLAS-Output-NoAntiWindUp) · p013\_b001
- **Steps / Proc.** · 4096 (HLAS-Output-NoAntiWindUp) · p013\_b001
- **Batch Size** · 128 (HLAS-Output-NoAntiWindUp) · p013\_b001
- **τmax, τmin** · 4 \[fixed\] s (HLAS-Output-Fixed-τ) · p013\_b001
- **VF Coef** · 0.5 (HLAS-Output-Fixed-τ) · p013\_b001
- **Ent Coef** · 0.001 (HLAS-Output-Fixed-τ) · p013\_b001
- **AntiWindup** · Yes (HLAS-Output-Fixed-τ) · p013\_b001
- **Steps / Proc.** · 4096 (HLAS-Output-Fixed-τ) · p013\_b001
- **Batch Size** · 128 (HLAS-Output-Fixed-τ) · p013\_b001
- **τmax, τmin** · 2 \[fixed\] s (Baseline) · p013\_b001
- **VF Coef** · 100 (Baseline) · p013\_b001
- **Ent Coef** · 0.001 (Baseline) · p013\_b001
- **AntiWindup** · No (Baseline) · p013\_b001
- **Steps / Proc.** · 8192 (Baseline) · p013\_b001
- **Batch Size** · 256 (Baseline) · p013\_b001
- **평가 초기 조건 수** · 1000 (shared) · p012\_b029, p012\_b032
- **초기 조건 교란 범위** · x0 = x\*₀ ± 0.5 × ∆x (shared) · p012\_b029, p012\_b032
- **훈련 최대 시간** · 약 35 시간 (shared) · p012\_b032
- **데이터 포인트 평균 구간** · 직전 100개 에피소드 평균 수익 에피소드 (shared) · p012\_b032
- **이동 평균 유지 구간** · 100-에피소드 이동 평균 에피소드 (shared) · p012\_b032
- **네트워크 저장 조건** · 신규 최고 값 시 저장 (shared) · p012\_b032
- **네트워크 아키텍처** · Section III.D에 설명된 동일 아키텍처 사용 (shared) · p012\_b030, p012\_b031
- **작용 지속 시간** · τh = 4초 고정 초 (HLAS-Output-Fixed-τ) · p012\_b031
- **제거된 손실 항** · 항i윈드업 손실 항 Eq. (13) 제거 (PPO 서로게이트 목적 Eq. (12)에서) (HLAS-Output-NoAntiWindUp) · p012\_b031
- **자세 명령 주기** · 매 타임스텝 (2초마다) 초 (Baseline) · p012\_b031
- **항i윈드업 손실 항 포함 여부** · 미포함 (PPO 서로게이트 목적 Eq. (12)에 Eq. (13) 미포함) (Baseline) · p012\_b031

</details>

### 이 실험이 뒷받침하는 주장

- **HLAS-Control slightly outperforms HLAS-Output, suggesting the policy network was sufficiently capable of representing the control dependencies within the system dynamics in this problem.**
  - HLAS-Control: Latitude 31.05 deg, Φ 0.679, Terminal Miss Dist 35.26, Ψ 0, \# Terminal Misses 0/1000; HLAS-Output: Latitude 29.96 deg, Φ 0.305, Terminal Miss Dist 34.67, Ψ 0, \# Terminal Misses 0/1000.
  - Table II shows HLAS-Control achieves higher latitude (31.05 deg vs 29.96 deg), higher Φ (0.679 vs 0.305), higher terminal miss distance (35.26 vs 34.67), and same 0/1000 terminal misses as HLAS-Output. This supports the claim of slight outperformance on latitude and Φ, though terminal miss distance is marginally worse. · p012\_b032, p013\_b003
- **The HLAS-Output-Fixed-τ variant performs poorly, a possible explanation is the shorter action duration will see fewer states due to the shorter flight time between action samples.**
  - HLAS-Fixed-τ: Latitude 27.96 deg, Φ 27.78, Terminal Miss Dist 28.94, Ψ 27.78, \# Terminal Misses 955/1000.
  - Table II shows HLAS-Fixed-τ has much lower latitude (27.96 deg), very high Φ (27.78), high terminal misses (955/1000), and lower return (28.94) compared to HLAS-Output. This strongly supports the claim of poor performance. · p012\_b032, p013\_b003
- **The HLAS-Output-NoAntiWindUp variant also performed poorly. Although it is not shown here, with HLAS-Output-NoAntiWindUp the action mean drifts beyond the action limit in several parts of the trajectory during training and never falls back within limits.**
  - HLAS-NoAntiWindUp: Latitude 24.72 deg, Φ 2.08, Terminal Miss Dist 28.65, Ψ 2.08, \# Terminal Misses 7/1000.
  - Table II shows HLAS-NoAntiWindUp has lower latitude (24.72 deg), elevated Φ (2.08), 7/1000 terminal misses, and lower return (28.65) compared to HLAS-Output. This supports the claim of poor performance relative to HLAS-Output, though it is better than Fixed-τ and Baseline on terminal misses. · p012\_b032, p013\_b003

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table II columns are Latitude Achieved, Φ (nominal), Terminal Miss Dist., Ψ (nominal), \# Terminal Misses. The supplied result labels map 34.67 etc. to '단말 미스 거리' but the table header in image shows 'Undiscounted Ep. Ret. (average)' as a separate column not fully visible in text extraction.
  - Table II reports undiscounted average episode return only for nominal condition in Φ and Ψ columns, but the averaged undiscounted episode return over 1000 perturbations is not explicitly listed in the visible table rows; the values 34.67, 35.26, 28.94, 28.65, 29.38 appear under 'Terminal Miss Dist.' column in the supplied text labels, creating ambiguity about whether those are returns or distances.
- **해석 범위** · Page 12 Section C compares variants for Problem 1; Page 13 Section D states Problem 2 employs HLAS-Control variant only.
  - Results are specific to Problem 1 (maximum latitude crossing) with 1000 randomized initial conditions; they do not generalize to Problem 2 (debris avoidance) which uses only HLAS-Control.

### 추가 확인이 필요한 사항

- Table II에 'Undiscounted Ep. Ret. (average)' 열의 실제 수치가 텍스트 추출에서 명확히 분리되지 않아, 위도/Φ/단말 미스 거리 값과 에피소드 수익 값이 혼동될 가능성이 있음.

## E003

**문제 2(잔해 회피)에서 HLAS-Control 계획자가 100개 무작위 초기 조건에서 NLP와 비교해 목표 도달 및 장애물 회피에서 어떤 성능을 보이는가?**

**비교 설계** · HLAS-Control vs NLP(잔해장 궤적 계획)

**평가 절차** · HLAS-Control 변형 사용, 보상 구조 Eq. (10): L=0, Φ=0, Ψ=단말 타원체. C0=5, 스케일 ¯h=1000 m, ¯θ=1 deg, ¯φ=1 deg. 단말 조건: \|h−hf\|≤500 m, \|θ−θf\|≤1 deg, \|φ−φf\|≤1 deg. 장애물 교차 시 조기 종료. 오프라인 훈련 약 16시간(노트북 하드웨어). NLP는 이산점 수에 민감해 수렴 실패 또는 장애물 간 '덫'에 빠짐, 해 탐색 수 분 이상 소요 가능.

**추가 자료 없음** · 현재까지의 분석입니다.

**실험 조건** · HLAS-Control 훈련 정책(문제 1과 동일한 변형) vs NLP(장애물 없음 → 있음 순서로 풀고, 첫 해를 두 번째 풀기의 초기 추측으로 사용)

### 핵심 결과

HLAS-Control 계획자는 100개 무작위 초기 조건 모두에서 잔해장 교차 없이 허용 오차 내 재진입 위치(hf=24384±1000 m, θf=0±1 deg, φf=50±1 deg)에 도달했다. 반면 NLP는 이산점 수에 민감하게 수렴 실패하거나 장애물 간 '덫'에 갇혀 일관되지 못했으며, 해 탐색에 수 분 이상 소요될 수 있었다. Fig. 9는 100개 HLAS 궤적(빨강)과 잔해장(연한 빨강 타원), 목표 지점(파랑 점)을 보여주고, Fig. 10은 도전적 초기 조건에서 HLAS(빨강)가 목표에 도달하는 반면 NLP(회색)가 두 장애물 사이에 갇히는 모습을 보여준다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **훈련 정책 변형** · HLAS-Control (shared) · p013\_b015, p013\_b033, p014\_b038, image:page\_014
- **보상 구조 Eq. (10) 항 L** · 0 (shared) · p013\_b015, p013\_b033, p014\_b038, image:page\_014
- **보상 구조 Eq. (10) 항 Φ** · 0 (shared) · p013\_b015, p013\_b033, p014\_b038, image:page\_014
- **보상 구조 Eq. (10) 항 Ψ** · 단말 타원체 (shared) · p013\_b015, p013\_b033, p014\_b038, image:page\_014
- **C0** · 5 (shared) · p013\_b033, p014\_b038, image:page\_014
- **고도 스케일 ¯h** · 1000 m (shared) · p013\_b033, p014\_b038, image:page\_014
- **경도 스케일 ¯θ** · 1 deg (shared) · p013\_b033, p014\_b038, image:page\_014
- **위도 스케일 ¯φ** · 1 deg (shared) · p013\_b033, p014\_b038, image:page\_014
- **단말 조건 고도 허용 오차 \|h−hf\|** · ≤500 m (shared) · p013\_b033, p014\_b038, image:page\_014
- **단말 조건 경도 허용 오차 \|θ−θf\|** · ≤1 deg (shared) · p013\_b033, p014\_b038, image:page\_014
- **단말 조건 위도 허용 오차 \|φ−φf\|** · ≤1 deg (shared) · p013\_b033, p014\_b038, image:page\_014
- **종단 고도 hf** · 24384 ± 1000 m (shared) · p013\_b015, p014\_b038, image:page\_014
- **종단 경도 θf** · 0 ± 1 deg (shared) · p013\_b015, p014\_b038, image:page\_014
- **종단 위도 φf** · 50 ± 1 deg (shared) · p013\_b015, p014\_b038, image:page\_014
- **초기 위치 분포** · 반경 50 ± 5 준원(종단 위치 주변) deg (shared) · p013\_b015, p014\_b038, image:page\_014
- **초기 고도 h0** · 79248 ± 2000 m (shared) · p013\_b015, p014\_b038, image:page\_014
- **초기 속도 v0** · 7802 ± 100 m/s (shared) · p013\_b015, p014\_b038, image:page\_014
- **초기 비행 경로 각 γ** · −1 ± 1 deg (shared) · p013\_b015, p014\_b038, image:page\_014
- **초기 진행 방향 ψ0 오차** · 종단 지점을 향하도록 설정, ±5 오차 deg (shared) · p013\_b015, p014\_b038, image:page\_014
- **오프라인 훈련 시간** · 약 16(노트북 하드웨어) 시간 (shared) · p013\_b033, p014\_b038, image:page\_014
- **장애물 교차 시 처리** · 조기 종료 (HLAS-Control) · p013\_b015, p013\_b033, p014\_b038, image:page\_014
- **해 풀이 순서** · 장애물 없음 → 장애물 있음(첫 해를 두 번째 풀기의 초기 추측으로 사용) (NLP) · p014\_b030, p014\_b039, image:page\_014
- **수렴 민감도 요인** · 이산점 수(너무 크거나 작으면 수렴 실패) (NLP) · p014\_b038, image:page\_014
- **초기 조건 간 이산점 재사용 가능성** · 한 초기 조건에서 작동한 이산점이 다른 초기 조건에서 작동하지 않을 수 있음 (NLP) · p014\_b038, image:page\_014
- **해 탐색 소요 시간** · 수 분 이상(솔버가 '덫'에 빠지면 더 오래) 분 (NLP) · p014\_b038, image:page\_014

</details>

### 이 실험이 뒷받침하는 주장

- **HLAS-Control은 문제 2(잔해 회피)에서 100개 무작위 초기 조건 모두 장애물 교차 없이 허용 오차 내 재진입 위치에 도달한다.**
  - HLAS-Control: 100개 초기 조건 모두 성공, 장애물 미교차, 허용 오차 내 도달. NLP: 일관되지 않음, 수렴 실패 및 덫 발생.
  - HLAS-Control이 100/100 성공으로 목표 도달과 장애물 회피를 모두 달성한 반면, NLP는 이산점 수에 따른 수렴 실패와 장애물 간 덫에 빠지는 등 일관되지 못했다. 이는 HLAS-Control이 이 문제에서 NLP보다 우수함을 직접적으로 지지한다. · p013\_b033, p014\_b038, image:page\_014
- **NLP는 장애물 없는 문제로 먼저 푼 후 장애물 있는 문제를 두 번째로 풀며 첫 해를 초기 추측으로 사용하는 'warm-start' 절차를 시도했다.**
  - NLP warm-start: 때때로 작동하지만 두 장애물 간 덫에 갇혀 실패하는 경우도 있음.
  - 이 방법은 때때로 작동했지만, Fig. 10에서 보듯이 두 장애물 사이에 궤적이 갇혀 경계 조건을 만족하지 못하는 경우가 있었다. 이는 NLP의 수렴 취약성을 보완하는 부차적 방법이며, HLAS-Control의 안정성과 대조된다. · p014\_b030, p014\_b039, image:page\_014

### 결과 해석과 적용 범위

- **보고상 확인 사항** · HLAS-Control 결과는 100개 초기 조건 모두 성공이라는 서술만 제공되며, 세부 수치 지표는 누락됨.
  - HLAS-Control의 100개 초기 조건에 대한 개별 성공/실패 비율, 평균 도달 시간, 궤적 길이 등 정량적 수치는 보고되지 않았으며, '모든 초기 조건에서 성공'이라는 질적 진술만 존재한다.
- **해석 범위** · HLAS-Control의 일반화 성능은 이 특정 잔해장 구성에 한정됨.
  - 정책은 준정적 잔해장과 목표 상태를 암기한 상태로 훈련되었으며, 동적 장애장이나 임의 맵으로의 일반화는 향후 과제로 남겨둔다.
- **미확인 사항** · NLP의 정확한 성공/실패 횟수와 평균 계산 시간은 보고되지 않음.
  - NLP의 전체 성공률(100개 중 몇 개 성공)은 명시되지 않았으며, '일관되지 않음'과 '수 분 이상 소요'라는 질적 설명만 존재한다.
- **보고상 확인 사항** · NLP warm-start 결과는 단일 대표 사례(Fig. 10)로만 제시됨.
  - Fig. 10은 하나의 도전적 초기 조건만 보여주며, NLP warm-start이 100개 초기 조건 중 몇 개에서 성공/실패했는지 정량적 결과는 제공되지 않는다.

### 추가 확인이 필요한 사항

- HLAS-Control의 100개 초기 조건에 대한 개별 성공/실패 비율, 평균 도달 시간, 궤적 길이 등 정량적 수치 미보고
- NLP의 전체 성공/실패 횟수(100개 중 몇 개) 미보고
- NLP warm-start의 100개 초기 조건별 성공/실패 횟수 미보고

## E004

**HLAS 접근법이 표준 DRL 구현과 비교해 훈련 단계 수(정상 상태 도달 시)와 목적 함수 값에서 어떤 개선을 보이는가?**

**비교 설계** · HLAS vs 표준 DRL(베이스라인) 훈련 효율성 및 목적 함수

**평가 절차** · 문제 1 설정과 동일한 PPO 훈련. HLAS는 약 75% 적은 훈련 단계로 정상 상태 달성, 목적 함수 18% 개선(초록 및 결론 섹션에서 주장).

**실험 조건** · HLAS DRL(제약된 입력 시퀀스가 여러 타임스텝 동안 실행) vs 표준 DRL(저수준 입력, 매 타임스텝 행동 결정). 두 조건 모두 문제 1 설정과 동일한 PPO 훈련 프로토콜을 사용함.

### 핵심 결과

HLAS DRL이 표준 DRL 대비 정상 상태 도달에 약 75% 적은 훈련 단계가 필요하며, 목적 함수(위도 범위 기준 경로 성능)가 18% 개선됨. 또한 하이퍼파라미터에 대한 민감도가 낮다고 보고됨. 이 결과는 초록(p001\_b007)과 결론(p015\_b009)에서 일관되게 주장됨.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **비교 대상** · HLAS DRL vs 표준 DRL(저수준 입력, 매 타임스텝 행동 결정) (shared) · p015\_b009
- **HLAS 행동 정의** · 제약된 입력 시퀀스가 여러 타임스텝 동안 실행 (HLAS DRL) · p015\_b009
- **표준 DRL 행동 정의** · 저수준 입력, 행동 결정을 매 타임스텝 수행 (표준 DRL) · p015\_b009
- **훈련 알고리즘** · PPO (shared) · p001\_b007
- **문제 설정** · 문제 1(최대 위도 횡단, 우주왕복선 재진입) (shared) · p001\_b007
- **총 훈련 시간(장애물 회피 문제 기준)** · 약 16시간(사용 하드웨어 기준) 시간 (장애물 필드 문제(문제 2)) · p015\_b009

</details>

### 이 실험이 뒷받침하는 주장

- **HLAS가 표준 DRL 대비 경로 성능(위도 범위)을 18% 향상시킴**
  - HLAS DRL이 목적 함수(위도 범위 기준)에서 18% 개선 달성
  - 초록(p001\_b007)과 결론(p015\_b009)에서 동일한 수치로 주장되며, 실험 결과와 일치함. · p001\_b007, p015\_b009
- **HLAS가 정상 상태 도달에 약 75% 적은 훈련 단계 필요**
  - HLAS DRL이 표준 DRL 대비 약 75% 적은 훈련 단계로 정상 상태 달성
  - 초록(p001\_b007)과 결론(p015\_b009)에서 일관되게 보고됨. · p001\_b007, p015\_b009
- **HLAS가 하이퍼파라미터에 덜 민감함**
  - HLAS DRL이 표준 DRL보다 하이퍼파라미터에 대한 민감도가 낮음
  - 결론(p015\_b009)에서만 명시되며, 정량적 수치는 제시되지 않음. · p015\_b009

### 추가 확인이 필요한 사항

- PPO 하이퍼파라미터 및 보상 함수 등 문제 1의 상세 훈련 설정
- 훈련 곡선 그래프(정상 상태 도달 시점의 시각적 근거) 및 정량적 단계 수

## E005

**제안된 항i윈드업 손실 항 Eq. (13)이 정책 평균 수익을 높이는가?**

**비교 설계** · 항i윈드업 손실 항 포함 vs 미포함(수치 예시)

**평가 절차** · 섹션 IV에서 유도된 페널티 함수 P(µ)=max(\|µ\|−1,0)²를 PPO 서로게이트 목적에 추가. 상수 α=1.5, β=2, dtar=ϵ²(ϵ≈0.1). Algorithm 1에 따라 각 그래디언트 스텝에서 계수 c 적응.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · 1) 항i윈드업 항 Lµθ 포함 PPO 목적 함수 (HLAS-Output); 2) 항i윈드업 항 미포함 (HLAS-Output-NoAntiWindUp)

### 핵심 결과

항i윈드업 항 미포함 변형(HLAS-Output-NoAntiWindUp)은 행동 평균이 여러 궤적 구간에서 한계 밖으로 drift하여 한계 내로 돌아오지 않으며 성능이 저조함(Table II: 위도 24.72 deg, 단말 미스 7/1000). 초록에서는 항 포함이 수치 예시에서 평균 정책 수익을 증가시킨다고 주장하나, 평균 정책 반환의 직접 수치 비교는 제공된 텍스트에 누락됨.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **PPO 서로게이트 목적 함수 항** · L\_PPO(θ) = Ê\_h\[L\_clip^h(θ) + C1 L\_VF^h(θ) − C2 S\[π\_θ\](s\_h) + L\_µθ(s\_h)\] (shared) · p007\_b002, p007\_b009, p007\_b012, p007\_b013, p007\_b014, p007\_b015, p007\_b016, p007\_b017, p007\_b018, p007\_b019, p007\_b020, p007\_b021, p007\_b022
- **항i윈드업 손실 항 Lµθ** · L\_µθ(s\_h) = Ê\_h\[Σ\_\{j=1\}^\{dim(a)\} c\_j max(\|µ\_\{j,θ\}(s\_h)\| − (1 − ϵ), 0)²\] (항i윈드업 항 포함) · p007\_b014, p007\_b015, p007\_b016, p007\_b017, p007\_b018, p007\_b019, p007\_b020, p007\_b021, p007\_b022
- **항i윈드업 손실 항 포함 여부** · 제거됨(HLAS-Output-NoAntiWindUp) (항i윈드업 항 미포함) · p012\_b031
- **페널티 함수 P(µ)** · P(µ) = max(\|µ\| − 1, 0)² (shared) · p008\_b029, p008\_b030, p008\_b031, p008\_b032, p008\_b033, p008\_b034, p008\_b035
- **페널티 계수 적응 상수 α** · 1.5 (shared) · p009\_b008
- **페널티 계수 적응 상수 β** · 2 (shared) · p009\_b008
- **목표 편차 dtar** · ϵ², ϵ ≈ 0.1 (shared) · p009\_b000, p009\_b001, p009\_b002, p009\_b003, p009\_b004, p009\_b005, p009\_b006
- **계수 c 적응 알고리즘** · Algorithm 1: 각 그래디언트 스텝에서 d\_j = Ê\_h\[max(\|µ\_\{j,θ\}(s\_h)\| − 1, 0)²\] 계산 후 d\_j \< dtar/α이면 c\_j ← c\_j/β, d\_j \> dtar·α이면 c\_j ← c\_j·β (shared) · p009\_b009, p009\_b010, p009\_b011, p009\_b012, p009\_b013, p009\_b014, p009\_b015, p009\_b016, p009\_b017, p009\_b018, p009\_b019, p009\_b020, p009\_b021, p009\_b022, p009\_b023, p009\_b024, p009\_b025, p009\_b026, p009\_b027, p009\_b028
- **구현 단순화: 단일 계수 c 및 (1−ϵ) 사용** · 모든 행동 차원에 대한 합을 경험 평균 내에 합산하여 단일 계수 c 적응; max 함수 내에 (1 − ϵ), ϵ ≈ 0.1 사용 (shared) · p009\_b033, p009\_b034, p009\_b035, p009\_b036, p009\_b037, p009\_b038, p009\_b039, p009\_b040, p009\_b041, p009\_b042, p009\_b043, p009\_b044, p009\_b045, p009\_b046, p009\_b047, p009\_b048, p009\_b049, p009\_b050, p009\_b051, p009\_b052, p009\_b053, p009\_b054, p009\_b055, p009\_b056, p009\_b057, p009\_b058
- **병렬 환경 인스턴스 수** · 6 (shared) · p009\_b028
- **환경당 액션 스텝 수** · 4096 (shared) · p009\_b028
- **최적화 단계 미니배치 크기** · 128 액션 스텝 (shared) · p009\_b028
- **네트워크 은닉층 구조** · 공유 은닉층 2개(각각 256 유닛), 그 후 정책과 가치 함수 간 균등 분할 추가 은닉층 256 유닛 (shared) · p009\_b028
- **활성화 함수** · ReLU (shared) · p009\_b028
- **수치 적분 시간 단계 dt** · 2 s (shared) · p009\_b028
- **할인 인자 γ** · 0.9999 (shared) · p012\_b028
- **평가 초기 조건 수** · 1000개의 랜덤화된 초기 조건 (shared) · p012\_b029, p012\_b030
- **추론 시 행동 선택** · 결정적 행동 평균만 사용, a = µ\_θ(s) (shared) · p007\_b000

</details>

### 이 실험이 뒷받침하는 주장

- **초록에서 항i윈드업 손실 항 Eq. (13)을 포함하면 수치 예시에서 평균 정책 수익이 증가한다고 주장함**
  - HLAS-Output-NoAntiWindUp은 행동 평균이 여러 궤적 구간에서 한계 밖으로 drift하여 한계 내로 돌아오지 않으며 성능이 저조함(Table II: 위도 24.72 deg, 단말 미스 7/1000). HLAS-Output(항 포함)은 이와 대조적으로 한계 내 행동 평균을 유지함.
  - 초록의 일반적 주장이며, 구체적 수치나 통계적 유의성은 제시되지 않음. · p001\_b007
- **섹션 IV에서 페널티 함수 P(µ)=max(\|µ\|−1,0)²를 PPO 서로게이트 목적에 추가하고, Algorithm 1에 따라 각 그래디언트 스텝에서 계수 c를 적응시킴**
  - 항 미포함 변형(HLAS-Output-NoAntiWindUp)은 행동 평균 drift와 성능 저하를 보임.
  - 방법 선택의 구현 근거이며, 결과 자체가 인과적 효과를 입증하지는 않음. · p007\_b012, p008\_b029, p012\_b032

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 평균 정책 반환의 직접 수치 비교가 누락됨.
  - 초록은 '수치 예시'에서 평균 수익 증가를 주장하지만, 해당 수치 예시의 구체적 평균 수익 수치나 항 포함/미포함 간 직접 비교 표는 본문에서 명시적으로 제시되지 않음. Table II의 단말 미스 및 위도 결과만 간접적 증거로 사용 가능.
- **해석 범위** · HLAS-Output-NoAntiWindUp의 행동 평균 drift 및 성능 저하만 보고됨.
  - 결과는 우주왕복선 재진입 문제의 HLAS-Output 변형에 한정되며, 다른 태스크나 환경으로 일반화할 수 없음.
- **미확인 사항** · 평균 정책 반환 수치 누락.
  - Table II 전체 내용과 항 포함 변형의 평균 정책 반환 정확값이 제공된 텍스트에 없으므로, 항 포함/미포함 간 평균 수익 차이를 정량적으로 비교할 수 없음.
- **보고상 확인 사항** · 행동 평균 drift의 정량적 지표 누락.
  - 행동 평균 drift 관찰은 질적 설명이며, drift 크기나 지속 기간 등 정량적 지표는 제시되지 않음.

### 추가 확인이 필요한 사항

- HLAS-Output(항 포함)의 평균 정책 반환 정확값
- HLAS-Output-NoAntiWindUp의 평균 정책 반환 정확값
- Table II 전체 행/열 내용
- 행동 평균 drift의 정량적 크기

## 논문 분석 범위와 한계

- 문제 1의 HLAS-Output vs HLAS-Control 직접 비교가 Table II에 명시적으로 분리되어 있는지, 아니면 Fig. 6/7의 단일 명목 궤적 결과만 보고되는지 텍스트에서 완전히 명확하지 않음. Table II에 'HLAS-Output'과 'HLAS-Control' 행이 모두 존재하므로 별도 행으로 간주함. Fig. 8 훈련 곡선의 구체적 수치 값은 텍스트에서 추출 불가(이미지 필요). 항i윈드업 단독 비교의 '수치 예시'가 어떤 실험 실행에 해당하는지 특정 페이지에 명확히 명시되지 않음(섹션 V.C에서 입증한다고만 언급). PDF 텍스트 추출로 인해 표/그림 내 일부 수치 레이아웃이 불완전할 수 있음.

---

이 보고서는 Agent가 PDF에서 추출한 분석입니다. 완료 상태는 처리 진행도를 뜻합니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
