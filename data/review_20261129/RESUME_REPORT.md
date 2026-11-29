# 무료 한도 복구 후 재실행 및 채점

11월 29일(KST)에 OpenRouter 키의 무료 모델 일일 한도가 50회에서 1,000회로 바뀐 것을 API로 확인했다. 확인 시점에는 16회 사용, 984회 남았고 $10 크레딧이 표시됐다.

재실행 종료 후에는 당일 71회 사용, 929회 남았고 청구 사용액은 $0이었다. [계정 조회 기록](../../runs/dataset_eval_20261129_resume/quota.json)

우선 이전과 같은 Nemotron 3.5 Super VL 무료 모델과 PDF-only 파이프라인을 사용했다. 이전 응답 중 유효한 목록·분석 캐시 11건을 재사용하고 막혔던 호출을 이어서 실행했다. 각 논문의 기본 설정은 실험 상한 32개, 초기 최대 이미지 3장, 추가 확인 논문당 1회다.

유효한 목록을 받지 못한 4편은 목록 단계만 달리해 별도로 재시도했다. Domain Adaptation은 짧은 응답 요구와 페이지 열거 제한을 조정했고 Pixels/EPV는 JSON 모드로 바꿨다. InternVideo2는 간결한 프롬프트에 목록 출력 토큰 상한을 6,500에서 12,000으로 높였다. 분석 단계와 원문 입력은 동일하다. JSON 모드에서도 로컬 스키마·페이지·근거 ID 검사를 적용했다.

| 논문 | 선택한 실행 | 정답 대응 / 정답 전체 | P / R / F1 | 분석 완료 / 예측 목록 | 결과 / 역할 / 설정 기준 |
|---|---|---:|---:|---:|---|
| [V-GEPF](../../runs/dataset_eval_20261129_resume/marl/inspection.md) | 동일 설정 · 캐시 | 4/4 | 0.800 / 1.000 / 0.889 | 5/5 | [5/7 / 3/6 / 8/12](../../runs/dataset_eval_20261129_resume/marl/evaluation/content.json) |
| [CALM](../../runs/dataset_eval_20261129_resume/calm/inspection.md) | 동일 설정 · 캐시 | 5/8 | 1.000 / 0.625 / 0.769 | 5/5 | [11/18 / 9/16 / 15/20](../../runs/dataset_eval_20261129_resume/calm/evaluation/content.json) |
| [Universal Soccer](../../runs/dataset_eval_20261129_resume/unisoccer/inspection.md) | 동일 설정 · 캐시 | 4/5 | 0.571 / 0.800 / 0.667 | 5/7 | [4/9 / 6/7 / 2/15](../../runs/dataset_eval_20261129_resume/unisoccer/evaluation/content.json) |
| [HLAS](../../runs/dataset_eval_20261129_resume/hlas/inspection.md) | 동일 설정 | 3/3 | 1.000 / 1.000 / 1.000 | 3/3 | [11/12 / 6/9 / 5/9](../../runs/dataset_eval_20261129_resume/hlas/evaluation/content.json) |
| [Spatial Audio QA](../../runs/dataset_eval_20261129_resume/audio/inspection.md) | 동일 설정 | 2/2 | 0.182 / 1.000 / 0.308 | 11/11 | [3/9 / 1/3 / 6/8](../../runs/dataset_eval_20261129_resume/audio/evaluation/content.json) |
| [Domain Adaptation](../../runs/dataset_eval_20261129_resume/compact/adapt/inspection.md) | 간결한 목록 | 6/9 | 1.000 / 0.667 / 0.800 | 6/6 | [7/13 / 7/11 / 6/20](../../runs/dataset_eval_20261129_resume/compact/adapt/evaluation/content.json) |
| [Pixels or Positions](../../runs/dataset_eval_20261129_resume/json_retry/pixels/inspection.md) | JSON 모드 목록 | 5/5 | 1.000 / 1.000 / 1.000 | 5/5 | [11/11 / 6/7 / 20/21](../../runs/dataset_eval_20261129_resume/json_retry/pixels/evaluation/content.json) |
| [Player-aware EPV](../../runs/dataset_eval_20261129_resume/epv_format/epv/inspection.md) | JSON 모드 목록 | 7/11 | 1.000 / 0.636 / 0.778 | 6/7 | [10/15 / 8/13 / 8/17](../../runs/dataset_eval_20261129_resume/epv_format/epv/evaluation/content.json) |
| [InternVideo2](../../runs/dataset_eval_20261129_resume/recovery/intern/inspection.md) | 간결한 목록 + 12,000 토큰 | 17/22 | 0.895 / 0.773 / 0.829 | 19/19 | [20/30 / 19/24 / 19/44](../../runs/dataset_eval_20261129_resume/recovery/intern/evaluation/content.json) |

