# 논문 실험 분석 Agent

논문 PDF 한 편에서 비교 설계별 실험을 찾고, 핵심 결과와 해석 범위, 재현 설정을 정리한다. [Transformer 시연 보고서](runs/attention_is_all_you_need_demo/inspection.md)와 [기말 발표 초안](Final_Experiment_Analysis_Agent_Draft.pptx)에서 출력 예시를 확인할 수 있다.

## 실행

프로젝트 루트에서 Python 3.10 이상과 분석할 PDF를 준비한다. OpenRouter 키는 환경 변수 `OPENROUTER_API_KEY` 또는 루트의 로컬 `api.key`에서 읽는다.

```bash
python -m pip install -r requirements.txt
PYTHONPATH=src python -m paper_pipeline.agent \
  --pdf paper/my_paper.pdf --out runs/my_paper_agent
```

실험 목록 추출 1회, 발견한 실험별 분석 1회, 필요시 추가 탐색과 재분석을 수행한다. 최초 분석에 텍스트와 관련 페이지 이미지를 제공한다. 추가 검색·읽기·확대는 기본 논문당 2회, 실험당 1회까지 실행하며 `--max-rechecks 0`으로 끌 수 있다. 기본 실험 수 상한은 12개다. 상한을 넘으면 처리 상태를 보고하며, 더 긴 논문에는 `--max-experiments`로 한도를 지정할 수 있다.

| 출력 | 내용 |
|---|---|
| `inspection.md` | 먼저 열 보고서. 논문 개요, 실험 목차, 핵심 결과, 해석 범위 |
| `inspection.json` | 지표별 결과, 설정값·적용 범위, 근거 ID, 탐색 기록 |
| `inventory.json` | 분석 단계가 발견한 비교 설계와 관련 페이지 |
| `stages/`, `experiments/`, `run_status.json` | 요청·응답, 실험별 결과, 호출·캐시 및 실패 상태 |

보고서는 추가 모델 호출 없이 만들고, 실행이 부분 완료되면 남은 상태도 표시한다. 저장된 결과를 다시 렌더링하려면 다음 명령을 쓴다.

```bash
PYTHONPATH=src python -m paper_pipeline.report --run runs/attention_is_all_you_need_demo
```

## 평가

- [평가 데이터와 논문 출처](data/README.md)
- [평가 규약과 재채점 명령](data/EVALUATION_PROTOCOL.md)
- [논문별 재채점 결과](data/SCORECARD_RESULTS_20261130.md)
- [기말 실행 계획](Final_Execution_Plan.md)

논문 정답과 채점 기준은 `data/`에 있다. 원문 PDF, API 키와 로컬 원시 응답은 작업 환경에서 관리한다. 이전 실행의 원시 판정을 가리키는 링크는 해당 파일을 가진 작업 환경에서 열 수 있다.

현재 파이프라인은 `src/paper_pipeline/`, 프롬프트는 `prompts/`에 있다. 초기 시각 판독·종합·진단 평가 코드는 [아카이브](src/paper_pipeline/archive/README.md)에 있다.

```bash
PYTHONPATH=src python -m unittest discover -s tests
```
