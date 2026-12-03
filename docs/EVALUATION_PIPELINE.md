# 평가 파이프라인

[Agent 파이프라인](AGENT_PIPELINE.md) · [공통 평가 규약](../data/EVALUATION_PROTOCOL.md) · [기말 발표 범위와 확정 결과](../data/PRESENTATION_SCOPE.md)

평가는 저장된 PDF-only Agent 출력에서 시작한다. 정답 목록과 채점표는 평가에서 사용한다. 실험 발견은 일대일 대응표로 채점하고, 대응된 실험의 결과와 주장 연결은 별도 Judge가 판정한다. 재현 설정은 원문에서 작성한 설정 목록과 코드로 대조한다. 채점 기준이 개정되면 같은 Agent 출력으로 다시 평가할 수 있다.

```mermaid
flowchart TD
    Outputs["저장된 Agent 목록·실험별 JSON·문서 근거"] --> Align["실험 의미 대응 검토"]
    Gold["정답 실험 목록"] --> Align
    Align --> Metrics["추출 Precision · Recall · F1"]
    Align --> Judge["대응된 실험의 내용 판정"]
    Align --> Settings["재현 설정 대조 · Precision/Recall/F1"]
    Outputs --> Judge
    Rubric["논문별 채점표 + PDF 근거"] --> Judge
    Judge --> Summary["결과 · 역할 점수 및 미판정 범위"]
```

## 1. 실험 단위와 정답 기준

평가 사례 하나는 **논문에서 독립적으로 답할 수 있는 연구 질문과 비교 설계 하나**다. 같은 비교에서 측정한 지표, 표, 학습 곡선은 결과 또는 보조 자료로 묶는다. 별도의 질문을 검증하는 ablation, 일반화 평가, 다른 학습·평가 절차는 실험 경계를 다시 검토한다. 먼저 본문과 부록의 전체 목록을 검토하고, 그 다음 실험별 채점 조건을 작성한다.

- **핵심 결과**는 실험 질문에 직접 답하는 비교와 결론을 바꾸는 예외를 고른다. 값·단위·조건과 PDF 위치를 기록한다. 수치 판독과 독립 해석을 모두 요구하면 두 조건으로 나눈다.
- **주장 연결**은 실험이 검토하는 주장 또는 방법 선택, 근거 결과, 결론에 필요한 범위 제한을 고른다.
- **재현 설정**은 모델·데이터·학습·비교·평가 절차에 대해 PDF에서 확인할 수 있는 설정을 기록한다. 값, 단위, 적용 조건과 PDF 위치를 한 항목씩 적는다.

결과와 주장 연결 조건에는 통과 요건, 적용 실험, 원문 위치를 둔다. 작성 기준을 일관되게 적용하려면 같은 개발 사례를 두 사람이 독립 작성하고, 고정한 기준으로 사람과 Judge의 판정 차이를 확인한다. 발표용은 9편 50건이며 팀원 직접 작성·검토 실적은 따로 확인한다. [발표 범위](../data/PRESENTATION_SCOPE.md)

## 2. 입력과 파일 관계

| 입력 | 내용 |
|---|---|
| `data/<paper>/inventory_reference.json` | 정답 실험 ID, 비교 설계, 포함·분리·병합 이유, 원문 근거, PDF SHA-256 |
| `data/<paper>/evaluation_revised.jsonl` → `scorecard.json` | 개정 조건 원본과 Judge가 읽는 실험별 채점표. 조건마다 통과·감점 요건, 적용 실험과 근거 위치가 들어 있다. |
| `data/analysis_score_splits.json` | 발표용 9편에서 수치 판독과 결과 해석을 분리할 기존 조건 및 분리 사유. 기존 채점표와 결합해 별도 파일로 생성한다. |
| `data/<paper>/settings_reference.json` → `scorecard.json` | 9편의 원문 설정 정답. 공통 설정은 한 행에 쓰고 적용 실험을 연결한다. |
| `alignment.json` | 각 예측 ID를 대응한 정답 ID 또는 `null`(FP)에 연결하고, 매칭되지 않은 정답과 사유를 기록한다. |
| `runs/<run>/inventory.json` | Agent가 이번 실행에서 발견한 실험 목록 |
| `runs/<run>/experiments/*.json`, `document/manifest.json`, `stages/inventory.json` | 해당 실험의 생성 결과, 원문 대조용 텍스트·이미지 인덱스, 생성 모델 기록 |

