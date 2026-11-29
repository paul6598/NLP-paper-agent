# 논문 실험 근거·보고 충분성 점검

AI/ML 논문 PDF 한 편에서 전체 실험을 찾고 결과를 설명하며, 논문 내 주장·방법과의 연결 및 재현 설정을 추출하는 팀 프로젝트다. 보고 누락과 해석 범위 점검은 근거가 필요한 경우의 보조 분석이다. 현재 기본 개발 경로는 **실험 목록 추출 1회 → 실험별 분석 n회 → 선택적 재확인 r회 → 코드로 보고서 조립**이다. 기존 시각 task m회+종합1회 경로도 비교용으로 보존한다. 최종 평가 데이터 50개와 Agent 성능 비교는 아직 완료하지 않았다.

- [실행 예시 보고서](runs/attention_is_all_you_need_demo/inspection.md) · [기말 발표 초안](Final_Experiment_Analysis_Agent_Draft.pptx)
- [개정 기준 재채점 결과](data/SCORECARD_RESULTS_20261130.md)
- [기말 실행 계획](Final_Execution_Plan.md): 2026-12-03 마감.
- [주제와 평가 방향](Topic_Revision.md)
- [현재 태스크·평가 규약](data/EVALUATION_PROTOCOL.md)
- [목표 대조 및 평가 수정 기록](data/GOAL_AUDIT_20261129.md)
- [논문별 평가데이터](data/README.md)
- [다른 8편까지 적용한 전수검토 결과](data/FULL_DATASET_AUDIT_20261129.md)
- [논문별 정답과 채점 기준](data/review_20261129/ANSWER_KEY.md)
- [PDF 9편 실행 및 출력 평가](data/review_20261129/RUN_REPORT.md)
- [1차 목표](pilot/Pipeline_Milestone_1.md)
- [실제 실행 및 모델 검토](pilot/Pipeline_Run_20261117.md)

## PDF 한 편 분석하고 보고서 열기 (1+n+r)

Python 3.10 이상 환경에서 `python -m pip install -r requirements.txt`로 의존성을 설치한다. 프로젝트 루트의 `api.key` 또는 `OPENROUTER_API_KEY`를 사용한다. 분석할 PDF를 직접 준비하고 아래 경로를 바꿔 실행한다. 저장소에는 평가 주석, 결과 요약, Transformer 시연 보고서가 포함된다. 원문 PDF와 다른 실행 캐시 및 원시 응답은 팀 작업 환경에서 관리하므로, 과거 실행 경로를 가리키는 링크는 해당 작업 환경에서 열 수 있다.

```bash
PYTHONPATH=src python -m paper_pipeline.agent \
  --pdf paper/my_paper.pdf --out runs/my_paper_agent \
  --max-rechecks 2 --per-experiment-rechecks 1
```

**먼저 펼칠 파일은 `runs/my_paper_agent/inspection.md`다.** 논문 개요와 실험 목록에서 시작해, 실험마다 비교 설계·평가 절차·핵심 결과·해석 범위를 읽을 수 있다. 지표별 상세 수치, 재현 설정과 출처 ID는 `inspection.json`에서 확인한다. [Transformer 보고서 예시](runs/attention_is_all_you_need_demo/inspection.md)

예전에 저장한 실행 결과도 API 호출 없이 보고서로 다시 만들 수 있다.

```bash
PYTHONPATH=src python -m paper_pipeline.report --run runs/attention_is_all_you_need_demo
```

PDF만 지정하면 로컬 파싱 후 전체 텍스트로 잠정 실험 목록을 추출한다. 실험 ID는 코드가 `E001`부터 부여한다. 비교 설계마다 결과·설정 페이지와 선택한 페이지 이미지를 하나의 독립 분석 요청으로 보낸다. 최초 시각 페이지는 목록 모델이 본문과 캡션에서 찾아 지정한다.

실험 ID의 단위는 비교 설계다. 모델은 비교를 소개하는 원문 블록 ID, 비교 조건, 평가 대상, 절차를 `design`에 기록한다. 같은 원문 비교로 지정한 목록 후보는 ID를 부여하기 전에 합친다. 원문 블록 하나에서 독립적인 비교 여러 개를 소개하면 `separate_comparison`으로 구별할 수 있다. 같은 비교에서 얻은 여러 지표와 학습 곡선은 `result_evidence`로 연결한다. 실험별 응답은 `metric_results`에 지표별 결과와 근거를 저장하고 `key_results`에서 지표를 함께 해석한다.

원문 블록이 달라도 같은 번호가 붙은 절에서 비교 조건과 평가 대상이 모두 일치하고 별도 비교로 지정되지 않은 후보는 합친다. 보조 근거만 담긴 후보는 비교 조건과 평가 대상이 일치하는 실험이 하나일 때 그 실험에 붙인다. 연결할 실험을 결정할 수 없는 보조 근거는 `inventory.json`의 `unattached_supporting_evidence`에 보관한다.

