# 1차 파이프라인 실제 실행 기록

실행일: 2026-11-17 (KST). 입력은 BitFit ACL 2022 proceedings PDF 9페이지다. OpenRouter 키는 로컬 `api.key`에서 읽었으며 키·인증 헤더는 출력이나 결과 파일에 저장하지 않았다.

## 현재 선택

**개발용 기본 VLM: `nvidia/nemotron-3.5-super-vl:free`.**

실제 API에서 Figure 2, Figure 6, Table 2를 읽어 유효한 구조화 응답을 받았다. 대안 두 모델은 서비스 오류/지연으로 비교를 완료하지 못해, 세 모델의 객관적 성능 순위를 결정한 결과는 아니다. 제공자·모델 가용성은 실행 시 카탈로그로 다시 확인한다.

| 모델 | 실제 결과 | 처리 |
|---|---|---|
| Nemotron 3.5 Super VL free | 확대 crop + 페이지 텍스트에서 3/3 JSON·인용 ID 검사 통과. 각 요청 약 10–16초 | 기본 모델로 선택; 내용은 별도 검토 |
| Gemma 4 31B free | 최초 세 문항에서 각각 재시도 후 HTTP 429 | 성공 결과로 세지 않음; 최초 실행 로그 보관 |
| Ling 3.2 Flash free | 첫 요청이 240초 이상 끝나지 않아 해당 작업을 종료 | 나머지 문항은 시도하지 않음. 연결 keep-alive에도 적용되는 wall-clock 제한 추가 |

## 실제 생성물

- [로컬 manifest](../runs/bitfit_vlm_crop_20261117/document/manifest.json): 9페이지, 고유 text source ID 235개, bbox, PDF·이미지 hash.
- [페이지별 텍스트](../runs/bitfit_vlm_crop_20261117/document/text.txt).
- [Figure 2 확대 이미지](../runs/bitfit_vlm_crop_20261117/document/figure_2.png).
- [Figure 6 확대 이미지](../runs/bitfit_vlm_crop_20261117/document/figure_6.png).
- [Table 2 확대 이미지](../runs/bitfit_vlm_crop_20261117/document/table_2.png).
- [시각 판독 JSON](../runs/bitfit_vlm_crop_20261117/results.json), [원문 응답 보고서](../runs/bitfit_vlm_crop_20261117/report.md).
- [최초 전체 페이지 입력의 실패·오독 기록](../runs/bitfit_vlm_20261117/results.json).
- [대체 모델 요청 중단을 포함한 비교 기록](../runs/bitfit_vlm_crop_20261117/comparison_results.json).
- [종합 점검 보고서](../runs/bitfit_vlm_crop_20261117/inspection.md), [구조화 결과](../runs/bitfit_vlm_crop_20261117/inspection.json).

## 시각 사실 대조 결과

아래 대조는 현재 assistant가 렌더링 이미지와 원문을 확인한 것이며 독립 judge나 조원 교차 검토는 아니다.

| 확인 항목 | 실제 응답 | 대조 |
|---|---|---|
| Figure 2 y축 | Exact Match | 맞음 |
| Figure 6 y축 | F1 | 맞음 |
| 두 그래프 첫/마지막 x tick | 500 / 15000 | 맞음 |
| 범례 | 빨간 사각형 Full-FT, 파란 원 BitFit | 맞음 |
| 데이터 규모별 경향 | 작은 데이터 BitFit 우세, 큰 데이터 Full-FT 우세 | 맞음 |
| Table 2 RoBERTa-base Avg. | Full-FT 85.3, BitFit 84.6 | 맞음 |
| 수치적 교차 위치 | Figure 2에 6000–7000 부가 서술 | 부정확. 핵심 경향은 맞지만 이 추정은 채택하지 않음 |

최초 전체 페이지 입력에서는 Figure 2의 x축 끝을 128000으로 잘못 읽었다. 확대 crop과 tick을 문자 그대로 읽도록 한 프롬프트를 함께 적용한 뒤 15000으로 읽었다. 입력과 프롬프트를 동시에 바꿨으므로 crop 단독 효과라고 주장하지 않는다. 전체 페이지 결과에서 `image`라는 미등록 인용 ID가 나와 형식 검증도 실패했고, 개선 버전은 `image:figure_2`처럼 명시적 ID를 제공한다.

## 종합 보고서 생성에서 드러난 문제

- 최초 긴 reasoning 응답은 출력 예산을 소진해 JSON이 중간에 잘렸다. 실패 원문을 보존했다.
- reasoning을 끈 자유 JSON에서는 필요한 섹션이 빠지거나, 단순 보고 부족을 명시적 모순으로 분류하는 오류가 나왔다.
- 수치적 교차 추정이 최종 설명으로 전파되지 않도록 종합 입력에서 원시 서술형 answer를 제외하고 축·범례·명확한 표 값 위주로 전달했다.
- 종합 출력은 JSON schema를 지정하고 필수 섹션·참조 ID·허용 판정 유형을 검사한다. 존재하는 source ID를 인용해도 의미적으로 적절하다는 보장은 없으므로 자동 검증과 내용 검토를 구분한다.
- 이전 응답은 `synthesis_response_v*_*.json`으로 남기고 현재 출력과 구별한다. 실패 응답을 성공 산출물로 세지 않는다.

## 검토 요약

[최종 출력 검토 메모](../runs/bitfit_vlm_crop_20261117/inspection_review.md)를 함께 읽는다. 실제 자동 종합에서 GLUE dev/test 적용 범위가 뭉뚱그려지거나, 최초 직접 점검의 generalization-gap 항목이 누락되는 한계도 확인했다. 모든 finding이 검증됐다고 해석하지 않는다.

## 구현 범위와 다음 작업

코드는 [src/paper_pipeline](../src/paper_pipeline/pipeline.py), 실행법은 [README](../README.md)에 있다. PDF 파싱은 일반 PDF에 사용할 수 있고, 시각 입력은 task manifest로 page/bbox/question을 지정할 수 있다. 자동 figure 탐지와 자율 재탐색 정책은 아직 구현하지 않았다.

시각 입력은 확대 이미지와 해당 페이지 텍스트를 함께 사용했다. 텍스트만 보고도 답할 수 있는 항목이 있어 이 결과를 image-only 능력의 검증으로 설명하지 않는다. 실제 이미지 판독이 필요한 x tick·색상/마커를 별도로 확인했다.

동일 설정 재실행에서 성공 응답 3개가 캐시로 재사용되는 것을 확인했다. OpenRouter가 반환한 성공 응답의 usage.cost는 모두 0이었다. 중단 요청의 최종 공급자 처리 상태·usage는 회신받지 못했다. 계정 quota 응답은 최대 50회/일로 확인했으며 최종 사용량은 실행 기록 시점에 따라 달라진다.

다음은 두 번째 논문에 동일 파이프라인을 적용하고, 판독 불확실성 시 crop 재읽기를 실제 도구 선택으로 연결하는 것이다. 이번 결과만으로 Agent가 고정 파이프라인보다 우수하다고 주장하지 않는다.
