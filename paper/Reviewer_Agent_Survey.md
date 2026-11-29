# 논문 리뷰어 Agent 선행연구 조사

조사일: 2026-11-19. 사용자의 ‘리뷰어 에이전트 연구가 있었는지’ 요청에 따른 조사다. 학회 사실은 공식 proceedings로 확인한 경우에만 표기한다. arXiv 확인본이라는 표현은 해당 논문이 다른 곳에 게재되지 않았다는 뜻이 아니다. 아래는 공식 초록과 일부 방법·평가 절을 확인한 탐색 결과이며 모든 논문을 정독·재현한 결과가 아니다.

## 1. 리뷰 피드백 생성 시스템

### MARG: Multi-Agent Review Generation for Scientific Papers (2024, arXiv 확인본)

- [원문 v1](https://arxiv.org/html/2401.04259v1), [arXiv](https://arxiv.org/abs/2401.04259), [저자 코드](https://github.com/allenai/marg-reviewer).
- 여러 LLM 인스턴스에 논문 텍스트를 나눠 주고 소통하게 하며 experiments/clarity/impact 관점별 피드백을 생성한다.
- 방법 자체를 제안하는 연구로, 리뷰 벤치마크만 제시하는 논문이 아니다.
- 평가: 사람 리뷰와의 내용 겹침을 보는 자동 평가와, 생성 코멘트의 구체성·도움 정도 등을 판단하는 사용자 연구.
- 해석 주의: 구체적이고 도움이 된다고 평가되는 코멘트가 과학적으로 모두 정확하다는 뜻은 아니다. 버전·자료에 따라 수치가 달라 최종 재현 비교에서는 버전을 고정해야 한다.
- 우리와의 관계(해석): ‘실험 부분을 전문적으로 리뷰한다’는 방향 자체에도 이미 선행연구가 있다.

### Agent Reviewers: Domain-specific Multimodal Agents with Shared Memory for Paper Review (ICML 2025)

- [공식 PMLR](https://proceedings.mlr.press/v267/lu25p.html), [공식 PDF](https://raw.githubusercontent.com/mlresearch/v267/main/assets/lu25p/lu25p.pdf).
- 도메인별 reviewer, 시각 요소를 검토하는 multimodal reviewer, 역사적 논문 metadata를 저장하는 shared memory를 결합한다.
- 평가: ICLR 2024 논문을 사용해 기존 AI 리뷰 시스템과 비교하고 구성요소 ablation을 수행한다. 이번 조사에서 확인한 공식 초록 수준의 설명이며, 세부 지표·프로토콜은 PDF 정독 후 채택해야 한다.
- 우리와의 관계(해석): 단일 논문에 대한 표·figure를 포함한 리뷰 생성에 직접적으로 가까운 선행연구. 단순 VLM 추가를 독자적인 차별성으로 주장하기 어렵다.

### ReviewAgents: Bridging the Gap Between Human and AI-Generated Paper Reviews (2025, arXiv v1 확인본)

- [원문](https://arxiv.org/html/2503.08506v1), [arXiv](https://arxiv.org/abs/2503.08506).
- Review-CoT 데이터로 관련 논문 정보를 반영한 reviewer/area-chair 모델을 학습하고, 여러 역할과 단계로 리뷰·meta-review를 생성한다.
- 학습 데이터와 실제 생성 프레임워크, ReviewBench 평가를 함께 제공한다. ReviewBench라는 이름의 다른 연구와 혼동하지 않는다.
- 평가: 언어 다양성, 사람 리뷰와의 의미·감성 일치, Review Arena를 사용한다. Arena는 사람 리뷰를 참조로 GPT-4o가 두 생성 리뷰를 비교하며, 순서를 뒤집어 두 번 평가한다(§3.3.4, §5.1).
- 해석 주의: 사람 리뷰와 비슷한 내용/형식이라는 평가와 비평의 독립적 과학적 정확성은 다르다.
- 우리와의 관계(해석): LLM judge 평가 설계를 참고할 수 있다. 모델 학습·여러 reviewer 운영을 그대로 재현하는 것은 별도 비용이 필요하다.

### ProReviewer: From Passive Generation to Investigation: A Proactive Scientific Peer Review Agent (2026-06, arXiv v1 확인본)

- [원문](https://arxiv.org/html/2606.13349v1), [arXiv](https://arxiv.org/abs/2606.13349).
- claim/question/note를 저장하는 structured review log를 유지하며 다음에 읽을 절과 과거 판단 수정 여부를 선택한다. 최종 리뷰는 해당 로그 근거로 구성한다.
- 리뷰를 MDP로 정의하고 SFT와 GRPO로 탐색 전략을 학습한다. 단순한 고정 prompting pipeline과 구분한다.
- 데이터: 초기 제출본과 리뷰 버전을 맞춘 ICLR 2025/2026 corpus. 논문은 학습/검증 4,011편, 평가 1,000편을 보고한다(§4.1).
- 평가: 기술적 깊이·근거성에 대한 rubric LLM judge를 학습 신호로 포함하며, 본 평가의 자동 품질 평가와 사람 pairwise 평가도 보고한다. 세부 점수는 judge와 rubric에 종속되므로 보편적인 정확도로 해석하지 않는다.
- 우리와의 관계(해석): 현재의 조건부 재탐색·근거 로그와 매우 가까운 방법 방향. ‘필요한 곳을 더 읽는 리뷰어’만으로 새로운 태스크라 주장하기 어렵다. 지금 프로젝트의 무료 API prompting 구현과 이 논문의 SFT/RL 시스템은 구분해야 한다.

### PaperDoctor: Evidence-Grounded and Actionable Feedback for Scientific Papers in Progress (2026-09, arXiv v1 확인본)

- [공식 arXiv v1](https://arxiv.org/abs/2609.16995v1), [프로젝트](https://paperdoctor.github.io/), [저자 코드](https://github.com/QinghongLin/paperdoctor).
- 제출 전 원고에 대해 writing/layout/references/code/theory/prior work/experiments를 점검한다.
- 표면 점검 → 근거 유형별 검증 → 우선순위에 따른 재현 실행의 계층 구조이며, observation·evidence location·revision suggestion을 제공한다.
- 평가: 진행 중 원고의 저자 피드백과 여러 분야 manuscript에 대한 비교를 보고한다. 원고 진단의 수용성/근거성은 완벽한 논문 심사 능력을 의미하지 않는다.
- 버전 주의: 공식 arXiv v1 초록과 프로젝트 홈페이지의 평가 숫자/표본 설명이 동일하지 않아 이번 조사에서는 수치를 혼합하지 않았다.
- 우리와의 관계(해석): ‘근거를 붙여 실험 문제와 개선안을 제시한다’는 범용 방향과 직접 겹친다. 단순 리뷰어 전환만으로 신규성을 확보하지 못한다.

## 2. 리뷰 과정 시뮬레이션 — 목적이 다른 연구

### AgentReview: Exploring Peer Review Dynamics with LLM Agents (EMNLP 2024)

- [공식 ACL Anthology](https://aclanthology.org/2024.emnlp-main.70/), [프로젝트](https://agentreview.github.io/).
- reviewer/author/area chair 사이의 리뷰·rebuttal·토론·최종 의사결정 과정을 시뮬레이션해 편향과 심사 메커니즘을 분석한다.
- 단일 논문의 기술적 결함을 정확히 찾는 도구의 성능을 입증하는 목적과는 구별해야 한다.
- 따라서 이름이 비슷한 Agent Reviewers 및 ReviewAgents와 다른 연구다.

## 3. 조사에서 얻은 판단

다음은 위 원문을 바탕으로 한 프로젝트 판단이다.

- 리뷰어 Agent 연구는 이미 존재하며, 텍스트 리뷰·멀티모달 리뷰·동적 근거 탐색·근거와 수정 제안·재현 실행까지 폭넓게 다뤄졌다.
- CLAIM-BENCH만 볼 것이 아니라 실제 리뷰 생성 방법을 가까운 선행연구로 삼아야 한다.
- 현재 방향과 가장 먼저 대조할 연구는 Agent Reviewers(멀티모달), ProReviewer(동적 탐색·로그), PaperDoctor(근거 기반 진단)다.
- ‘리뷰어 Agent’라는 주제명 자체는 창의성 근거로 부족하다. 다만 선행연구를 참고한 구현 프로젝트와 새로운 태스크 제안은 다른 요구이므로 수업에서 요구하는 창의성의 범위를 혼동하지 않는다.
- 이번 탐색만으로 미개척 영역이나 우리만의 신규성을 확정하지 않는다. 우선 가까운 시스템의 입력·출력·실패·평가를 대조한 뒤 범위를 정해야 한다.

코드나 현재 Agent의 동작은 이 조사로 변경하지 않았다.
