# Player-aware EPV

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Player-aware EPV: Separating Skill From Tactical Context in Possession Value. 선수 의사결정과 전술 맥락

[Hudl 공개 원문, 24쪽](https://static.hudl.com/craft/performance-insights-research-stage/2026/Player-aware-EPV-Separating-Skill-from-Tactical-Context-in-Possession-Value-Lee-Hong-Cho-Jeong-Prifti-Bauer-Ko.pdf?v=1795099008)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

## 원문 검토

30개 Serie A 경기에서 EPV 예측 아키텍처를 비교하고, 선수의 행동 선택 성향 신뢰도와 held-out 경기의 패스 수신자 선택 가치를 검증한다. 제안 모델은 non-shot EPV 상관에서 최고지만 action NLL은 20개 tabular feature를 쓴 attention encoder가 더 낮다. 팀·역할 통제 뒤의 패스 선택 가치 검증은 신뢰구간이 0을 포함한다. 경기 단위 fold·bootstrap과 모델별 하이퍼파라미터도 분명해 설정 적용 범위 채점에 활용할 수 있다. [Hudl 원문 §2.3–3.3](https://static.hudl.com/craft/performance-insights-research-stage/2026/Player-aware-EPV-Separating-Skill-from-Tactical-Context-in-Possession-Value-Lee-Hong-Cho-Jeong-Prifti-Bauer-Ko.pdf?v=1795099008#page=4)
