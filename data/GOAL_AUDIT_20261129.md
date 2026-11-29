# 목표·구현·평가 대조 기록

> 이 문서는 8편의 전체 목록을 작성하기 전 중간 점검 기록이다. 뒤이은 [전수검토 및 보완 결과](FULL_DATASET_AUDIT_20261129.md)에서 그 8편도 작성했다. 아래 88문항·205 criteria·8편 미완성은 당시 상태이며 최신 상태는 data/README.md를 따른다.

2026-11-29. 대화에서 유지한 ‘단일 논문의 실험 추출·분석 및 재현요소 추출’과 Project_Plan.md §2·§5의 세 기능을 기준으로 코드·프롬프트·10편 62개 기존 문항을 대조했다. 리뷰어/AC 전환과 다분야 확장은 확정된 목표로 취급하지 않았다. 새 기준은 [평가 규약](EVALUATION_PROTOCOL.md)에 있다.

## 확인한 어긋남과 수정

| 항목 | 확인한 문제 | 이번 조치 |
|---|---|---|
| 실제 사용 방식 | Agent는 PDF-only인데 Final_Execution_Plan §1·§4는 실험 앵커와 질문을 입력하는 진단 모드 우선으로 적혀 있음 | 기본 평가를 논문별 PDF-only 실행으로 명시. 문항은 grader-only |
| 실험 발견 | 10개 inventory 문항이 자연어 체크리스트여서 전체 정답의 개수·경계를 알 수 없음 | 별도 inventory_reference와 경계 규칙 도입. 불완전한 reference는 점수 계산 차단 |
| 본문+부록 전체 범위 | 본문 일부 섹션만 나열한 사례가 있음 | 아래 논문별 누락 기록. HLAS/CALM은 전체 범위의 구조화 목록 작성 |
| 결과 설명 | 일부 숫자만 맞히는 기준이 기능 전체를 대표함 | 표본 기준임을 명시. HLAS 세 실험과 CALM 여덟 설계 각각에 결과 요건 마련 |
| 논문 내 역할 연결 | 기존 `analysis` 문항 대부분은 숫자·조건 비교이며 주장·방법 선택 연결을 직접 평가하지 않음 | claim_link 18문항 추가. 주장과 결과 양쪽 위치·허용 범위 명시 |
| 재현 설정 | 설정 몇 개 충족을 전체 설정 복원 성능처럼 해석할 수 있음 | selected requirements로 표기. 값·단위·적용 범위·근거를 함께 판정. 무한 부재 목록 요구 없음 |
| 미보고·비판 태스크 | issue/no_issue F1은 문제 검출 지표로, 실험 발견 F1과 다름 | 현재 주 지표에서 분리. 과거 Smooth Action 전용 evaluate.py는 legacy 진단으로 보존 |
| 채점 단위 | ‘충족/부분/미충족’만으로 다른 원인의 오류를 섞음 | criterion별 0/1과 역할 0–2 rubric, 발견 P/R/F1을 별도 보고 |
| 오류 전파 | 분석에 성공한 항목만 평가하면 누락된 실험이 분모에서 사라질 수 있음 | end-to-end 분모에 발견 누락·분석 실패 포함. 조건부 점수는 별도 |
| 평가셋 독립성 | HLAS/CALM을 실행해 실패와 출력을 이미 확인함 | development로 지정. 이번 재채점은 독립 테스트가 아님 |
| 과제 50개 | 62문항 존재와 직접 작성·교차 검토 완료가 혼동될 수 있음 | 원본 보존, 새 초안 88개를 50개 직접 작성 완료로 주장하지 않음 |

## 논문별 재검토

| 논문 | 발견한 누락 또는 남은 검토 | 상태 |
|---|---|---|
| HLAS | §V.C.1 NLP 결과 상세 기준 누락. §V.C.2 anti-windup/명목값과 평균 구별 보완. §V.D NLP warm-start 사례 보완 | 전수 inventory 초안 3개, 결과·연결·설정 체크 13개 |
| CALM | 기존 목록 문항은 정량 평가 위주. Appendix E.2 전환, E.3 reward-trained tasks, F 표현 분석 및 §8.1.1 interpolation 포함 필요 | 전수 inventory 초안 8개, 결과·연결·설정 체크 26개 |
| V-GEPF | Appendix C.4 ρ sweep, C.4의 Additional Experiments(academy counterattack; 최초 C.5 표기는 정정) 누락. MARL-03은 adaptive Fig. 4(b)와 fixed instruction Fig. 7을 함께 대조해야 함 | 그림 근거 수정. 전체 목록 미완성 |
| Domain Adaptation | Appendix projector, LoRA rank, image/video 혼합, action-classification 훈련 단계 비교 누락 | 전체 목록 미완성, 해당 페이지 기록 |
| InternVideo2 | §5.4 scaling·teacher/data, Appendix feature layer, 추가 MC QA·MoVQA 누락. zero-shot/finetuning 경계 모호 | 전체 목록 미완성. 기본 max-experiments=12 한도도 확인 대상 |
| Player-aware EPV | §4의 tactical context/player-profile 분석과 Appendix A learning curve, C의 component·OBV 분석 미포함 | 전체 목록 미완성 |
| Spatial Audio QA | 기존 문항은 주 비교와 하위 분석 힌트. 부록·시간 측정 포함 경계 미확정 | 기존 정답 표본 유지, 전체 목록 미완성 |
| Universal Soccer | Table 4/5 조작 조건의 실험 경계와 Appendix D 연결 미확정 | 기존 정답 표본 유지, 전체 목록 미완성 |
| Pixels or Positions | Tables 2–6 설계별 열거와 Fig. 4/5의 부모 결과 연결을 구조화해야 함 | 기존 정답 표본 유지, 전체 목록 미완성 |
| Soccer-CLIP | 같은 판본 로컬 PDF가 없어 이번 원문 전수 재검토를 수행하지 못함 | 기존 표본 보존. inventory·claim-link 원문 대조 보류 |