추가 근거가 필요하면 분석 모델이 `search_paper`, `read_pages`, `zoom` 중 하나를 요청한다. 도구는 로컬에서 실행하고 그 결과로 해당 실험만 다시 호출한다. `finish`면 종료한다. 기본 추가 호출 한도는 논문 전체2회·실험당1회다. 한도가 끝났는데 추가 근거를 요청한 경우 `recheck_budget_exhausted`로 남기며 완료로 포장하지 않는다. `--max-rechecks 0`으로 추가 탐색 없는 경로도 실행할 수 있다.

페이지 전체 이미지는 기본 최대3장(`--max-images`)을 실험의 최초 요청에 포함한다. 이후 도구로 추가 이미지·확대 영역을 읽을 수 있다. 초기 목록이12개를 넘으면 `--max-experiments` 한도 오류로 중단하며 일부 실험을 조용히 버리지 않는다. 이미지0개로 시작하려면 `--max-images 0`을 사용한다.

출력:

- `inventory.json`: 실험 질문·비교 설계·출처·지표별 근거와 보조 시각화·결과/설정/시각 페이지 계획.
- `coverage_audit.json`: 실험 목록에 연결되지 않은 시각 참조 페이지, 동일한 질문·비교 문구와 동일한 설계 기록 쌍, 분석 전에 합친 후보 수를 표시한다.
- `stages/`: 목록 추출·실험별·재확인 단계의 실제 입력과 응답.
- `experiments/E001.json` 등: 실험별 결과·읽은 페이지·이미지 ID·도구 요청/결과·종료 상태.
- `run_status.json`: n·r·실제 API 요청·캐시 사용·미완료 상태.
- `inspection.md`: 실험별 Markdown 보고서. 부분 완료 시 확보된 분석과 남은 상태를 함께 표시한다.
- `inspection.json`: 평가 및 재처리용 구조화 결과. 보고서는 저장된 분석을 코드로 조립하며 추가 LLM 호출은 없다.

프롬프트는 `prompts/inventory_system.txt`, `prompts/experiment_system.txt`에서 읽는다. 성공 캐시는 PDF·실제 입력·이미지·schema·생성 설정으로 구분한다. API 실패를 자동 재시도하지 않아 실제 요청 횟수를 추적할 수 있고, 재실행 시 성공 단계는 재사용한다. 검증을 통과한 참조 ID라도 의미적 타당성이 보장되지는 않는다. 검색에서 못 찾았다는 이유로 PDF 전체 미보고를 확정하지 않는다.

기존 아래 명령은 m+1 baseline 및 이전 평가 재현용이다. 이전 점수는 새 Agent 성능으로 대체하지 않는다.

## 환경과 실행

Python 3.10 이상. 프로젝트 루트에서 실행한다.

```bash
python -m pip install -r requirements.txt
PYTHONPATH=src python -m paper_pipeline --parse-only
PYTHONPATH=src python -m paper_pipeline --models nvidia/nemotron-3.5-super-vl:free --out runs/bitfit_vlm_crop_20261117
PYTHONPATH=src python -m paper_pipeline.synthesize --run runs/bitfit_vlm_crop_20261117
```

API 키는 루트 `api.key` 또는 `OPENROUTER_API_KEY`에서 읽는다. 키와 인증 헤더는 결과 파일에 저장하지 않는다. `api.key`는 `.gitignore`에 포함한다. 카탈로그의 현재 무료 가격과 이미지 입력 지원을 확인하고, 명시한 `:free` 모델만 호출한다. 다른 유료 모델로 자동 전환하지 않는다.

첫 실행은 외부 API quota를 사용한다. 성공한 동일 이미지·문서·모델·프롬프트·생성 설정 요청은 캐시를 재사용한다. 실패 응답은 성공으로 캐시하지 않는다. 무료 공급자는 429나 timeout이 발생할 수 있으며, 실패 기록은 보존한다. timeout 후 해당 모델의 남은 문항을 중단한다.

## 입력과 산출물

기본 입력은 [BitFit ACL 2022 PDF](paper/BitFit_ACL2022.pdf)다. Figure 2·6과 Table 2의 페이지와 crop 좌표를 개발용으로 지정했다. 일반적인 논문 자동 figure 탐지는 아직 구현하지 않았다.

다른 PDF의 로컬 파싱:

```bash
PYTHONPATH=src python -m paper_pipeline --pdf paper/another.pdf --out runs/another --parse-only
```

다른 PDF의 시각 판독은 다음 형식의 task JSON을 작성해 `--tasks tasks.json`으로 전달한다. bbox는 PDF point 단위의 좌상단 기준 `[x0,y0,x1,y1]`이다. 페이지 번호는 1부터 시작한다.

```json
[
  {
    "visual_id": "figure_1",
    "page": 3,
    "kind": "figure",
    "bbox": [50, 100, 550, 400],
    "question": "축·범례·주요 경향을 읽고 불확실성을 명시하라."
  }
]
```

