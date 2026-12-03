# 논문 실험 분석 Agent

논문 PDF 한 편에서 비교 설계별 실험을 찾고, 핵심 결과와 해석 범위, 재현 설정을 정리한다. [Transformer 보고서](runs/targeted_recheck_20261202/attention/inspection.md)와 [기말 발표 자료](Final_Experiment_Analysis_Agent_Draft.pptx)에서 출력 예시를 확인할 수 있다.

## 실행

프로젝트 루트에서 Python 3.10 이상과 분석할 PDF를 준비한다. OpenRouter 키는 환경 변수 `OPENROUTER_API_KEY` 또는 루트의 로컬 `api.key`에서 읽는다.

```bash
python -m pip install -r requirements.txt
PYTHONPATH=src python -m paper_pipeline.agent \
  --pdf paper/my_paper.pdf --out runs/my_paper_agent
```

실험 목록을 한 번 추출하고, 발견한 실험마다 텍스트와 관련 페이지 이미지로 최초 분석한다. 최초 분석을 모아 주요 결과의 표·그림이나 불일치가 구체적인 요청을 먼저 재확인한다. 추가 호출은 기본 논문당 2회, 실험당 1회이며, 새 근거를 인용한 부분 수정만 적용한다. `--max-rechecks 0`으로 끌 수 있다. 기본 실험 수 상한은 24개다. `--max-experiments`로 상한을, `--analysis-workers`로 최초 실험 분석의 동시 실행 수를 지정할 수 있다.

| 출력 | 내용 |
|---|---|
| `inspection.md` | 먼저 열 보고서. 논문 개요, 실험 목차, 핵심 결과, 주장 연결, 해석 범위, 재현 설정 |
| `inspection.json` | 지표별 결과, 설정값·적용 범위, 근거 ID, 탐색 기록 |
| `inventory.json` | 분석 단계가 발견한 비교 설계와 관련 페이지 |
| `stages/`, `experiments/`, `run_status.json` | 요청·응답, 실험별 결과, 호출·캐시 및 실패 상태 |

보고서는 추가 모델 호출 없이 만들고, 실행이 부분 완료되면 남은 상태도 표시한다. 저장된 결과를 다시 렌더링하려면 다음 명령을 쓴다.

```bash
PYTHONPATH=src python -m paper_pipeline.report --run runs/targeted_recheck_20261202/attention
```

단계별 모델 입력과 저장 구조는 [Agent 파이프라인](docs/AGENT_PIPELINE.md)에 있다.

## 평가

- [평가 파이프라인](docs/EVALUATION_PIPELINE.md)
- [평가 데이터와 논문 출처](data/README.md)
- [평가 규약과 재채점 명령](data/EVALUATION_PROTOCOL.md)
- [발표용 9편의 평가 범위와 최종 결과](data/PRESENTATION_SCOPE.md)
- [12월 1일 최초 평가와 Codex 직접 채점 내역](runs/presentation_eval_20261201/codex_review/review.md)
- [기말 실행 계획](Final_Execution_Plan.md)

논문 정답과 채점 기준은 `data/`에 있다. [발표용 실행](runs/targeted_recheck_20261202/)에는 9편의 보고서, 분석 JSON, 논문별 채점 결과가 있다. 이전 실행은 `runs/presentation_eval_20261201/` 및 `runs/archive/`에서 확인할 수 있다. 원문 PDF, API 키, 렌더링 이미지, 원시 모델 요청·응답은 로컬에 보관한다.

현재 파이프라인은 `src/paper_pipeline/`, 프롬프트는 `prompts/`에 있다. 초기 시각 판독·종합·진단 평가 코드는 [아카이브](src/paper_pipeline/archive/README.md)에 있다.

```bash
PYTHONPATH=src python -m unittest discover -s tests
```