원문 접근은 HLAS/CALM 첨부 PDF와 기존 조사 때 받은 7편 PDF를 사용했다. Soccer-CLIP은 이전 웹 조사 자료만 남아 있다. 임시 경로는 metadata에 기록했고 공개 원문 링크는 각 review.md에 남겼다. 8편의 전체 목록을 기존 힌트로 채워 완료 표시하지 않았다. 각 inventory_reference의 `coverage_complete=false`와 `unresolved_coverage`로 부족한 부분을 드러냈다.

## 구현에서 남은 차이

Agent가 PDF를 받고 실험 목록을 만든 뒤 각 실험을 독립 분석하고 선택적으로 원문을 다시 읽는 구조는 현재 목표에 맞는다. 사용 프롬프트는 `prompts/inventory_system.txt`, `prompts/experiment_system.txt`다.

그러나 다음은 아직 해결하지 않았다.

- 기능 2를 보장하는 주장/방법 연결 전용 schema와 질문이 없다. 현재 보고서 자유 서술에 내용이 있을 수 있으나 별도 기능으로 안정적으로 생성하는지는 미검증이다.
- `findings`가 보고 부족·scope limitation 중심이어서 정상 실험의 역할 설명보다 지적에 출력 예산이 쏠릴 수 있다. HLAS의 기존 6,500토큰 실패와 함께 살펴야 한다. 이번에는 프롬프트를 변경하지 않았다.
- inventory는 text-only다. 캡션·본문에 드러나지 않은 시각 정보는 초기 목록에서 빠질 수 있다. 이미지 판독 자체와 완전한 실험 발견을 구별해야 한다.
- block/section 기반 자동 병합은 의미가 같은 설계임을 보장하지 않는다. CALM은 Heading과 zero-shot이 합쳐지고 같은 사람 평가가 중복되었다.
- `coverage_audit.json`은 미연결 시각 페이지 등을 보여주는 진단이다. gold inventory recall을 대신하지 않는다.
- `--max-experiments 12`, 초기 이미지 3장, 기본 전체 재확인 2회가 긴 논문에 충분한지 아직 검증하지 않았다.
- Direct/Fixed/Agent의 동일 조건 전체 비교, 새 기준의 독립 judge, 사람 교차 검토, Pi 통합은 이번 작업에서 완료하지 않았다.

## 기존 출력의 발견 지표 재계산

| 실행 | Gold | Pred | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| runs/hlas_evaluation | 3 | 3 | 3 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| runs/calm_evaluation | 8 | 7 | 6 | 1 | 2 | 0.857 | 0.750 | 0.800 |

HLAS의 발견 1.0은 처음 실행에서 실험 분석 2개가 길이 제한으로 실패한 사실을 바꾸지 않는다. CALM은 중복된 사람 평가가 FP, Heading과 합쳐져 별도 항목이 없는 zero-shot 및 빠진 latent interpolation이 FN이다. 병합된 내용 자체가 전혀 없는 것은 아니다.

CALM의 8개는 이번 명시한 경계 기준 아래의 전체 목록 초안이다. Appendix F의 별도 의미 범주 분석, continuous interpolation 포함 등 경계는 사람 검토가 필요하다. 이를 과거보다 더 엄격한 정답으로 바꾼 뒤 얻은 개발 진단 점수로 보고한다. 파이프라인을 개선하거나 API로 재실행한 결과가 아니다. 대응의 의미 판정은 assistant가 작성했고 계산만 코드가 수행했다.

새 결과·연결·설정 88문항을 모두 재채점한 결과는 아직 없다. 예전 HLAS 5/6·CALM 5/6 같은 요약은 v1 문항에 대한 기록이며 새 88문항 기준 성능으로 사용할 수 없다.

## 검증 기록

기존 Agent·종합 보고서 테스트를 포함한 unittest 22개가 통과했다. 새 채점 테스트는 중복 FP, 병합 FN, 빈/실패 예측, 불완전 gold 차단, 미검토 상태 구분, 잘못된 대응 및 PDF/파일 hash 불일치를 확인한다. 데이터 88문항·205개 criterion의 ID 유일성, HLAS/CALM의 모든 gold 실험에 세 기능 기준 연결, 출처 페이지 범위, PDF hash, 문서 링크를 확인했다. archive의 62개 원문 행은 이전 폴더 이동 전 백업과 내용이 동일하다.