`--view full`은 crop 대신 전체 페이지 이미지를 사용한다. 두 경우 모두 해당 페이지 텍스트를 함께 제공하므로 image-only 성능 비교라고 해석하면 안 된다. 시각 추출은 embedded image만 꺼내는 대신 PDF 렌더링을 사용해 vector plot도 보존한다. `get_text(sort=True)`는 다단 논문의 완전한 읽기 순서를 보장하지 않아 페이지 이미지와 함께 검토한다.

출력 디렉터리:

- `document/manifest.json`: PDF hash, 파서 버전, 페이지·block ID·bbox·텍스트·이미지 hash.
- `document/page_*.png`, `document/figure_*.png`, `document/table_*.png`: 전체 페이지와 지정 crop.
- `document/text.txt`: 페이지·source ID별 본문.
- `model_catalog.json`, `quota.json`, `tasks.json`: 모델·계정 quota·task 설정. 계정 식별정보는 저장하지 않는다.
- `responses/*.json`: 요청 프롬프트, 응답, 모델, 사용량, 시간, 상태, 오류. 이미지 base64와 인증 헤더는 저장하지 않는다.
- `results.json`, `report.md`: 시각 판독 결과와 실행 요약.
- `synthesis_response.json`, `inspection.json`, `inspection.md`: 전체 본문과 시각 관찰을 연결한 모델 생성 점검 보고서.

`ok`는 JSON 필드와 인용 ID 존재 검사 통과를 뜻한다. 내용 정확성이나 인용의 의미적 타당성을 보증하지 않는다. 그래프의 정확한 수치·교차 위치와 논문 미보고 판정은 별도 검토해야 한다. 종합 보고서에는 시각 응답의 수치적 교차 위치 추정을 재사용하지 않도록 지시한다.

## 현재 검증 범위

BitFit 개발용 PDF에서 실제 OpenRouter 이미지 요청과 본문 종합 요청을 실행했다. 모델 선택과 실패·오독·보정 내용은 [실행 기록](pilot/Pipeline_Run_20261117.md)을 따른다. 이 논문과 assistant 작성 사례는 개발용이며 최종 평가셋으로 사용하지 않는다. 코드 재현·독립 judge·조원 교차 검토를 수행한 결과가 아니다.

## 두 번째 논문: Smooth Action Chunking

[직접 점검](pilot/Smooth_Action_Inspection.md) 후 사전 고정한 22문항으로 실제 OpenRouter를 실행했다. [최초 지표·실패·별도 재읽기 결과](runs/smooth_action_20261117/evaluation_report.md), [문항별 대조](runs/smooth_action_20261117/answers_comparison.md)를 참고한다. 텍스트/이미지 입력 비교이며 Agent 우수성을 입증하는 실험이 아니다.

```bash
PYTHONPATH=src python -m paper_pipeline.evaluate
PYTHONPATH=src python -m paper_pipeline.evaluate --focus
PYTHONPATH=src python -m paper_pipeline.summarize_evaluation
```

`--focus`는 최초 오류를 확인한 뒤 세 문항만 다시 읽는 개발용 수정 확인이다. 최초 결과와 별도 저장한다. 성공 응답은 캐시되지만 입력·프롬프트가 달라지면 새 무료 API 호출을 사용한다.

## 일반 PDF의 종합 점검 (2026-11-19 갱신)

종합 프롬프트는 [prompts/](prompts/README.md)로 분리했고 BitFit/SQuAD/GLUE 전용 지시와 고정 지적 개수를 제거했다. 문제가 없으면 findings를 비워 반환할 수 있다. 제목은 입력 paper ID를 사용한다. 기존 실행 기록을 보존하려면 `--out`으로 별도 출력 폴더를 지정한다.

```bash
PYTHONPATH=src python -m paper_pipeline --pdf paper/my_paper.pdf --out runs/my_paper --parse-only
PYTHONPATH=src python -m paper_pipeline.synthesize --run runs/my_paper --out runs/my_paper_inspection --prepare-only
PYTHONPATH=src python -m paper_pipeline.synthesize --run runs/my_paper --out runs/my_paper_inspection
```

`--prepare-only`는 API를 호출하지 않고 완성 프롬프트와 schema를 `synthesis_prompt.json`에 저장한다. 실제 종합은 한 번 호출하며, 같은 모델로 성공한 시각 판독이 있으면 함께 사용하고 없으면 텍스트만 분석한다. Smooth Action 평가 실행의 이미지 응답은 별도의 평가 형식이므로 종합용 `results.json`으로 자동 변환되지 않는다.

**기존 종합 baseline의 실험 추출:** 종합 호출의 experiments 배열에 잠정 목록을 만든다. 새 Agent는 별도 목록 추출 후 실험별 독립 호출을 수행한다. 현재 HLAS/CALM의 구조화 정답 초안과 기존 예측을 대조한 개발용 발견 지표를 추가했다. 독립 사람 gold 검증은 아직 없다. 기존 evaluate CLI는 Smooth Action 전용이며 새 score_inventory CLI는 검토된 일대일 대응으로 전체 실험 발견 P/R/F1을 계산한다. 실행법과 한계는 data/EVALUATION_PROTOCOL.md를 따른다.
