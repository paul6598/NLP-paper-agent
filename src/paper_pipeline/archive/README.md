# 이전 개발 코드

| 모듈 | 용도 |
|---|---|
| `visual_baseline` | BitFit에서 페이지·좌표를 지정해 그림과 표를 읽는 초기 베이스라인 |
| `synthesize` | 초기 시각 판독 결과와 전체 텍스트를 한 번에 종합하는 단계 |
| `evaluate`, `summarize_evaluation` | Smooth Action Chunking의 고정 문항 평가와 결과 요약 |
| `judge_role` | 개정 채점표 도입 전 실험과 주장 연결만 평가한 Judge |
| `hybrid` | 표와 그림을 VLM으로 읽은 뒤 별도의 텍스트 모델로 분석하는 실험 버전 |

저장소 루트에서 실행한다. 초기 실험을 재현하려면 당시 PDF와 로컬 실행 기록이 필요하다.

```bash
PYTHONPATH=src python -m paper_pipeline.archive.visual_baseline --pdf paper/BitFit_ACL2022.pdf --parse-only
PYTHONPATH=src python -m paper_pipeline.archive.synthesize --run runs/my_paper --prepare-only
PYTHONPATH=src python -m paper_pipeline.archive.evaluate --help
PYTHONPATH=src python -m paper_pipeline.archive.judge_role --help
PYTHONPATH=src python -m paper_pipeline.archive.hybrid --help
```

기존 모듈 명령도 호환 진입점에서 동작한다. 최신 PDF 분석 및 채점은 프로젝트 [README](../../../README.md)를 따른다. 정리 전 개발 문서와 평가 기록은 [이전 커밋](https://github.com/paul6598/NLP-paper-agent/tree/52cd387)에 있다.
