# 1차 목표: 무료 VLM 기반 논문 파싱·시각 근거 읽기

2026-11-17. 사용자가 제안한 1차 목표의 구체화안. **실행 갱신:** [실제 실행 기록](Pipeline_Run_20261117.md)에 결과를 남겼다. Nemotron의 이미지 판독과 종합 보고서 생성에 성공했고, 다른 두 후보는 공급자 오류·지연으로 성능 비교를 완료하지 못했다.

## 완료 목표

**BitFit PDF 한 편에서 페이지 근거가 보존된 본문·표·figure를 읽고, 이미지에 근거한 답변과 전체 점검 보고서를 생성한다.** 설계 문서만으로 완료 처리하지 않는다. 11/18까지 최초 성공, 11/20까지 개발 논문 2편으로 확장을 목표로 한다.

## 모델 선정

2026-11-17 공개 `GET https://openrouter.ai/api/v1/models`를 조회해 무료 가격과 image 입력을 확인했다.

- 우선 시험: `nvidia/nemotron-3.5-super-vl:free`. 문서·시각 입력 및 도구 사용을 지원하는 후보. 성능 우위가 검증됐다는 뜻은 아니다.
- 비교 후보: `google/gemma-4-31b-it:free`. 같은 입력·질문으로 시각 읽기와 응답 안정성을 비교한다.
- BitFit Figure 2·Figure 6, Table 2의 동일한 이미지에 각 모델 1회씩 호출한다. 총 6회에서 축·범례·방향·표 값·과장 여부·응답 성공·시간을 비교한다. 차이가 불명확할 때만 2차 반복한다.
- 정식 실행 모델은 비교 후 고정한다. 임의 모델을 선택하는 `openrouter/free`는 재현 실험 모델 ID로 사용하지 않는다. 대체 모델 실행은 별도 조건으로 기록한다.
- API 카탈로그의 지원 표시는 실제 endpoint 성공 보장이 아니다. 인증·provider 가용성·rate limit·JSON 준수는 실제 호출로 확인해야 한다.

공식 출처:
- https://openrouter.ai/nvidia/nemotron-3.5-super-vl:free
- https://openrouter.ai/google/gemma-4-31b-it:free
- https://openrouter.ai/docs/api_reference/limits

무료 :free의 공식 한도는 20 requests/minute, 구매 누적 $10 미만은 50 requests/day, 조건 충족 시 1,000/day다. 실제 계정 상태와 provider 한도는 추가 확인한다. 구매는 이 계획에서 수행하지 않는다. 호출 재시도·캐시가 필요하며 파싱/이미지 렌더링은 로컬에서 한다.

## 파이프라인

1. **PDF 등록:** paper ID·공식 URL·버전·파일 hash·페이지 수를 저장한다.
2. **로컬 파싱:** PyMuPDF로 페이지별 text block·bbox·source ID를 보존한다. 다단 레이아웃에서 읽기 순서가 잘못되면 해당 페이지 이미지로 대조한다.
3. **시각 입력 생성:** 전체 페이지를 렌더링한다. 초기에는 figure가 있는 페이지 전체를 입력하고, 작은 글씨 판독이 필요할 때 figure+축+범례+caption을 포함한 crop을 추가한다. embedded image 추출만으로 vector plot을 모두 확보했다고 간주하지 않는다.
4. **위치 연결:** figure/table 번호와 caption·본문 참조를 연결한다. 첫 BitFit의 page/bbox는 직접 확인한 manifest로 시작해도 된다. 수동 manifest와 자동 탐지 성능을 구분한다. 자동 figure 분할 모델 개발은 1차 필수 범위가 아니다.
5. **VLM 판독:** 이미지와 해당 caption·본문 근거를 주고 축·단위·범례·조건·추세·확실히 읽히는 값·한계를 JSON으로 받는다. 이미지 관찰과 저자의 설명을 별도 필드로 둔다. 작은 점의 정확한 수치를 지어내지 않게 한다.
6. **근거 대조:** 시각 판독 결과를 본문·표·부록과 연결한다. 충돌·불확실성이 있으면 crop 재읽기 또는 관련 페이지를 한 번 더 읽는다. 그래도 불확실하면 유보한다.
7. **결과 저장:** JSON/Markdown 보고서, source ID·page·bbox·이미지 경로·모델·프롬프트·요청/응답·사용량·시간·실패를 남긴다. PDF hash+이미지 hash+모델+프롬프트 버전별 캐시를 둔다.

이 단계는 Agent가 사용할 문서·시각 도구의 기반이다. 고정 순서 파이프라인을 만들었다는 사실만으로 자율 Agent 구현이 완료됐다고 주장하지 않는다.

## 출력 구조

- 문서: `paper_id`, `pdf_sha256`, `pages`.
- 텍스트 근거: `source_id`, `page`, `bbox`, `text`.
- 시각 근거: `visual_id`, `kind`, `page`, `bbox`, `image_path`, `caption_source_ids`, `linked_text_source_ids`.
- 판독: `axes`, `units`, `legend`, `conditions`, `observed_trends`, `readable_values`, `author_statements`, `uncertainties`, `evidence_ids`.
- 실행: `model_id`, `prompt_version`, `usage`, `latency`, `attempts`, `errors`.

## BitFit 완료 확인

- [x] 9페이지 모두 텍스트와 렌더링 이미지를 저장하고 페이지/source ID를 따라갈 수 있다.
- [x] Figure 2의 x축 학습 데이터 수·y축 EM·두 방법 범례를 올바르게 읽는다.
- [x] Figure 6은 EM이 아닌 F1이라는 차이를 읽는다.
- [x] 작은 데이터와 큰 데이터에서 우세 방법이 달라지는 경향을 보존한다. 정확한 교차 샘플 수를 임의 확정하지 않는다.
- [x] Table 2 RoBERTa-base 평균 Full-FT 85.3, BitFit 84.6을 맞게 읽는다.
- [x] 텍스트+시각 근거가 있는 보고서 1개와 재실행 명령을 확보한다.
- [x] 호출 실패·판독 실패가 완료된 분석으로 저장되지 않는다.

시각 실험은 개발·시연용으로 먼저 검증한다. 이후 최종 비교에 넣으면 Direct/Fixed/Agent의 시각 근거 접근 범위를 맞춘다. 최종 50개 모두를 정밀 그래프 판독 문항으로 바꾸지는 않는다.

PyMuPDF 렌더링·crop 공식 문서: https://pymupdf.readthedocs.io/en/latest/recipes-images.html

기본 파이프라인의 실행 기준을 통과했다. 원시 응답에는 부정확한 교차 구간 추정과 일부 보고서 누락이 남아 있어 [검토 메모](../runs/bitfit_vlm_crop_20261117/inspection_review.md)를 함께 보관한다. crop 재읽기 선택·일관된 판정·독립 검증은 후속 작업이다.
