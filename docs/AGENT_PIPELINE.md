# Agent 파이프라인

[평가 파이프라인](EVALUATION_PIPELINE.md) · [프로젝트 실행 안내](../README.md)

입력은 분석할 논문 PDF 한 편이다. 출력은 사람이 읽는 `inspection.md`와 실험별 설계·결과·재현 설정·출처를 담은 JSON이다. 파싱, 근거 검색과 보고서 조립은 코드가 맡고, 실험 발견과 해석에는 VLM을 사용한다.

```mermaid
flowchart TD
    PDF["논문 PDF"] --> Parse["로컬 PDF 파싱"]
    Parse --> Inventory["VLM 1회 · 실험 목록 및 근거 후보 추출"]
    Inventory --> Merge["실험 후보 검사·병합 및 ID 부여"]
    Merge --> Analyze["VLM · 실험별 분석"]
    Analyze -->|추가 근거가 필요하고 한도가 남음| Tools["검색 · 페이지 읽기 · 이미지 확대"]
    Tools -->|같은 실험에 추가 근거 제공| Analyze
    Analyze -->|종료 또는 더 진행할 수 없음| Save["실험별 JSON 저장"]
    Save --> Build["코드로 논문 전체 보고서 조립"]
```

## 1. PDF 파싱

[파서](../src/paper_pipeline/pipeline.py)는 PyMuPDF로 PDF를 읽고, 페이지마다 텍스트 블록과 144 DPI 페이지 이미지를 만든다. 페이지 번호는 PDF 파일 안의 순서대로 1부터 센다. 표·그림은 텍스트 추출 결과와 페이지 이미지로 접근한다.

- `p009_b003`은 PDF 9쪽의 텍스트 블록 ID다. 블록에는 위치 좌표와 내용이 있다.
- `image:page_009`는 PDF 9쪽 전체 이미지에 붙이는 근거 ID다.
- `document/manifest.json`에는 PDF SHA-256, 페이지 크기, 텍스트 블록과 이미지 경로·해시가 들어 있다. `document/text.txt`에서도 페이지와 블록 ID를 대조할 수 있다.

다단 편집의 문장 순서나 표의 셀 위치가 텍스트에서 뒤섞일 수 있다. 이미지가 제공되는 분석 단계에서 표·그림의 배치도 함께 확인할 수 있다.

## 2. 실험 목록 추출 · VLM 1회

[목록 프롬프트](../prompts/inventory_system.txt)는 전체 PDF **텍스트**에서 독립적인 질문과 비교 설계를 찾고, 각 실험의 근거를 페이지 단위로 계획한다. 모델은 논문 개요와 한계 외에 다음 정보를 실험마다 반환한다.

| 항목 | 용도 |
|---|---|
| `question`, `comparison` | 연구 질문과 무엇을 무엇과 비교했는지 |
| `design` | 비교를 소개하는 블록 `anchor_id`, 같은 블록에 놓인 독립 설계 구분값 `separate_comparison`, 비교 조건·평가 대상·절차 |
| `evidence_ids` | 목록에서 해당 실험을 식별한 텍스트 블록 |
| `result_evidence` | 결과와 보조 자료의 이름·구분·페이지. 예를 들어 결과 표는 `outcome`, 같은 비교의 학습 곡선은 `supporting_view` |
| `setup_pages`, `visual_pages` | 재현 설정을 확인할 텍스트 페이지와 이미지로 보낼 후보 페이지 |

[Agent 코드](../src/paper_pipeline/agent.py)가 근거 ID와 페이지 범위를 검증한다. 이후 `anchor_id`와 `separate_comparison`이 같은 후보를 합친다. 별도 비교 표기가 없는 후보를 절 단위로 합치려면 비교 조건, 평가 대상, 정규화된 수행 절차가 모두 같아야 한다. 보조 자료만 있는 후보는 비교 조건과 평가 대상이 일치하는 실험이 하나일 때 그 실험에 연결한다. 연결이 결정되지 않은 자료는 `unattached_supporting_evidence`에 보관한다.

병합 후 `E001`부터 ID를 부여하고 `inventory.json`을 저장한다. `coverage_audit.json`에는 어느 실험에도 연결되지 않은 표·그림 참조 페이지, 동일 질문이나 설계가 의심되는 쌍, 병합된 후보 수를 기록한다. 이 점검은 텍스트와 페이지 단서에 의존하므로 목록의 완전성은 평가 단계에서 확인한다.

## 3. 실험별 분석 · VLM n회

`n`은 최종 목록의 실험 수다. [실험 분석 프롬프트](../prompts/experiment_system.txt)에 해당 실험 정의, 논문 개요, 목록 근거·결과·설정 페이지의 텍스트, 선택한 페이지 이미지를 넣는다. 초기 이미지는 실험당 기본 3장까지 제공하고 결과 페이지 이미지를 우선한다.

