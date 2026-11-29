# Pixels or Positions?

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Pixels or Positions? Benchmarking Modalities in Group Activity Recognition. 영상과 선수 추적 비교

[CVPRW 2026 게재본, 11쪽](https://openaccess.thecvf.com/content/CVPR2026W/CVsports/papers/Karki_Pixels_or_Positions_Benchmarking_Modalities_in_Group_Activity_Recognition_CVPRW_2026_paper.pdf)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

문항의 근거 페이지는 CVF PDF에서 첫 장부터 센 물리적 페이지 번호다.

## 원문 검토

SoccerNet-GAR에서 선수 추적 그래프와 RGB 영상 모델을 비교한다. 표 2의 balanced accuracy·macro F1·학습 비용은 같은 모달리티 비교의 결과다. 비디오 backbone, 그래프 층과 연결 방식, 시간 집계는 각각 변경하는 조건이 다르다. 추적 결과는 5시드 평균과 표준편차이고 영상 결과는 1회 실행이라 지표 차이와 반복 실행 범위를 함께 기록하는 데 적합하다. [CVF 게재본 §5](https://openaccess.thecvf.com/content/CVPR2026W/CVsports/papers/Karki_Pixels_or_Positions_Benchmarking_Modalities_in_Group_Activity_Recognition_CVPRW_2026_paper.pdf#page=5)