[채점표 빌더](../scripts/build_scorecards.py)는 정답 목록과 개정 조건을 결합한다. 한 조건의 세부 적용 범위가 더 좁게 지정돼 있으면 그 범위를 사용한다. 어떤 평가 기능의 조건을 구성할 수 없는 사례는 `evaluation_exclusions.json`에 사유와 근거를 남겨 분모에서 제외한다.

## 3. 실험 목록 대응과 추출 점수

1. 검토자가 질문·비교 조건·평가 절차와 근거를 대조해 **예측 실험 하나당 최대 한 정답 실험**을 대응한다. 대응 검토 결과를 `alignment.json`에 작성한다. 이 과정은 추출 점수 계산기가 자동으로 수행하지 않는다.
2. 독립 설계 둘을 한 항목으로 병합하면 가장 명확한 한 설계만 대응하며, 나머지 정답은 FN으로 기록한다. 중복 예측이나 해당 설계로 볼 근거가 없는 예측은 FP다. 설계는 정확히 식별했지만 수치가 틀렸다면 발견 TP로 세고 내용 단계에서 감점한다.
3. [추출 점수 계산기](../src/paper_pipeline/score_inventory.py)는 PDF·정답·예측 해시, 모든 예측의 대응 여부, FN 사유, 일대일 조건을 검사한다. 전체 정답 목록이 불완전하거나 판본이 다르면 평가를 중단한다.
4. 코드로 `Precision = TP / (TP + FP)`, `Recall = TP / (TP + FN)`, `F1 = 2TP / (2TP + FP + FN)`을 계산한다. 정답은 있고 예측이 비면 Recall과 F1은 0, Precision은 미정이다.

## 4. 내용 판정과 점수

[Judge 실행기](../src/paper_pipeline/judge_scorecard.py)는 사용 가능한 분석이 있는 대응 실험마다 **한 번** [채점 프롬프트](../prompts/scorecard_judge_system.txt)를 요청한다. 해당 실험의 채점 조건, ID가 붙은 Agent 출력 부분, 채점 기준 위치와 Agent가 인용한 PDF 텍스트를 제공한다. 이미지 입력을 지원하는 Judge에는 Agent가 인용한 이미지 파일도 함께 제공할 수 있다. Judge는 생성 모델과 다른 무료 모델을 선택하며, 기록된 재평가에서는 `particle-ai/particle-1:free`에 `temperature=0`을 사용했다.

발표에 사용하는 결과 설명·주장 연결 점수는 Codex가 원문과 저장 출력을 같은 채점표로 직접 대조한 결과다. 12월 2일 비교에서는 최초 응답을 고정하고 재확인으로 분석 내용이 달라져 정답 실험과 대응된 경우를 직접 재판정했다. 실험 찾기와 설정은 코드가 점수를 집계한다. [최종 점수와 판정](../runs/targeted_recheck_20261202/comparison.json) · [12월 1일 채점 기록](../runs/presentation_eval_20261201/codex_review/review.md)

| Judge 판정 | 코드가 처리하는 점수 |
|---|---|
| `pass` | 1점. 필수 내용과 실제 Agent 인용을 충족해야 한다. |
| `missing`, `contradicted`, `unsupported` | 0점. 각각 필수 내용 누락, 원문과 모순, 뒷받침 인용 부족을 기록한다. |
| `review` 또는 개별 판정 검증 실패 | 해당 조건을 미판정으로 두고, 유효한 다른 조건의 판정은 보존한다. |

Judge는 출력 부분 ID, Agent가 붙인 출처, Judge가 원문에서 확인한 별도 출처, 판정 이유를 나눠 반환한다. 코드는 ID 존재 여부와 인용 연결을 점검한다. 세부 조건마다 미리 지정한 중대한 모순도 별도로 검사하며, 위반으로 확인된 조건은 0점으로 처리한다.

- **결과**는 실험별 적용 조건 충족률을 구하고 실험마다 같은 가중치로 평균한다.
- **논문 내 역할**은 주장과 결과의 핵심 연결이 성립하지 않으면 0점, 연결은 있으나 필수 세부 조건에서 실패하면 1점, 연결과 모든 필수 세부 조건을 충족하면 2점이다. 판정 결과에 따라 점수가 달라질 수 있는 경우 미판정으로 둔다.
- **Agent가 놓친 실험 또는 사용 가능한 분석이 없는 실험**은 적용되는 내용 점수에서 0점으로 처리한다. Judge 호출 또는 판정에 실패하면 미판정으로 남긴다. 미판정이 있으면 미확정 점수에 최저·최고점을 각각 대입한 범위를 보고한다.