| 응답 필드 | 담는 정보 |
|---|---|
| `conditions`, `summary`, `key_results` | 실제 비교 조건, 실험 요약, 주요 결과 |
| `metrics`, `metric_results[]` | 지표 이름 목록 및 지표별 결과와 출처 |
| `findings[]` | 관찰 내용, 해석, 유형, 출처 |
| `claim_links[]` | 논문의 주장이나 방법 선택, 해당 실험 결과, 근거가 뒷받침하거나 제한하는 범위와 출처 |
| `settings[]` | 명시된 설정별 이름, 값, 단위, 적용 변형·단계, 출처 |
| `unresolved`, `next_action` | 미해결 사항과 다음 도구 요청 또는 종료 |

재현 설정은 논문 안에서 확인된 모델·데이터·학습·비교·평가 설정을 프로그램이 대조할 수 있는 단위로 나눈다. 예를 들어 학습률과 배치 크기는 각각 한 줄로, 변형마다 학습률이 다르면 값과 변형을 줄마다 연결한다. 근거가 부족한 경우 `unresolved`에 확인 범위를 기록한다.

## 4. 추가 탐색 · VLM r회

| 요청 | 코드의 동작 |
|---|---|
| `finish` | 현재 실험을 종료한다. |
| `search_paper` | 아직 제공하지 않은 텍스트에서 키워드로 검색해 최대 3쪽을 전달한다. |
| `read_pages` | 지정한 1–3쪽의 텍스트와 전체 이미지를 추가한다. 같은 쪽의 텍스트가 이미 주어졌어도 처음 받는 이미지라면 전달한다. |
| `zoom` | 각 축을 0–1000으로 정규화한 좌표로 지정한 영역을 잘라 220 DPI 이미지를 만든다. |

도구가 새 근거를 찾으면 직전 분석과 도구 기록을 포함해 **같은 실험만** 다시 분석한다. 결과나 설정이 비어 있고 목록에 그 필드의 미열람 이미지가 남으면 코드도 추가 읽기를 요청할 수 있다. 기본 한도는 논문당 2회, 실험당 1회다. 초기 목록은 최대 24개를 허용하며, 초과 시 목록을 보존하고 분석을 중단한다. 실행 옵션은 `--max-rechecks`, `--per-experiment-rechecks`, `--max-images`, `--max-experiments`, `--analysis-workers`다.

일반 실행은 **목록 1회 + 실험별 n회 + 도구 실행 후 재분석 r회**로 진행된다. PDF 파싱과 도구 실행, 보고서 조립은 로컬 작업이다. 중간 실패나 캐시 사용 때문에 실제 API 요청 수는 달라질 수 있다.

## 5. 저장과 재현

| 산출물 | 확인할 내용 |
|---|---|
| `inspection.md` | 논문 개요, 실험 목차, 비교 설계·절차, 핵심 결과, 주장 연결, 해석 범위, 재현 설정, 추가 확인 사항 |
| `inspection.json` | `paper_id`, `inventory`, 실험별 처리 기록 `experiments`, 전체 `run_status` |
| `experiments/E001.json` 등 | 실험 정의, 결과·설정·인용, 처리 상태, 제공한 텍스트 페이지와 이미지, 도구 이력 |
| `stages/*.json` 및 `calls/*.json` | 논리 단계별 실제 프롬프트·응답과 요청 캐시. `run_status.json`에서 논리 호출과 실제 요청·캐시 사용 횟수를 확인한다. |

Markdown은 저장된 분석 JSON에서 코드가 만든다. 실제 인용에 쓰인 블록과 이미지 ID는 JSON에서 확인할 수 있다.

모델 기본값은 OpenRouter의 `nvidia/nemotron-3.5-super-vl:free`다. 목록과 실험 분석의 요청은 `temperature=0`, `max_tokens=10000`을 사용한다. PDF 해시와 프롬프트·모델·이미지·생성 설정을 포함한 요청이 같고 같은 출력 폴더에 성공 응답이 있으면 재사용한다. 새 호출을 비교할 때는 이러한 조건을 고정한다.

`finished`는 응답 형식과 실험 ID, 제공된 근거 ID가 검증되고 처리 흐름이 종료됐다는 상태다. 수치와 해석의 정확성은 별도 채점에서 확인한다. 실험의 도구 요청이나 인용 검증에 실패해도 부분 결과와 사유를 저장한다. 인용 검증 실패 분석은 Markdown 본문에서 숨긴다.

```bash
PYTHONPATH=src python -m paper_pipeline.agent \
  --pdf paper/my_paper.pdf --out runs/my_paper_agent

# 저장된 inspection.json으로 Markdown만 다시 만들기
PYTHONPATH=src python -m paper_pipeline.report --run runs/presentation_eval_20261201/attention
```

최신 Transformer 실행에서는 `newstest2014` 번역 테스트와 `newstest2013` 절제 실험을 구분했다. 어텐션 헤드 수 결과는 여러 절제 조건이 묶인 항목에 들어 있다. [Transformer 보고서](../runs/presentation_eval_20261201/attention/inspection.md)