같은 설정으로 재개한 9편의 micro P/R/F1은 **0.581 / 0.261 / 0.360**다. 4편의 목록 오류를 빈 예측으로 포함했다. 별도 복구 실행까지 논문별로 하나씩 선택했을 때는 TP 53, FP 15, FN 16이고 micro P/R/F1은 **0.779 / 0.768 / 0.774**다. 두 숫자는 실행 조건이 달라 각각 기록한다.

결과·역할·설정은 문항에서 정한 출처와 조건에 맞춰 assistant가 criterion별 0/1로 채점했다. 대응 실험 누락이나 근거 검증 실패에는 0점을 적용했다. 물리적 확대 요청만 실패했고 분석 내용의 인용 검증은 통과한 경우에는 잠정 결과를 채점했다. 이 표의 내용 점수는 실험 발견 점수와 별도이며 사람 교차 검토 전이다.

- **V-GEPF와 CALM.** 이전 한도 때문에 빠졌던 분석을 각각 2개, 3개 더 완료했다. 목록을 재사용했으므로 발견 점수는 그대로다. CALM의 새 분석에서 직접 보상 학습과 FSM 시연의 적용 범위를 섞었다.
- **Universal Soccer.** 누락됐던 4개 분석 호출은 응답을 받았다. 모듈별 해설 평가에서 CIDEr와 ROUGE-L의 우수 조합이 다른 점을 복원했다. 두 예측에서 PDF 경계를 벗어난 확대 요청이 남았다.
- **HLAS.** 목록 3개와 분석 3개를 모두 확보했다. 정책 호출 1회의 시간과 NLP 전체 풀이 시간을 비교해 30,000배 궤적 생성으로 과장한 부분을 감점했다.
- **Spatial Audio QA.** 합성 QA의 사람 품질 평가와 주 마스킹 비교를 찾았다. 주 실험의 조건별 표, 예시, 지연시간 등을 분리해 9건이 FP였다.
- **InternVideo2.** 출력 한도를 올려 긴 목록을 확보했지만, 오디오 평가 4개를 한 항목으로 묶고 두 Stage 2 ablation도 합쳐 독립 발견에서 손실이 있었다.
- **EPV.** 문서 제약을 프롬프트로 명시한 JSON 방식에서 유효한 목록을 반환했다. OBV 분석은 올바른 수치를 포함해도 근거 검증을 통과하지 못해 해당 기준에 0점을 적용했다.

원문 대조로 정답 초안의 두 부분을 수정했다. InternVideo2 Table 7의 열은 THUMOS14/HACS/ActivityNet/FineAction 순이며, EPV Table A.1에서 20경기 설정의 상관은 0.237이다. 이전 기준 파일은 [수정 전 보관 폴더](../../runs/dataset_eval_20261129_resume/reference_before_corrections)에 보존했다.

Soccer-CLIP은 동일 판본의 로컬 PDF가 없어 실행 대상에서 제외했다. 대체 무료 모델을 시험한 일부 요청에서 계정에 잔여량이 있는 상태로도 429가 발생했다. 각 시도의 원본 목록 응답과 처리 상태는 실행 디렉터리에 보관했다.

[실행별 점수 JSON](../../runs/dataset_eval_20261129_resume/evaluation_summary.json) · [정답과 채점 기준](ANSWER_KEY.md) · [이전 실행 보고서](RUN_REPORT.md)
