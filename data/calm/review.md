# CALM 평가 파일럿

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

CALM: Conditional Adversarial Latent Models for Directable Virtual Characters

§7–8의 모션 데이터와 학습 설정, CALM 대 ASE 사전학습 비교, 방향 제어 및 추가 학습 없는 downstream 과제와 부록 Table 3의 ablation을 다룬다. 78% 대 35%는 모델당 기준 모션 40개와 기준 모션당 생성 결과 3개를 이용한 사람 평가의 controllability다.

[arXiv:2305.02195v1, PDF 15쪽](https://arxiv.org/pdf/2305.02195v1)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [실행과 채점 기준](../README.md#실행과-채점)

## 결과

목록 7개와 분석 7개를 생성했다. 부록 D에서 사람 평가의 방법을 읽은 E005가 본문 6쪽의 Table 1을 찾는 검색을 한 번 사용했다. E001에서도 같은 78%·35%를 이미 반환했으므로, 추가 탐색은 이 항목의 근거를 회복하는 데 도움이 되었으며 중복 항목에서 발생한 비용이기도 하다. 총 9회 호출했다. [CALM 보고서](../../runs/calm_evaluation/inspection.md) · [검색을 사용한 E005](../../runs/calm_evaluation/experiments/E005.json)

| 문항 | 판정 | 보고서 대조 |
|---|---|---|
| CALM-01 | 부분 | E001과 E003은 사전학습 비교와 ablation을 찾았다. E002는 학습된 Heading과 추가 학습 없는 Location·Strike를 한 비교 항목에 합쳤다. E005로 사람 평가도 다시 뽑았다. |
| CALM-02 | 충족 | E001은 CALM 78%, ASE 35%를 사람 평가 기반 controllability로 구별했다. |
| CALM-03 | 충족 | E003은 78%·62%·61%와 각 제거 조건을 대응시키고, regularization만 제거한 효과는 분리하기 어렵다고 해석했다. |
| CALM-04 | 충족 | E001과 E005는 모델별 기준 모션 40개와 기준마다 3회 생성을 기록했다. |
| CALM-05 | 충족 | E001은 160개, 30분 이상, 겹치는 2초 부분 시퀀스를 기록했다. |
| CALM-06 | 충족 | E001과 E002는 저수준 30 Hz·고수준 6 Hz, 4,096개 환경과 단일 A100을 기록했다. |
