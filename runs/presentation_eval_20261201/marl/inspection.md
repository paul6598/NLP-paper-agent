# marl — 논문 실험 분석

**부분 완료** · 찾은 실험 7개 · 분석 완료 1/7개 · 추가 읽기 후 재분석 2회

## 논문 개요

본 논문은 GRF(Google Research Football) 11대11 전면 시나리오에서 V-GEPF(계층적 시각 기반 보상 형성)를 MAPPO, IPPO, HAPPO, MAPPO-xT 베이스라인과 비교하고, 적응적 기술 선택 모듈의 제거 실험, 잠재 함수 계수 ρ 탐색, 아카데미 카운터어택 추가 실험을 수행한다.

## 실험 목록

- [E001 — GRF 11대11 easy 태스크에서 V-GEPF와 SOTA 베이스라인(MAPPO-xT, MAPPO, HAPPO, IPPO)의 평균 승률 곡선을 비교한다.](#e001) · 추가 확인 한도 도달
- [E002 — GRF 11대11 hard 태스크에서 V-GEPF와 SOTA 베이스라인(MAPPO-xT, MAPPO, HAPPO, IPPO)의 평균 승률 곡선을 비교한다.](#e002) · 추가 확인 한도 도달
- [E003 — MAPPO와 V-GEPF로 학습된 정책의 스타일을 레이더 차트(총 패스, 골, 패스 성공률, 총 슈팅, 총 점유, 슈팅 성공률)로 미세 비교한다.](#e003) · 추가 확인 한도 도달
- [E004 — 적응적 기술 선택 모듈의 필요성을 검증하기 위해 V-GEPF와 고정 VLM 기반 잠재 함수(공격/수비/드리블/형성 지시어 각각)를 레이더 차트로 비교한다.](#e004) · 추가 확인 한도 도달
- [E005 — GRF 11대11 hard 시나리오에서 보상 계수 ρ의 값(1, 0.5, 0.1)에 따른 평균 승률 곡선을 분석한다.](#e005) · 추가 확인 한도 도달
- [E006 — 아카데미 카운터어택 easy/hard 시나리오에서 V-GEPF와 MAPPO의 평균 승률 곡선을 비교한다(추가 실험).](#e006) · 분석 완료
- [E007 — V-GEPF의 잠재 함수 값이 학습 중 어떻게 변화하는지 단일 런으로 분석한다(잠재 함수 분석).](#e007) · 추가 확인 한도 도달

## E001

**GRF 11대11 easy 태스크에서 V-GEPF와 SOTA 베이스라인(MAPPO-xT, MAPPO, HAPPO, IPPO)의 평균 승률 곡선을 비교한다.**

**비교 설계** · V-GEPF vs MAPPO-xT / MAPPO / HAPPO / IPPO

**평가 절차** · 32 워커, 워커당 에포크 3000 스텝, 300 에포크(약 2800만 스텝), V-GEPF는 50 에포크마다 기술 선택, VLM=CLIP-RN50, vLLM=MiniCPM-Llama3-V2.5, 보상 계수 ρ=0.5, 희소 골 보상(골당 +1), 에피소드 최대 3000 스텝. Appendix C.2 하이퍼파라미터와 동일 설정 사용.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · GRF academy 11\_vs\_11 easy (난이도 0.05), 32 워커, 워커당 에포크 3000 스텝, 300 에포크(약 2800만 스텝), V-GEPF는 50 에포크마다 기술 선택, VLM=CLIP-RN50, vLLM=MiniCPM-Llama3-V2.5, 보상 계수 ρ=0.5, 희소 골 보상(골당 +1), 에피소드 최대 3000 스텝. Appendix C.2 하이퍼파라미터와 동일 설정 사용.

### 핵심 결과

GRF 11 vs 11 easy 태스크에서 V-GEPF의 평균 승률 곡선은 모든 SOTA 베이스라인(MAPPO-xT, MAPPO, HAPPO, IPPO)보다 최종적으로 높으며, 특히 IPPO를 큰 차이로 앞선다. HAPPO, MAPPO, MAPPO-xT는 초기 수렴 속도에서 우위를 보이나 최종 승률은 V-GEPF보다 낮다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **워커 수** · 32 개 (shared) · p005\_b010
- **워커당 에포크 스텝** · 3000 스텝 (shared) · p005\_b010
- **총 에포크** · 300 에포크 (shared) · p005\_b010
- **총 학습 스텝(약)** · 2800만 스텝 (shared) · p005\_b010
- **기술 선택 주기** · 50 에포크 (V-GEPF) · p005\_b010
- **VLM 모델** · CLIP-RN50 (shared) · p005\_b010
- **vLLM 모델** · MiniCPM-Llama3-V2.5 (shared) · p005\_b010
- **보상 유형** · 희소 골 보상(골당 +1) (shared) · p005\_b008
- **에피소드 최대 길이** · 3000 스텝 (shared) · p005\_b008
- **하이퍼파라미터 참조** · Appendix C.2와 동일 (shared) · p005\_b010
- **기반 알고리즘** · MAPPO (V-GEPF) · p005\_b010
- **베이스라인 알고리즘** · MAPPO, IPPO, HAPPO, MAPPO-xT (비교 대상) · p005\_b010
- **잠재 함수** · FIFA World Cup 2018 기반 xT(expected threat) 값 (MAPPO-xT) · p006\_b042
- **태스크 난이도** · easy (0.05) (GRF 11\_vs\_11 easy) · p006\_b067, image:page\_006, image:E001\_step\_0\_tool

</details>

### 이 실험이 뒷받침하는 주장

- **11 vs 11 easy 태스크에서 V-GEPF가 모든 베이스라인보다 승률이 높으며, 특히 IPPO를 유의하게 앞선다**
  - V-GEPF 최종 승률이 MAPPO-xT, MAPPO, HAPPO, IPPO 모두보다 높음. IPPO와의 격차가 가장 큼.
  - 본문 5.2절과 Figure 3(a) 캡션이 직접 서술한 결과로, 그래프의 정량적 수치는 라벨이 없어 추정하지 않음. · p006\_b067, image:page\_006, image:E001\_step\_0\_tool
- **HAPPO, MAPPO, MAPPO-xT는 수렴 속도에서 우위를 보이나 최종 승률은 V-GEPF보다 낮다**
  - 초기 학습 단계(수렴 속도)는 세 베이스라인이 빠르지만, 학습 종료 시점의 최종 승률은 V-GEPF가 더 높음.
  - 본문 5.2절의 명시적 비교 결과. · p006\_b067, image:page\_006, image:E001\_step\_0\_tool
- **느린 수렴 속도는 잠재 기반 보상이 협력 정책(드리블, 포메이션 유지 등)을 탐색하도록 유도하기 때문**
  - 해당 실험 결과만으로는 인과를 단정할 수 없으며, 저자의 설명으로만 기록.
  - 저자의 해석(claim), 인과 단정은 아님. · p006\_b067

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 3(a)에는 V-GEPF, MAPPO-xT, MAPPO, HAPPO, IPPO의 평균 승률 곡선이 시각화되어 있으나, 축 눈금 외에 데이터 포인트나 범례 수치가 제공되지 않음.
  - Figure 3(a)의 곡선에서 각 알고리즘의 최종 승률 수치, 표준편차, 신뢰구간, 특정 스텝에서의 정확한 값은 텍스트나 그래프 라벨로 명시되지 않아 추출 불가.
- **해석 범위** · IPPO와의 차이를 'significantly surpassing'으로 표현했으나, 검정 방법이나 유의 수준은 명시되지 않음.
  - 본문은 '유의하게 surpass'라는 서술만 제공하며, 통계적 유의성 검정(p-value, 신뢰구간 등)은 보고되지 않음.

### 추가 확인이 필요한 사항

- Figure 3(a)에서 각 알고리즘의 최종 승률 정확한 수치
- 표준편차 또는 신뢰구간 값
- 통계적 유의성 검정 결과(p-value 등)
- 각 알고리즘별 특정 스텝에서의 승률 값
- Appendix C.2의 세부 하이퍼파라미터 값(학습률, 배치 크기 등)

## E002

**GRF 11대11 hard 태스크에서 V-GEPF와 SOTA 베이스라인(MAPPO-xT, MAPPO, HAPPO, IPPO)의 평균 승률 곡선을 비교한다.**

**비교 설계** · V-GEPF vs MAPPO-xT / MAPPO / HAPPO / IPPO

**평가 절차** · 32 워커, 워커당 에포크 3000 스텝, 300 에포크(약 2800만 스텝), V-GEPF는 50 에포크마다 기술 선택, VLM=CLIP-RN50, vLLM=MiniCPM-Llama3-V2.5, 보상 계수 ρ=0.5, 희소 골 보상(골당 +1), 에피소드 최대 3000 스텝. Appendix C.2 하이퍼파라미터와 동일 설정 사용.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · GRF academy 11\_vs\_11 hard (난이도 0.95), 홈팀 11명 모두 RL 정책, 상대팀 11명은 내장 스크립트, 희소 골 보상(골당 +1), 에피소드 최대 3000 스텝, 32 워커, 워커당 에포크 3000 스텝, 300 에포크(약 2800만 스텝), V-GEPF는 50 에포크마다 기술 선택, VLM=CLIP-RN50, vLLM=MiniCPM-Llama3-V2.5, 보상 계수 ρ=0.5, Appendix C.2 하이퍼파라미터 동일 적용.

### 핵심 결과

11대11 hard 태스크에서 V-GEPF는 모든 SOTA 베이스라인(MAPPO-xT, MAPPO, HAPPO, IPPO)보다 유의하게 높은 평균 승률을 기록한다. MAPPO, MAPPO-xT, HAPPO의 평균 승률 곡선은 약 1500만 스텝에서 정체되는 반면, V-GEPF는 vLLM/VLM 기반 적응적 기술 선택을 통해 지역 최적점을 피하고 최종적으로 더 높은 승률을 달성한다. IPPO에 대한 구체적 곡선 행동과 최종 승률 수치는 텍스트에 명시되지 않았다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **워커 수** · 32 개 (shared) · p005\_b010
- **워커당 에포크 스텝** · 3000 스텝 (shared) · p005\_b010
- **총 에포크** · 300 에포크 (shared) · p005\_b010
- **총 학습 스텝(약)** · 2800만 스텝 (shared) · p005\_b010
- **기술 선택 주기** · 50 에포크 (V-GEPF) · p005\_b010
- **VLM 모델** · CLIP-RN50 (shared) · p005\_b010
- **vLLM 모델** · MiniCPM-Llama3-V2.5 (shared) · p005\_b010
- **보상 조건** · 골 득점 시에만 보상(희소 보상) (shared) · p005\_b008
- **에피소드 최대 길이** · 3000 스텝 (shared) · p005\_b008
- **하이퍼파라미터 출처** · Appendix C.2와 동일 (shared) · p006\_b067
- **보상 계수 ρ** · 0.5 (V-GEPF) · p005\_b010
- **태스크** · GRF academy 11\_vs\_11 hard (난이도 0.95) (shared) · p005\_b008
- **제어 주체** · 홈팀 11명 RL 정책, 상대팀 11명 내장 스크립트 (shared) · p005\_b008
- **비교 알고리즘** · V-GEPF, MAPPO-xT, MAPPO, HAPPO, IPPO (shared) · p005\_b010
- **잠재 함수** · FIFA World Cup 2018 기반 xT(예상 위협) 위치 매핑 (MAPPO-xT) · p005\_b010, p006\_b042
- **기반 알고리즘** · MAPPO (V-GEPF) · p005\_b010

</details>

### 이 실험이 뒷받침하는 주장

- **11대11 hard 태스크에서 V-GEPF가 모든 베이스라인(MAPPO-xT, MAPPO, HAPPO, IPPO)보다 유의하게 높은 승률을 기록하며, MAPPO/MAPPO-xT/HAPPO는 약 1500만 스텝에서 곡선이 정체된다.**
  - V-GEPF가 모든 베이스라인을 상회하며, MAPPO/MAPPO-xT/HAPPO는 약 1500만 스텝에서 정체된다.
  - 본 실험 결과가 해당 주장을 직접 뒷받침한다. 단, 최종 승률의 정확한 수치는 텍스트에 명시되지 않고 Figure 3(b) 곡선에서만 확인할 수 있다. · p006\_b092, p006\_b089

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 11대11 hard 태스크의 정확한 최종 승률 값과 IPPO 곡선 세부 행동은 본문 텍스트에 명시되지 않음.
  - 텍스트는 V-GEPF가 모든 베이스라인을 상회한다고만 서술하고, IPPO의 hard 태스크 곡선 행동이나 각 알고리즘의 최종 승률 수치를 구체적으로 제시하지 않는다.
- **해석 범위** · 평균 승률 곡선 외에 분산, 신뢰구간, 유의성 검정 결과가 보고되지 않음.
  - 결과는 단일 시드/런에 기반한 평균 곡선으로 보이며, 신뢰구간이나 통계적 유의성 검정 결과는 제공되지 않아 인과적 일반화에는 제한이 있다.
- **미확인 사항** · 11대11 hard 태스크의 알고리즘별 최종 승률 수치 및 곡선 상세 값이 텍스트에 누락됨.
  - Figure 3(b)의 실제 곡선 수치(최종 승률, 수렴 지점 등)는 이미지에서만 확인 가능하며 텍스트에 명시된 수치가 없어 정확한 값을 추출할 수 없다.

### 추가 확인이 필요한 사항

- 11대11 hard 태스크의 알고리즘별 최종 승률 수치
- IPPO의 hard 태스크 곡선 세부 행동
- 곡선의 신뢰구간/표준편차 및 통계적 유의성 수치

## E003

**MAPPO와 V-GEPF로 학습된 정책의 스타일을 레이더 차트(총 패스, 골, 패스 성공률, 총 슈팅, 총 점유, 슈팅 성공률)로 미세 비교한다.**

**비교 설계** · MAPPO vs V-GEPF

**평가 절차** · 동일 학습 설정 하에 학습된 정책을 6개 스타일 차원으로 평가. Figure 4(a) MAPPO, Figure 4(b) V-GEPF.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

### 핵심 결과

Figure 4 compares MAPPO and V-GEPF policy styles on six dimensions (Total Passes, Goal, Pass Success Rate, Total Shots, Total Possession, Shot Success Rate). Authors claim V-GEPF is superior to MAPPO in all aspects, indicating greater alignment with human cognition. Exact per-dimension values for each condition are not verifiable from supplied text.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **benchmark / task** · Google Research Football (GRF) full-field 11 vs 11 (shared) · p005\_b008, p005\_b010
- **episode max steps** · 3000 steps (shared) · p005\_b008
- **reward condition** · goal only (sparse reward) (shared) · p005\_b008
- **workers** · 32 (shared) · p005\_b010
- **steps per worker per epoch** · 3000 steps (shared) · p005\_b010
- **training epochs** · 300 (shared) · p005\_b010
- **total training steps** · approximately 28 million steps (shared) · p005\_b010
- **skill selection interval** · 50 epochs (shared) · p005\_b010
- **VLM** · CLIP-RN50 (shared) · p005\_b010
- **vLLM** · MiniCPM-Llama3-V2.5 (shared) · p005\_b010
- **algorithm** · MAPPO (MAPPO) · p005\_b010, p006\_b063
- **algorithm** · MAPPO enhanced by V-GEPF (V-GEPF) · p005\_b010, p006\_b064
- **figure** · Figure 4: Comparison of policy styles trained with MAPPO and MAPPO enhanced by V-GEPF (shared) · p006\_b065
- **radar chart dimensions** · Total Passes, Goal, Pass Success Rate, Total Shots, Total Possession, Shot Success Rate (shared) · p006\_b063, p006\_b064

</details>

### 이 실험이 뒷받침하는 주장

- **V-GEPF is superior to MAPPO in all aspects, indicating that V-GEPF leads to a policy that is more aligned with human cognition.**
  - Authors claim V-GEPF outperforms MAPPO across all six radar-chart dimensions.
  - Figure 4(a) MAPPO and Figure 4(b) V-GEPF radar charts are presented side by side; the authors state V-GEPF is superior in all six style dimensions. The supplied page text does not provide per-dimension numeric values for each condition, so the magnitude of superiority per dimension cannot be verified from text alone. · p006\_b063, p006\_b064, p006\_b065, p006\_b066

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 4 contains two radar charts (MAPPO, V-GEPF) with six dimensions, but exact per-condition values are not extractable from supplied text.
  - The radar chart image is supplied but per-axis values for MAPPO and V-GEPF are not legible from the extracted text; only axis tick labels appear, not condition-specific plotted values.

### 추가 확인이 필요한 사항

- Figure 4의 각 축(총 패스, 골, 패스 성공률, 총 슈팅, 총 점유, 슈팅 성공률)에 대한 MAPPO와 V-GEPF의 조건별 수치값이 텍스트에서 추출되지 않음. 이미지 확대 필요.

## E004

**적응적 기술 선택 모듈의 필요성을 검증하기 위해 V-GEPF와 고정 VLM 기반 잠재 함수(공격/수비/드리블/형성 지시어 각각)를 레이더 차트로 비교한다.**

**비교 설계** · V-GEPF(적응적) vs 고정 잠재 함수(공격/수비/드리블/형성)

**평가 절차** · V-GEPF와 각 고정 지시어 잠재 함수를 동일한 설정으로 학습 후 Figure 7 레이더 차트로 스타일 성향 비교. Appendix B.2의 상세 지시어 사용.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · V-GEPF(적응적 기술 선택), 고정 잠재 함수(공격), 고정 잠재 함수(수비), 고정 잠재 함수(드리블), 고정 잠재 함수(형성)

### 핵심 결과

고정 VLM 기반 잠재 함수는 해당 지시어에 강한 스타일 편향을 보인다(공격: 슈팅/슈팅 성공률 높음; 드리블: 패스 수/패스 성공률 높음). V-GEPF(적응적 기술 선택)는 훈련 단계에 따라 적합한 잠재 함수를 선택하여 더 균형 잡힌 정책 스타일을 보이며, 이는 적응적 기술 선택 모듈의 필요성을 지지한다. 단, 정량적 수치는 제공되지 않음.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **학습 환경 / 시나리오** · GRF 11대11 (shared) · p006\_b094, p007\_b146
- **잠재 함수 풀 유형** · Macro level, Micro level state-based, Micro level agent-based, Micro level goal-based (shared) · p014\_b004
- **고정 잠재 함수 지시어** · 공격(offence) favoring instruction (공격) · p014\_b004, p007\_b146
- **고정 잠재 함수 지시어** · 수비(defend) favoring instruction (수비) · p014\_b004, p007\_b146
- **고정 잠재 함수 지시어** · 드리블(dribble) favoring instruction (드리블) · p014\_b004, p007\_b146
- **고정 잠재 함수 지시어** · 형성(formation) favoring instruction (형성) · p014\_b004, p007\_b146
- **기술 선택 모듈** · vLLM에 의한 적응적 VLM 기반 잠재 함수 선택 (V-GEPF(적응적)) · p006\_b089, p006\_b091, p007\_b148
- **기대 위협(xT) 잠재 함수 사용 여부** · 비교 대상 MAPPO-xT에 사용, V-GEPF 실험에는 미사용 (shared) · p006\_b042
- **VLM 인스턴스 수** · 모든 잠재 함수에 동일 VLM 사용, 프롬프트만 전환 (shared) · p014\_b005
- **평가 시각화 도구** · 레이더 차트(Figure 7) (shared) · p006\_b094, p007\_b146
- **비교 목적** · 적응적 기술 선택 모듈 필요성 검증 (shared) · p006\_b094, p007\_b148
- **상세 지시어 출처** · Appendix B.2 (shared) · p014\_b004

</details>

### 이 실험이 뒷받침하는 주장

- **적응적 기술 선택 모듈의 필요성을 검증하기 위해 V-GEPF와 고정 VLM 기반 잠재 함수를 레이더 차트로 비교한다.**
  - 고정 잠재 함수는 해당 지시어에 강한 스타일 편향을 보이고, V-GEPF는 더 균형 잡힌 스타일을 보인다. 공격 지시어는 슈팅/슈팅 성공률이 높고, 드리블 지시어는 패스 수/패스 성공률이 높다. V-GEPF는 적응적 선택으로 더 균형 잡힌 정책 스타일을 보인다.
  - 섹션 5.4에서 명시된 실험 목적과 일치하며, Figure 7의 네 고정 잠재 함수 레이더 차트가 직접적인 결과 증거이다. · p006\_b094, p007\_b146, p007\_b148

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 공격/수비/드리블/형성 네 고정 잠재 함수 레이더 차트가 Figure 7에 제시되지만, 각 축별 수치 결과는 명시되지 않음.
  - Figure 7 레이더 차트의 실제 데이터 포인트(각 조건별 수치)는 텍스트나 이미지에서 정확히 판독할 수 없으며, 축 눈금 라벨만 반복적으로 추출된다.
- **해석 범위** · 섹션 5.4 본문에서 'As shown in Figure 4(b)'라고 언급되지만 Figure 4는 MAPPO vs V-GEPF 비교이며, 적응 모듈 결과는 Figure 7에 해당함.
  - 본문은 V-GEPF와 Figure 4(b)를 혼동하여 인용할 가능성이 있으며, 적응 모듈 결과의 정량적 비교 수치는 제공되지 않아 인과적 우월성을 수치로 입증하기 어렵다.
- **미확인 사항** · 각 고정 잠재 함수 조건별 레이더 차트 데이터 포인트 수치가 누락됨.
  - 고정 잠재 함수별 구체적 수치(공격/수비/드리블/형성 각각의 Total Passes, Pass Success Rate, Goal, Shot Success Rate, Total Shots, Total Possession 값)가 제공되지 않아 정량적 비교가 불가능함.

### 추가 확인이 필요한 사항

- Figure 7 레이더 차트 각 조건별 6개 지표의 정확한 수치 데이터 포인트
- 섹션 5.4 본문의 'Figure 4(b)' 인용이 Figure 7의 오기인지 여부
- 고정 잠재 함수별 구체적 수치(Total Passes, Pass Success Rate, Goal, Shot Success Rate, Total Shots, Total Possession)

## E005

**GRF 11대11 hard 시나리오에서 보상 계수 ρ의 값(1, 0.5, 0.1)에 따른 평균 승률 곡선을 분석한다.**

**비교 설계** · ρ=1 vs ρ=0.5 vs ρ=0.1

**평가 절차** · V-GEPF를 ρ 값별로 학습, Figure 11에 평균 승률 곡선 보고. ρ=1은 잠재 함수 보상이 과도하게 지배적, ρ=0.1은 지도 능력 약화, 최종 선택 ρ=0.5.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · GRF 11vs11 hard 시나리오, V-GEPF 알고리즘, 보상 계수 ρ ∈ \{1, 0.5, 0.1\}

### 핵심 결과

GRF 11vs11 hard에서 ρ=1은 잠재 함수 보상 과잉 지배로 승률이 낮게 유지(약 10% 이하), ρ=0.1은 지도 능력 약화로 ρ=0.5보다 최종 승률이 낮으며, ρ=0.5가 가장 높은 평균 승률 곡선을 보여 V-GEPF 최종 설정값으로 채택됨.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **네트워크 아키텍처** · MLP (shared) · p017\_b000, p017\_b001, p017\_b002, p017\_b003, p017\_b004, p017\_b005
- **Actor Network 은닉층 차원** · \[256, 128, 64\] (shared) · p017\_b001, p017\_b002
- **Actor 활성화 함수** · ReLU (shared) · p017\_b001, p017\_b002
- **Actor 옵티마이저** · Adam (shared) · p017\_b001, p017\_b002
- **Actor 학습률** · 5e-4 (shared) · p017\_b001, p017\_b002
- **Critic Network 은닉층 차원** · \[256, 128, 64\] (shared) · p017\_b003
- **Critic 활성화 함수** · ReLU (shared) · p017\_b003
- **Critic 옵티마이저** · Adam (shared) · p017\_b003
- **Critic 학습률** · 5e-4 (shared) · p017\_b003
- **Rollout length** · 3001 (shared) · p017\_b004
- **Number of workers** · 32 (shared) · p017\_b005
- **Batch size** · 32 (shared) · p017\_b005
- **할인 인자** · 0.995 (shared) · p017\_b005
- **PPO epoch** · 10 (shared) · p017\_b005
- **GAE lambda** · 0.95 (shared) · p017\_b005
- **PPO clip** · 0.2 (shared) · p017\_b005
- **보상 계수 ρ** · 1 (ρ=1) · p017\_b024, image:page\_018
- **보상 계수 ρ** · 0.5 (ρ=0.5) · p017\_b024, image:page\_018
- **보상 계수 ρ** · 0.1 (ρ=0.1) · p017\_b024, image:page\_018
- **평가 시나리오** · GRF 11vs11 hard (shared) · p017\_b024
- **평가 지표** · 평균 승률 % (shared) · p017\_b024
- **학습 단계(x축) 범위** · 0 \~ 20 Million Steps (shared) · image:page\_018
- **골 보상 값** · 1 (shared) · p017\_b024
- **잠재 함수 보상 특성** · dense (shared) · p017\_b024
- **ρ 탐색 후보 값** · \[1, 0.5, 0.1\] (shared) · p017\_b024

</details>

### 이 실험이 뒷받침하는 주장

- **ρ=1일 때 잠재 함수 보상이 과도하게 지배적이 되어 골 보상 영향력이 약화되고 승률이 낮아진다.**
  - ρ=1은 최종 승률이 가장 낮음.
  - Figure 11의 ρ=1 곡선은 전체 학습 동안 평균 승률이 약 10% 이하로 낮게 유지되며, ρ=0.5 및 ρ=0.1보다 현저히 낮다. 이는 주장과 일치한다. · p017\_b024, image:page\_018
- **ρ=0.1은 잠재 함수의 정책 지도 능력이 약화되어 최종 승률이 ρ=0.5보다 낮다.**
  - ρ=0.1은 ρ=0.5보다 최종 승률이 낮음.
  - Figure 11에서 ρ=0.1 곡선은 학습 중후반에 ρ=0.5보다 낮은 승률을 보이며, 본문도 ρ=0.1의 최종 승률이 ρ=0.5보다 낮다고 명시한다. 이는 주장과 일치한다. · p017\_b024, image:page\_018
- **V-GEPF의 최종 선택 값은 ρ=0.5이다.**
  - ρ=0.5가 선택된 값임.
  - 본문에서 ρ=0.5를 선택했다고 명시하고, Table 1에서도 V-GEPF 전용 보상 계수 ρ=0.5로 기록되어 있다. 이는 실험 결과와 일치한다. · p017\_b024, p017\_b005

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 11에 평균 승률 곡선만 시각화되어 있고 수치 표가 없음.
  - Figure 11은 곡선 이미지만 제공하고 구체적인 수치(최종 승률, 표준편차, 시드 수 등)는 텍스트나 표로 보고되지 않아 정밀한 비교가 어렵다.
- **해석 범위** · ρ 값 비교 범위가 11vs11 hard 단일 시나리오에 한정됨.
  - ρ 탐색은 GRF 11vs11 hard 시나리오에서만 수행되었으며, 다른 시나리오나 다른 알고리즘(MAPPO 등)으로의 일반화 여부는 본 실험에서 다루지 않음.

### 추가 확인이 필요한 사항

- Figure 11의 각 ρ 값별 최종 승률 정확한 수치
- 학습 곡선의 표준편차 또는 신뢰구간
- 사용된 랜덤 시드 수
- 각 ρ 값별 학습 반복 횟수

## E006

**아카데미 카운터어택 easy/hard 시나리오에서 V-GEPF와 MAPPO의 평균 승률 곡선을 비교한다(추가 실험).**

**비교 설계** · V-GEPF vs MAPPO

**평가 절차** · 워커 80, 롤아웃 길이 400, 200 에포크(총 640만 탐색 스텝), 보상 계수 ρ=1, 동일 랜덤 시드. 11대11 설정과 다른 독립 프로토콜.

**실험 조건** · V-GEPF vs MAPPO; GRF academy counterattack easy / hard; 4 RL 제어 선수 + 7 스크립트 제어 선수; 워커 80, 롤아웃 길이 400, 200 에포크, 총 640만 탐색 스텝, 보상 계수 ρ=1, 동일 랜덤 시드.

### 핵심 결과

아카데미 카운터어택 easy와 hard 모두에서 V-GEPF의 평균 승률 곡선이 MAPPO를 일관되게 상회하며, hard 시나리오에서 V-GEPF over MAPPO 개선 폭이 easy보다 더 큼(본문 주장). Figure 12a(easy)와 12b(hard) 곡선도 같은 질적 패턴을 보이나 exact 수치는 라벨 부재로 확인 불가.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **시나리오** · academy counterattack (easy, hard) (shared) · p018\_b011
- **RL 제어 선수 수** · 4 (총 11명 중) 명 (shared) · p018\_b011
- **빌트인 스크립트 제어 선수 수** · 7 명 (shared) · p018\_b011
- **rollout workers** · 80 (shared) · p018\_b012
- **rollout length** · 400 (shared) · p018\_b012
- **train epochs** · 200 (shared) · p018\_b012
- **총 탐색 스텝** · 6.4 million steps (shared) · p018\_b012
- **보상 계수 ρ** · 1 (shared) · p018\_b012
- **랜덤 시드** · 모든 곡선에 동일 시드 사용(값 미제공) (shared) · p018\_b012
- **비교 알고리즘** · V-GEPF vs MAPPO (shared) · p018\_b013, p018\_b035, p018\_b036
- **평가 지표** · Average Win Rate % (shared) · p018\_b029, p018\_b030, p018\_b033, p018\_b034
- **x축 범위** · 0 \~ 6 Steps (Million) (shared) · p018\_b033, p018\_b034
- **서브시나리오** · easy (academy counterattack easy) · p018\_b035
- **서브시나리오** · hard (academy counterattack hard) · p018\_b036

</details>

### 이 실험이 뒷받침하는 주장

- **아카데미 카운터어택 easy/hard에서 V-GEPF가 MAPPO보다 일관되게 높은 승률을 기록하며, hard에서 개선 폭이 easy보다 더 크다**
  - V-GEPF가 두 시나리오 모두 MAPPO보다 높은 평균 승률 곡선을 보임. hard에서 격차가 더 큼.
  - 본문 주장과 Figure 12 곡선이 일치하며, 수치적 차이는 그래프 라벨 없이 exact 값 추정이 불가능하므로 질적 패턴만 지지함. · p018\_b013, p018\_b035, p018\_b036

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Figure 12a/b에 축 눈금은 있으나 데이터 포인트 라벨이나 수치 표기가 없음.
  - 최종 승률 수치, 신뢰구간, 유의성 검정, 곡선 교차 지점 등이 논문에서 수치로 보고되지 않아 정량적 비교는 불가능함.
- **해석 범위** · 본문에서 '다른 독립 프로토콜'로 명시됨.
  - 아카데미 카운터어택은 11\_vs\_11 전면 시나리오와 다른 독립 프로토콜(4명 제어, 짧은 롤아웃, ρ=1)이므로 11\_vs\_11 결과와 직접 동등 비교 불가.
- **미확인 사항** · 본문은 '일관되게 더 높음', 'hard에서 더 유의미함'만 서술함.
  - 각 시나리오별 최종 평균 승률 값과 V-GEPF/MAPPO 간 절대 격차는 제공된 텍스트/이미지에서 확인할 수 없음.
- **보고상 확인 사항** · 'all curves were generated using the same random seed'만 기록됨.
  - 동일 시드 사용은 언급되었으나 시드 값 자체는 명시되지 않아 정확한 재현이 제한됨.

### 추가 확인이 필요한 사항

- easy/hard 각각의 최종 평균 승률 수치
- V-GEPF와 MAPPO 간 절대 승률 격차
- 신뢰구간 또는 유의성 검정 결과
- 동일 랜덤 시드의 구체적 값
- 곡선 교차 지점 또는 수렴 시점의 exact 스텝 수

## E007

**V-GEPF의 잠재 함수 값이 학습 중 어떻게 변화하는지 단일 런으로 분석한다(잠재 함수 분석).**

**비교 설계** · 단일 V-GEPF 런의 잠재 함수 곡선(시간 경과)

**평가 절차** · V-GEPF 한 런을 선택해 에포크당 평균 잠재 함수 값을 기록. 기술 선택 후 첫 에포크로 평균과 표준편차 계산 후 정규화(시작점 0). Figure 5에 6개 잠재 함수 순차 선택 곡선.

**추가 확인 한도 도달** · 현재까지의 분석입니다.

**실험 조건** · V-GEPF 단일 런 (GRF 11대11)

### 핵심 결과

선택된 V-GEPF 한 런에서 에포크당 평균 잠재 함수를 기록하고, 각 스킬 선택 후 첫 에포크의 평균과 표준편차로 정규화해 시작점을 0으로 맞췄다. Figure 5에 따르면 6개 잠재 함수(Attack, Defend, Dribble, Attack, Formation, Dribble)가 순차 선택되며 모두 상승 추세를 보여, VLM이 서로 다른 명령어 하에서 정책 학습을 안내하고 vLLM이 현재 정책의 결점을 보완하기 위해 스킬을 유연하게 적응시킨다고 저자들은 해석한다.

<details>
<summary>논문에 명시된 재현 설정</summary>

- **선택된 런 수** · 1 회 (V-GEPF 단일 런) · p006\_b088
- **기록 단위** · 에포크당 평균 잠재 함수 값 에포크 (V-GEPF 단일 런) · p006\_b088
- **정규화 기준** · 각 스킬 선택 후 첫 에포크의 평균과 표준편차로 정규화, 시작점은 항상 0 (V-GEPF 단일 런) · p006\_b088
- **스킬 선택 주체** · vLLM이 재생된 비디오에 따라 순차 선택 (V-GEPF 단일 런) · p006\_b088, p006\_b091
- **선택된 잠재 함수(스킬) 순서** · Attack, Defend, Dribble, Attack, Formation, Dribble (V-GEPF 단일 런) · p006\_b090, p006\_b091
- **평가 환경** · GRF 11 vs 11 (V-GEPF 단일 런) · p006\_b088
- **훈련 단계 범위** · 0\~24(그림 x축) Million Steps (V-GEPF 단일 런) · p006\_b091

</details>

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 텍스트는 각 잠재 함수가 상승 추세를 보인다고만 서술하며, 구체적인 수치나 통계적 유의성은 제공하지 않는다.
  - Figure 5는 6개 잠재 함수 곡선의 시각적 추세만 보여주고, 에포크별 평균/표준편차 수치나 정규화 후 실제 값은 텍스트에 보고되지 않아 정량적 결과를 추출할 수 없다.

### 추가 확인이 필요한 사항

- Figure 5의 실제 y축 수치 범위와 각 구간별 평균/표준편차 값
- 잠재 함수 분석이 11 vs 11 easy와 hard 중 어느 태스크에서 수행되었는지 명시적 언급 부재

## 논문 분석 범위와 한계

- 본문 텍스트에 승률의 구체적 수치나 표준편차/신뢰구간이 명시되지 않아 정량적 결과 값은 추출할 수 없으며, Figure 3/11/12의 곡선만 존재함. Figure 4/7 레이더 차트의 실제 수치 라벨은 텍스트에서 판독 불가하므로 이미지 페이지만 연결함. 부록 A.2의 정책 불변성 증명은 수학적 증명으로 실험이 아님. 부록 C.3의 xT 값 표는 사전 계산된 정적 표로 독립적 실행 비교가 아님.

---

이 보고서는 Agent가 PDF에서 추출한 분석입니다. 완료 상태는 처리 진행도를 뜻합니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
