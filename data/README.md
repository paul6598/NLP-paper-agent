# 논문별 평가데이터

2026-11-29에 PDF-only 평가를 위해 기존 AI/ML 10편의 실험 목록 75개와 세부 채점 조건 372개를 정리했다. 여기에 노동경제학 1편과 정량 문학사 1편을 별도 파일럿으로 추가했다. 두 편에는 비교 설계 7개와 세부 채점 조건 25개를 지정했다. 모든 주석은 사람 교차 검토 전 초안이다. AI/ML 목록 중 Soccer-CLIP은 실행 PDF 대조가 남아 있다.

[현재 평가 규약](EVALUATION_PROTOCOL.md) · [최신 전수검토 기록](FULL_DATASET_AUDIT_20261129.md) · [초기 목표 대조 기록](GOAL_AUDIT_20261129.md) · [구조 검증 결과](validation_report.json)

[논문 10편의 실험별 정답과 채점 기준](review_20261129/ANSWER_KEY.md) · [PDF 9편 실행 및 출력 평가](review_20261129/RUN_REPORT.md)

[무료 한도 충전 반영 후 재실행 결과](review_20261129/RESUME_REPORT.md)

[기존 평가 기준 397개 전수 검토와 319개로 개정한 기록](CRITERIA_AUDIT_20261130.md) · [개정 기준 재채점 결과](SCORECARD_RESULTS_20261130.md)

| 논문 | 전체 실험 목록 초안 | 결과·연결·설정 체크 | 원문/검토 기록 |
|---|---:|---:|---|
| Spatial Audio QA | [2](audio/inventory_reference.json) | [11개](audio/evaluation_draft.jsonl) | [검토 기록](audio/review.md) |
| V-GEPF | [4](marl/inventory_reference.json) | [14개](marl/evaluation_draft.jsonl) | [검토 기록](marl/review.md) |
| Domain Adaptation of VLM | [9](adapt/inventory_reference.json) | [29개](adapt/evaluation_draft.jsonl) | [검토 기록](adapt/review.md) |
| InternVideo2 | [22](intern/inventory_reference.json) | [69개](intern/evaluation_draft.jsonl) | [검토 기록](intern/review.md) |
| Universal Soccer | [5](unisoccer/inventory_reference.json) | [17개](unisoccer/evaluation_draft.jsonl) | [검토 기록](unisoccer/review.md) |
| Soccer-CLIP | [6](soccerclip/inventory_reference.json) | [19개](soccerclip/evaluation_draft.jsonl) | [검토 기록](soccerclip/review.md) · PDF 대조 대기 |
| Pixels or Positions | [5](pixels/inventory_reference.json) | [17개](pixels/evaluation_draft.jsonl) | [검토 기록](pixels/review.md) |
| Player-aware EPV | [11](epv/inventory_reference.json) | [35개](epv/evaluation_draft.jsonl) | [검토 기록](epv/review.md) |
| HLAS | [3](hlas/inventory_reference.json) | [13개](hlas/evaluation_draft.jsonl) | [검토 기록](hlas/review.md) |
| CALM | [8](calm/inventory_reference.json) | [26개](calm/evaluation_draft.jsonl) | [검토 기록](calm/review.md) |

실험 개수는 명시한 비교 설계 경계에 따른 초안이다. 특히 EPV의 한 문장으로 보고된 synthetic-policy test와 InternVideo2의 프로토콜별 분리는 교차 검토 때 확인한다.

## 파일 역할

각 논문 폴더에 다음 자료를 둔다.

