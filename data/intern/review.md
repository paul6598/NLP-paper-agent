# InternVideo2

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

InternVideo2: Scaling Foundation Models for Multimodal Video Understanding. 범용 영상·오디오 이해

[arXiv:2403.15377v4, 27쪽](https://arxiv.org/pdf/2403.15377v4)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

## 원문 검토

행동 인식·시간적 행동 검출·인스턴스 분할·영상 및 오디오 검색·영상 QA 등을 서로 다른 데이터셋과 프로토콜에서 평가한다. 하나의 행동 인식 과제에서도 전체 파인튜닝, probing, zero-shot을 구별해야 한다. Table 2에서 6B 입력을 8→16프레임으로 늘리면 K400은 상승하고 Something-Something V2는 약간 하락한다. Table 14에서는 EgoSchema에 Gemini 1.5 Pro가 더 높다는 예외가 있다. [원문 §§5.1–5.3](https://arxiv.org/pdf/2403.15377v4#page=6)