발표용 9편의 수치·해석 분리 채점표에서는 두 요소가 함께 있는 결과 조건을 각각 1점으로 채점한다. 수치 판독은 지정한 값·지표·단위·조건·출처를 확인한다. 해석은 별도로 요구한 추세, 비교 범위, 통계적 유의성 또는 본문과 표의 불일치를 확인한다. 한 요소만 맞으면 1/2점이다. 두 요소가 없는 조건은 기존 0–1점이다. `end_to_end.analysis_reading`과 `end_to_end.analysis_interpretation`은 분리한 조건만 집계하며, `experiment_macro.analysis`는 분리한 두 조건과 기존 단일 조건을 모두 포함한 실험별 충족률의 평균이다. 점수 분모는 같은 버전끼리 비교한다.

`summary.json`의 `discovery`는 추출 지표이고, `experiment_macro`는 실험별 동일 가중 평균과 미판정 범위다. `end_to_end`에는 조건별 취득점과 확정·전체 분모가 있고, `available_agent_reports`는 실제 분석을 제출한 실험만 대상으로 한 보조 집계다. 판단 근거를 확인하려면 같은 출력 폴더의 실험 ID별 원시 판정 JSON을 열면 된다.

[설정 채점기](../src/paper_pipeline/score_settings.py)는 대응된 실험 안에서 이름·값·단위·적용 조건과 근거가 맞는 행에 한 번만 점수를 준다. 맞게 추출한 행은 TP, 중복·불일치 행은 FP, 놓친 정답 행은 FN이다. 전체 점수에는 놓친 실험의 정답과 잘못 발견한 실험에서 출력한 행도 포함한다. 대응된 실험만 계산한 보조 점수는 설정 추출을 실험 발견과 구분해 볼 때 사용한다.

## 5. 저장 결과 재채점

수치·해석 분리 채점표를 쓰려면 먼저 아래 명령으로 생성한 뒤 `--scorecard`에 `runs/scorecards_split/<paper>/scorecard.json`을 넘긴다.

```bash
PYTHONPATH=src python scripts/build_scorecards.py --split-analysis --out-dir runs/scorecards_split
```

아래는 기존 HLAS 실행 파일을 가진 환경에서 프로젝트 루트 기준으로 실행하는 예다. 다른 판본이나 다른 예측 목록을 채점하면 그 출력에 맞는 대응표를 준비한다.

```bash
RUN=runs/presentation_eval_20261201/hlas

# 추출 점수는 모델 호출 없이 계산
PYTHONPATH=src python -m paper_pipeline.score_inventory \
  --reference data/hlas/inventory_reference.json \
  --prediction "$RUN/inventory.json" \
  --alignment "$RUN/evaluation/alignment.json" \
  --manifest "$RUN/document/manifest.json" \
  --allow-draft --out runs/hlas_discovery_example.json

PYTHONPATH=src python -m paper_pipeline.score_settings \
  --run "$RUN" --reference data/hlas/inventory_reference.json \
  --alignment "$RUN/evaluation/alignment.json" \
  --scorecard data/hlas/scorecard.json --allow-draft \
  --out runs/hlas_settings_example.json

# 개정 채점표로 내용 판정과 집계
PYTHONPATH=src python -m paper_pipeline.judge_scorecard \
  --run "$RUN" --reference data/hlas/inventory_reference.json \
  --alignment "$RUN/evaluation/alignment.json" \
  --scorecard data/hlas/scorecard.json \
  --model particle-ai/particle-1:free \
  --allow-draft --out runs/hlas_scorecard_example
```

`--allow-draft`는 검토 전 자료에 대한 개발 점수를 허용한다. 완전한 정답 목록과 같은 판본의 해시는 계속 필요하다. Judge 실행 시에는 새 출력 경로를 지정해 이전 판정을 보존한다. 분석 모델이나 검색 정책을 비교할 때는 같은 정답 규칙·판본·Judge를 사용하고 개정 기준에 따른 점수 변화와 Agent 자체의 변화는 각각 표시한다.
