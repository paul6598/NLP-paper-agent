# Soccer-CLIP

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Soccer-CLIP: Vision Language Model for Soccer Action Spotting. 축구 행동 탐지와 테니스 행동 분류

[IEEE Access 게재본, pp. 44354–44365](https://doi.org/10.1109/ACCESS.2025.3549293) · [확인한 게재본 PDF](https://www.researchgate.net/publication/389643658_Soccer-CLIP_Vision_Language_Model_for_Soccer_Action_Spotting/fulltext/6a55b2c35816bf0fc22bdec5/Soccer-CLIP-Vision-Language-Model-for-Soccer-Action-Spotting.pdf)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

문항은 웹에서 확인한 12쪽 IEEE Access 게재본 기준이다. 당시 로컬 실행 환경에서 PDF 다운로드가 제한됐으므로 실제 실행에는 팀원이 공유한 게재본 PDF를 사용하고 페이지를 대조한다.

## 원문 검토

SoccerNet-v2 action spotting의 t-AmAP, Tennis7 분류 정확도, 프롬프트 및 영상 증강 ablation을 보고한다. Soccer-CLIP과 COMEDIAN의 t-AmAP는 75.7%와 73.1%다. Tennis7의 93.8%는 별도 데이터셋과 지표에서 얻은 것으로, 본문에 적힌 연속 32프레임 RGB 입력을 함께 기록한다. 이 설정은 같은 절의 fully supervised sparse 30프레임 설명과 구별되는 평가 문항으로 만들었다. [IEEE 게재본](https://doi.org/10.1109/ACCESS.2025.3549293) · [게재본 §IV](https://www.researchgate.net/publication/389643658_Soccer-CLIP_Vision_Language_Model_for_Soccer_Action_Spotting/fulltext/6a55b2c35816bf0fc22bdec5/Soccer-CLIP-Vision-Language-Model-for-Soccer-Action-Spotting.pdf#page=7)
