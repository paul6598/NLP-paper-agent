# 종합 프롬프트

- `synthesis_system.txt`: 논문과 무관한 분석 원칙, 실험 단위 정의, 근거·불확실성·출력 규칙.
- `synthesis_user.txt`: paper ID, 전체 추출 텍스트, 선택적으로 제공된 시각 관찰을 넣는 템플릿.
- 실행 시 완성 입력: 출력 폴더의 `synthesis_prompt.json`.

2026-11-19부터 종합 요청은 위 파일을 실제로 읽는다. 다른 시각 판독·평가 프롬프트는 아직 `src/paper_pipeline/pipeline.py`와 `evaluate.py` 안에 있다. 기존 실행 JSON에는 당시 프롬프트가 보존된다.

현재 `experiments`는 전체 텍스트를 받은 종합 호출 한 번에서 만들어지는 잠정 목록이다. 실험 질문/비교 단위로 묶도록 지시하지만, 별도 실험 발견·매칭·중복 제거 알고리즘이나 실험별 재탐색은 없다. 출력 완전성을 검증하지 않은 상태다.

시각 task는 사람이 정한 `visual_id`, `page`, `kind`, `question`, 선택적 `bbox`로 구성한 이미지 판독 요청이다. 실험 단위와 다르며, 하나의 표에 여러 실험이 있거나 하나의 실험에 여러 표·그림이 연결될 수 있다. task의 figure 번호가 실험 ID가 되는 것은 아니다.

일반화한 종합 프롬프트는 시각 판독이 없는 파싱 결과에도 사용할 수 있다. 이때 표·그래프 이미지를 읽었다고 주장하지 않도록 지시한다. 별도 출력 경로는 `--out`, 실제 호출 없이 입력 검토는 `--prepare-only`다. `--run`에는 파싱을 완료한 `document/manifest.json`과 `document/text.txt`가 있어야 한다.

```bash
PYTHONPATH=src python -m paper_pipeline.synthesize \
  --run runs/my_paper --out runs/my_paper_inspection --prepare-only

PYTHONPATH=src python -m paper_pipeline.synthesize \
  --run runs/my_paper --out runs/my_paper_inspection
```

텍스트·시각 관찰·프롬프트·JSON schema·생성 설정·PDF hash가 요청 캐시 키에 반영된다. 실제 논문 입력에 대한 성능은 별도 검토가 필요하며, 이 일반화만으로 자율 Agent나 독립적인 실험 추출기가 구현된 것은 아니다.

## 실험별 Agent (2026-11-19)

- `inventory_system.txt`: 실험 목록·근거 페이지 계획을 추출하는 첫 호출.
- `experiment_system.txt`: 단일 실험 분석과 다음 도구 선택. 재확인에도 같은 system을 사용하며, 이전 분석·도구 이력·추가 근거를 user 입력에 넣는다.
- 실제 요청은 Agent 출력의 `stages/*.json`에 저장한다.

위의 종합 프롬프트는 m+1 baseline용이다. Agent 실행에서는 종합 system을 쓰거나 마지막 LLM 조립 호출을 하지 않는다. 목록 추출과 페이지 단위 coverage 점검이 있어도 실험 누락·중복을 완전히 검증한 것은 아니다.
