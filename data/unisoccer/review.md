# Towards Universal Soccer Video Understanding

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Towards Universal Soccer Video Understanding. 축구 이벤트·해설·파울 인식

[arXiv:2412.01820v3, 20쪽](https://arxiv.org/pdf/2412.01820v3)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

## 원문 검토

SoccerReplay-1988과 MatchVision을 소개하고 이벤트 분류·해설 생성·멀티뷰 파울 인식을 평가한다. Table 2 한 장에 이벤트 분류와 해설 생성이 함께 있어 **표 하나에 평가 두 가지가 들어가는 경우**를 확인할 수 있다. 파울 인식에서 Mean과 Max 집계의 우열은 지표에 따라 달라진다. 해설 생성 ablation은 두 모듈을 함께 학습했을 때 ROUGE-L이 높아져도 CIDEr가 최고는 아니라는 대조를 제공한다. [원문 §5와 Tables 2–5](https://arxiv.org/pdf/2412.01820v3#page=5)
