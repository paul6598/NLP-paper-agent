# V-GEPF 멀티에이전트 RL

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Vision-Based Generic Potential Function for Policy Alignment in Multi-Agent Reinforcement Learning. 축구 시뮬레이터의 멀티에이전트 RL

[arXiv:2502.13430v1, 18쪽](https://arxiv.org/pdf/2502.13430v1) · [단톡방의 AAAI 게재본](https://doi.org/10.1609/aaai.v39i18.34123)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

## 원문 검토

Google Research Football 11v11의 easy·hard에서 V-GEPF의 승률을 MAPPO 계열 등과 비교하고, 보상 잠재함수와 적응적 스킬 선택의 영향을 살핀다. Easy에서 일부 기준선의 수렴이 빠른 점과 V-GEPF의 더 높은 최종 승률을 나눠 읽을 수 있다. 재현 설정은 본문 5쪽의 스킬 선택·학습 예산과 부록 17쪽 Table 1에서 따로 확인해야 한다. 본문 worker별 3,000 steps와 표의 rollout length 3001은 서로 다른 명칭 그대로 기록한다. [원문 §5.1–5.4](https://arxiv.org/pdf/2502.13430v1#page=5) · [부록 Table 1](https://arxiv.org/pdf/2502.13430v1#page=17)
