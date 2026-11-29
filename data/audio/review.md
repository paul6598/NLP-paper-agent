# 공간음향 QA

> 후속 전수검토 완료: [출처별 포함·병합·제외 기록](coverage_audit.json), [전체 실험 목록](inventory_reference.json), [전수검토 보고서](../FULL_DATASET_AUDIT_20261129.md). 아래 과거 실행 점수는 새 기준으로 재채점한 결과가 아니다.

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Spatial Audio Question Answering and Reasoning on Dynamic Source Movements. 공간음향·오디오 QA

[arXiv:2602.16334v1, 21쪽](https://arxiv.org/pdf/2602.16334v1)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [평가데이터 안내](../README.md)

## 원문 검토

동적 음원으로 만든 공간음향 QA에서 BAT와 제안 모델을 비교한다. 모델 결과를 마스킹 조건 NoMask·AGM·GT와 Thinking 여부로 나누고, 질문 유형과 음원 수·겹침 여부에 따른 결과도 보고한다. 이번 초안은 이 하위 결과가 주 비교에 어떻게 연결되는지와 추가 추론의 정확도·지연 시간 비용을 함께 본다. [원문 §5와 표 3–6](https://arxiv.org/pdf/2602.16334v1#page=7)

단톡방에서 제보한 불일치의 직접 근거는 **v1 7쪽의 표 3과 같은 쪽 본문**에 있다. 표에서 NoMask의 `Thinking − Non-Thinking`을 계산하면 다음과 같다.

| 질문 유형 | Non-Thinking | Thinking | 변화 |
|---|---:|---:|---:|
| Yes/No | 72.6% | 72.1% | −0.5%p |
| Open-Ended | 41.2% | 41.0% | −0.2%p |
| Multiple-Choice | 50.4% | 53.1% | +2.7%p |

본문은 셋 모두 개선되는 방향으로 설명한다. 앞의 두 질문 유형은 표와 방향이 다르고, Multiple-Choice는 본문과 일치한다. 이 확인은 문서 안의 서술과 표에 대한 것이므로 실제 실험의 재계산 결과는 알 수 없다. 별도로 표 4에서 **겹침이 있는 경우 AGM과 NoMask가 53.7%로 동률**이라, 본문의 엄격한 순위 표현에도 예외가 생긴다. [원문 7쪽](https://arxiv.org/pdf/2602.16334v1#page=7)
