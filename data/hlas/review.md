# HLAS 평가 파일럿

> 2026-11-29 평가 기준 갱신. 아래 과거 문항 수·채점표는 [v1 원본](archive/evaluation_v1.jsonl)에 대한 기록이다. 현재는 [전체 실험 목록](inventory_reference.json), [결과·연결·설정 기준](evaluation_draft.jsonl), [평가 규약](../EVALUATION_PROTOCOL.md)을 사용한다. 새 기준으로 기존 점수를 대체하지 않는다.

Trajectory Planning with Deep Reinforcement Learning in High-Level Action Spaces

§V.C–D의 장거리 궤적 생성, PPO 변형 비교, 고정 장애물 회피를 다룬다. Table I의 방법별 학습값과 Table II의 1,000회 사후 평가 조건을 연결한다. 고정 장애물 회피는 초기조건 100개에서 평가했고, 장애물 배치와 목표는 준정적이었다.

[arXiv:2110.00044v2, PDF 16쪽](https://arxiv.org/pdf/2110.00044v2)

[현재 결과·연결·설정 평가 기준](evaluation_draft.jsonl) · [실행과 채점 기준](../README.md#실행과-채점)

## 결과

목록 모델은 장거리 명목 조건의 수치 최적화 비교, PPO 변형 비교, 장애물 회피를 세 항목으로 찾았다. 기본 실행과 같은 설정의 재시도에서도 장애물 회피 분석은 길이 한도에서 끝났다. 처음 실패한 두 응답에서 여러 보고 누락 지적을 작성하던 중 최대 6,500토큰에 도달해 JSON이 닫히지 않았다. [기본 실행](../../runs/hlas_evaluation/inspection.md) · [같은 설정 재시도](../../runs/hlas_evaluation_retry/inspection.md)

장애물 회피 E003에만 임시로 `findings` 최대 3개, `unresolved` 최대 2개를 적용하자 분석을 완료했다. 모델·입력 PDF·나머지 실험의 응답은 동일하다. 이 조정은 HLAS 복구 실행에만 적용했고 프로젝트 소스의 기본 프롬프트와 코드는 유지했다. 전체 호출은 기본 4회, 같은 설정 재시도 2회, E003 복구 1회다. [복구 보고서](../../runs/hlas_evaluation_compact/inspection.md) · [E003 실제 요청과 응답](../../runs/hlas_evaluation_compact/stages/E003_step_0.json)

| 문항 | 기본 첫 실행 | 같은 설정 재시도 | E003 복구 후 | 마지막 보고서 대조 |
|---|---|---|---|---|
| HLAS-01 | 충족 | 충족 | 충족 | 목록에서 세 비교를 식별했다. E002에 Fig. 8과 Table II를 연결했다. |
| HLAS-02 | 부분 | 충족 | 충족 | E002에서 고정 지속시간 955/1,000건, HLAS-Output 및 HLAS-Control 각각 0/1,000건을 확인했다. |
| HLAS-03 | 미충족 | 미충족 | 충족 | E003에서 고정 배치의 초기조건 100개 모두 도달·비충돌이라고 보고하고 동적 배치로 일반화하는 데 한계가 있다고 설명했다. |
| HLAS-04 | 미충족 | 충족 | 충족 | E002에서 HLAS-Output의 4,096·128과 기준선의 8,192·256을 올바르게 구별했다. |
| HLAS-05 | 부분 | 충족 | 충족 | E002에서 다섯 변형을 초기조건 1,000개 및 명목값 주변 ±0.5×Δx의 평가 범위와 연결했다. |
| HLAS-06 | 미충족 | 미충족 | 미충족 | 본문 12쪽은 최근 100개의 비할인 return 이동평균 최고 갱신 때 저장한다고 적었다. E002가 이 페이지를 받았지만 체크포인트 기준을 반환하지 않았다. |

채점표 외 원문 대조에서 HLAS E001은 Table II 전체를 1,000회 평균으로 표현했다. 실제로 **위도와 terminal miss distance는 명목 초기조건**, 에피소드 반환은 평균, terminal miss 건수는 1,000회 기준이다. E002는 표의 열별 적용 범위를 구별했다. [HLAS PDF 13쪽의 Table II](https://arxiv.org/pdf/2110.00044v2#page=13)
