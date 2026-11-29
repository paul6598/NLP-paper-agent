# Domain Adaptation of VLM for Soccer Video Understanding

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Domain Adaptation of VLM for Soccer Video Understanding. 영상 VLM 도메인 적응

[논문 arXiv:2505.13860v2, 21쪽](https://arxiv.org/pdf/2505.13860v2)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

같은 제목의 MIT 학위논문은 표 위치가 다르다. 문항의 근거 페이지는 arXiv v2 기준이다. [MIT 학위논문 기록](https://dspace.mit.edu/entities/publication/3e260a94-b32c-4e70-bafc-7fbfa4a6ac2a)

## 원문 검토

LLaVA-NeXT-Video 계열 모델을 축구 데이터에 적응시키고 Caption Generation, VQA, Action Classification을 평가한다. Captioning 3K 모델은 SoccerNet의 정확성 점수가 올라가면서 WyScout와 전체 평균이 하락한다. VQA ablation에서도 Concept Alignment 단독 점수는 base보다 낮지만 Concept Alignment 뒤에 Instruction Tuning을 적용한 조합은 최고다. 상대 점수의 계산과 어느 부분을 동결했는지까지 평가하기에 적합하다. [원문 §4–5, Tables 1–3](https://arxiv.org/pdf/2505.13860v2#page=4)