- `metadata.json`은 PDF 판본 hash·입력 방식·검토 상태·개발/후보 구분을 기록한다.
- `inventory_reference.json`은 전체 실험 목록과 경계 규칙이다. `coverage_complete=false`면 채점할 수 없다. `coverage_complete=true`도 사람 승인이나 PDF 파일 연결 완료를 뜻하지 않는다.
- `coverage_audit.json`은 이번에 보완한 8편의 출처별 포함/병합/제외 이유, 문항 연결, 남은 검토 사항이다.
- `paper.pdf`에는 이번에 점검한 로컬 원문 7편을 보관한다. HLAS/CALM은 metadata의 기존 첨부 파일 경로를 사용한다. Soccer-CLIP은 파일 확보 대기다.
- `scorecard.json`은 최신 319개 기준을 사용하는 Judge 채점표다. 실험별 통과 조건·0점 조건·출처를 담는다.
- `evaluation_revised.jsonl`은 결과 설명 `analysis`, 논문 내 역할 `claim_link`, 재현 설정 `settings`의 현재 기준이다. 수정한 조건의 `revision.from`에 기존 ID를 남겼다. PDF에서 값을 확인할 수 없어 설정 점수가 적용되지 않는 사례는 `evaluation_exclusions.json`에 기록한다.
- `evaluation_draft.jsonl`과 `archive/scorecard_before_criteria_audit.json`은 기존 기준과 채점표다. [11월 29일 실행 결과](SCORECARD_RESULTS_20261129.md)의 점수와 대응한다.
- `archive/*_v2_before_full_audit.*`에는 이번 전수검토 직전의 8편 목록·메타데이터·문항도 보존했다.
- `archive/evaluation_v1.jsonl`에 이전 62문항을 보존한다. 과거 review.md의 충족/부분/미충족 표는 이 버전에 해당한다.
- HLAS/CALM의 `pilot_inventory_alignment.json`에는 기존 예측과 gold의 일대일 대응 및 FP/FN 이유가 있고 `pilot_inventory_metrics.json`에는 계산 결과가 있다.

## 실행과 채점

Agent에는 PDF만 넣는다. 한 번의 논문 출력으로 세 기능을 각각 평가한다. 전체 목록은 Precision/Recall/F1, 결과·설정은 지정 요건 충족률, 논문 내 역할은 별도 rubric으로 판정한다. 정답 실험 누락과 분석 실패는 end-to-end의 분모에서 제외하지 않는다. 자세한 명령과 규칙은 [평가 규약](EVALUATION_PROTOCOL.md)을 따른다.

이전 개발 실행의 발견 지표는 HLAS P/R/F1=1/1/1, CALM=0.857/0.750/0.800이다. 2026-11-29에 판본 파일이 확인된 9편을 같은 설정으로 실행해 실험 발견과 세 기능의 채점 결과를 저장했다. 논문별 실패 상태와 새 점수는 [실행 보고서](review_20261129/RUN_REPORT.md)에 있다.

HLAS/CALM은 출력과 실패를 확인한 뒤 기준을 보완해 development로 표시했다. 나머지는 후보이며 최종 test로 동결하지 않았다. assistant 작성 초안과 사람 직접 작성·교차 검토 완료를 구별한다. 문항 수·criterion 수·논문 수는 서로 다르다.

## 별도 개발 자료

- [Smooth Action 기존 22개 요청](smooth_action/requests.json)과 [참조 답안](smooth_action/reference.json)은 과거 진단 평가 형식으로 보존한다.
- [양자 게이트 논문](quantum/review.md)은 범위 점검 사례다. 수식 오류 검증을 현재 Agent의 기능으로 추가하지 않는다.

## 교차 도메인 파일럿

[두 논문의 실행 결과·채점표](CROSS_DOMAIN_PILOT_20261129.md)

| 논문 | 분야 | 비교 설계 | 정답·근거 |
|---|---|---:|---|
| Are Emily and Greg More Employable Than Lakisha and Jamal? | 노동경제학 | 4 | [채점 기준](callback_audit/review.md) |
| Mapping the Inner Lives of Characters in the European Novel (1840–1920) | 정량 문학사 | 3 | [채점 기준](novel_inner_life/review.md) |

## 파일 구조 검증

프로젝트 루트에서 `python scripts/validate_evaluation_data.py --out data/validation_report.json`으로 ID 유일성, 문항→실험 연결, 실험별 세 기능 포함, 출처 페이지 범위, PDF hash 및 HLAS/CALM 기존 대응 hash를 확인한다. 이 검사는 정답의 의미적 정확성이나 사람 검토를 대신하지 않는다. Soccer-CLIP의 PDF 연결 대기는 명시적인 warning이며 발견 점수 계산은 계속 차단된다.
