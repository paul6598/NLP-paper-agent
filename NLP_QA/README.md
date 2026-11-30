# 논문 정합성 평가 QA 세트 — 저장소 연동 초안

## 현재 상태

2026-11-30 작성. 선정한 **10편**, 별도 정합성 진단 **60문항**, 프로젝트 형식 **63개 check / 66개 채점 기준**을 준비했다. 주장의 논리적 일관성과 실험 결과의 연결을 평가하며, 논문 전체에 accept/reject 또는 품질 등급을 부여하지 않는다.

참조 구현은 [paul6598/NLP-paper-agent](https://github.com/paul6598/NLP-paper-agent)의 커밋 **`ed5d1644460571373d4bea15517b0d42ccfa8778`**다. 이후 저장소 변경까지 자동 호환을 보장하지 않는다. PR 배포본은 이 `NLP_QA/` 디렉터리만 추가하며 기존 팀 데이터를 변경하지 않는다.

**GitHub 배포본에는 원문 PDF·그래프·LaTeX를 포함하지 않는다.** 아래의 저장·검증 완료 기록은 원본 로컬 작업에 대한 기록이다. 새 clone에서 원문 파일은 없는 상태이며, 재생성 전에 [배포 및 복원 안내](DISTRIBUTION.md)를 따라야 한다. `validation.json`과 감사 영수증은 새 clone에서 실행한 검증 결과가 아니다.

**중요:** 새로 작성한 9편의 실험 목록은 선정 사례이지 전수 인벤토리가 아니다. `coverage_complete=false`를 유지했다. 이 상태에서 전체 실험 발견 Precision/Recall/F1이나 그에 의존하는 end-to-end 점수를 계산하면 안 된다. 기존 `audio` 자료의 `true`는 상류 저장소의 초안 상태를 보존한 것으로, 이 작업에서 인간 전수 검증을 추가했다는 뜻이 아니다.

모든 새 산출물은 이 폴더 안에 있다. 상위의 기존 `papers/`, `glossary.md`, 설정은 수정하지 않았다.

[검수 기록](AUDIT.md): 별도 assistant 세션이 60문항을 원문과 대조해 2건을 수정했다. BAT의 MAE 역축과 FlashAttention의 시간/메모리 패널별 조건을 보완한 뒤 원천·파생 자료의 일치를 확인했다. 인간 합의 정답으로 승격한 것은 아니다.

## 논문

| 프로젝트 ID | 판본 | 분야 | 프로젝트 check 수 | 수록 실험 수 |
|---|---|---|---:|---:|
| bat | 2402.01591v4, BAT | 공간 오디오 | 6 | 2 |
| dspast | 2509.13927v2, DSpAST | 오디오 표현 | 6 | 2 |
| owl | 2509.26140v1, OWL | 기하 감독·공간 추론 | 6 | 2 |
| aura | 2611.13687v1, AURA | 오디오–언어 정렬 | 6 | 2 |
| audio | 2602.16334v1, Spatial Audio QA on Dynamic Source Movements | 동적 오디오 | 9 | 2 |
| bert | 1810.04805v2, BERT | 언어 이해 | 6 | 2 |
| resnet | 1512.03385v1, Deep Residual Learning | 영상 인식 | 6 | 1 |
| linear | 2205.13504v3, Are Transformers Effective for Time Series Forecasting? | 시계열 | 6 | 2 |
| rainbow | 1710.02298v1, Rainbow | 강화학습 | 6 | 2 |
| flash | 2205.14135v2, FlashAttention | GPU 시스템 | 6 | 2 |

`audio`는 `corpus/motion/`에 대응한다. 나머지 프로젝트 ID와 corpus key는 같다. 저장·검토 판본은 표에 고정했다. 최신판 추적 작업이 아니므로 새 arXiv 판본 확인·교체는 수행하지 않았다.

## 1. 프로젝트 주 평가용: PDF-only

`data/<paper>/`는 참조 저장소의 다음 형식에 맞춘 채점 자료다.

- `paper.pdf`: 실제 로컬 PDF. `metadata.json`과 `inventory_reference.json`에 SHA-256 결합.
- `inventory_reference.json`: 실험 질문·비교 조건·단위·프로토콜·경계 근거. 새 9편은 **불완전 목록**.
- `evaluation_revised.jsonl`: 현재 채점용 질문과 정답 요건. `kind`는 `analysis`, `claim_link`, `settings`.
- `evaluation_draft.jsonl`: 동일 선정 요건의 초안 형식. 별도 독립 주석이 아니다.
- `scorecard.json`: 기준별 `pass_if`, `zero_if`, PDF 페이지·출처, 실험 대응을 가진 Judge 입력.
- `metadata.json`: `assistant_draft`, `human_reviewer=null`, `candidate_not_frozen` 등 상태.

**생성 모델에는 PDF만 제공한다.** check, 기준, 실험 수, 실험 ID, 원문 위치, 아래의 진단 명제는 모두 정답 누출을 유발할 수 있으므로 생성 프롬프트에 넣지 않는다. `dataset/pdf_only.jsonl`은 PDF 경로만 가진 목록이다.

`audio`의 6개 JSON/JSONL 파일은 위 상류 커밋에서 그대로 가져왔다. 로컬 PDF 해시는 상류 값 `3884323c4cdd8736f9651a07c0cca3cb6cd262ba2e92c9ed509982ac5a78efaf`와 일치한다. 9 checks/12 criteria가 보존되어 있다. 이번 60문항 진단을 상류 `audio`의 기존 정답을 대체하는 용도로 쓰지 않는다.

프로젝트로 옮길 때는 새 **9개 data 하위 폴더**를 충돌 여부 확인 후 프로젝트 루트의 `data/`로 복사한다. `audio`는 기존 팀 작업을 덮어쓰지 말고, 참조 커밋과 현재 팀 데이터의 차이를 먼저 확인한다. 이 폴더의 `data/EVALUATION_PROTOCOL.md`는 상류 규약의 고정 사본이며 로컬 메모로 덮어쓴 버전이 아니다.

프로젝트 환경이 이미 준비된 경우의 PDF-only 실행 예:

```bash
PYTHONPATH=src python -m paper_pipeline.agent \
  --pdf data/bert/paper.pdf --out runs/qa_bert
```

이 명령은 **여기서 실행하지 않았다.** API 호출·모델 실행·의존성 설치·키 설정은 수행하지 않았다. 새 9편은 전수 인벤토리 작성 및 인간 검수 전이므로 `--allow-draft`만 붙여 발견 지표를 산출하려 해서는 안 된다. 해당 옵션은 미검토 자료를 허용하는 것이지 불완전 목록을 완전하게 만드는 옵션이 아니다.

## 2. 별도 보조 태스크: 명제–증거 정합성 60문항

이 태스크는 프로젝트의 PDF-only 주 평가와 다르다. 질문을 모델에 직접 제공하는 **지정 명제 진단**이다.

- `dataset/questions.jsonl`: 질문·검증 명제·논문·PDF. 정답이나 `origin`을 포함하지 않음.
- `dataset/gold.jsonl`: 정답, 이유, 레이블, 주석 출처, 근거 ID. **채점자 전용**.
- `dataset/evidence.jsonl`: 출처 위치·원문 파일·해시를 가진 근거 사전. 표 CSV는 발췌본이며 전수 표 추출 정답이 아님.
- `dataset/papers.jsonl`: 논문 메타데이터와 짧은 검토 의견. 의견은 **생성 입력에서 제외**.
- `dataset/stats.json`: 분포와 문항 수.
- [REVIEW.md](REVIEW.md): 사람이 읽는 60문항·답변·근거 카드. 정답이 노출되므로 모델 입력에 넣지 않는다.

레이블은 지정한 명제에 대한 `supported` 30개, `contradicted` 20개, `insufficient` 10개다. `insufficient`는 명제를 입증할 정보·실험 통제가 부족하다는 뜻이며 틀렸음이나 논문 저품질의 동의어가 아니다. 축은 table 12개, figure 8개, logic 30개, quality 10개다. 축은 대표 분류로 여러 축에 걸칠 수 있다.

저자 주장 의역은 20개, 평가자가 구성한 명제는 40개다. **구성한 거짓 명제를 논문 자체의 모순으로 세면 안 된다.** 실제 내부 서술–표 불일치 사례와, 비교 조건·단위·인과 해석을 일부러 바꾼 오류 검출 사례를 구분했다. `origin`은 이를 검수하기 위한 gold 필드로 생성 모델에 공개하지 않는다.

문항 순서는 seed 41로 섞었지만 레이블 균형 테스트 세트는 아니다. 동일 논문·표를 공유하는 문항이 있으므로 train/test를 문항 무작위 분할하지 않는다. 개발·테스트를 나누려면 **논문 단위**로 분리하고 정답 및 원문 접근 이력을 통제한다. 기존 4편은 이미 해설에 사용되었고 `audio`도 팀 정답이 존재하므로 blind test라고 부르지 않는다.

## 표와 그래프

원문에서 발췌한 **표 13개**와 **그림 8개**를 저장했다. [자산 출처 명세](assets.json)에 원래 URL/소스 파일, 처리 방식, PDF 위치, 해시를 기록한다. 표는 지정 행·열만 한국어 주석자가 전사한 것이며 표 전체의 추출 정확도 측정용 gold는 아니다.

그래프는 재제작하거나 생성하지 않았다. 원문 HTML의 SVG 또는 arXiv 소스 아카이브의 그래프 PDF다. DSpAST와 BERT의 inline SVG에는 저장 파일로 읽히도록 XML 네임스페이스만 보완했다. 브라우저·글꼴·foreignObject 지원에 따라 표시가 달라질 수 있으므로 **시각 QA의 최종 근거는 판본 고정 원문 PDF**다. `source_url#page=N`과 페이지 인용을 함께 사용한다.

OWL과 동적 오디오 논문에는 이번 선별 항목에 적합한 성능 그래프 대신 표를 사용했다. OWL의 데이터 분포나 방법 도식을 실험 성능 그래프로 대체하지 않았다. DSpAST Fig.2는 학습된 게이트의 분석 그래프로, 그 자체를 인과적 특징 중요도 실험이라고 보지 않는다.

## 재생성과 검증

```bash
PYTHONDONTWRITEBYTECODE=1 python3 NLP_QA/prepare.py
```

프로젝트의 `Paper` 폴더에서 실행하는 로컬 재생성 명령이다. Python 표준 라이브러리만 사용하며 결과는 `NLP_QA/` 안에 쓴다. 네트워크·LLM·논문 학습 코드를 실행하지 않는다.

편집 원천은 `annotations.psv`, `annotations-more.psv`다. 원문 재검토 없이 일괄 생성으로 정답을 늘리지 않는다. `prepare.py`는 corpus의 전사 자료, 프로젝트 호환 형식, 사람이 읽을 카드, 분포를 재생성한다. 상류 audio gold는 변경하지 않는다. `tools/pdf_index.py`는 **이번 PDF들의 페이지 순서와 제한적인 문자열을 읽는 보조 도구**이지 범용 PDF/OCR·수식·표 파서가 아니다.

[validation.json](validation.json)은 로컬 스키마, 파일 존재, PDF SHA-256, 페이지 범위, 기준 ID/매핑, scorecard–원본 정답 간 해시를 검사한 결과다. **상류 validator/Judge 실제 실행의 성공이나 의미적 정답의 보증이 아니다.** 현재 환경의 Python에는 상류 검증기에 필요한 PyMuPDF가 없어 상류 프로그램은 실행하지 않았다. 의미·페이지·수치는 원문과 별도로 대조했다.

### 남아 있는 검수

1. 새 9편의 본문·부록 전체를 대상으로 독립 실험 목록을 완성하고 merge/split 근거를 팀원이 합의한다.
2. 정답이 보이지 않는 상태에서 팀원 2인이 선정 기준·수치·페이지를 독립 작성하고 조정한다. `assistant_draft`를 자동으로 인간 합의 라벨로 승격하지 않는다.
3. 판본·기준·실험 대응을 고정하고, 같은 Agent 출력에 대한 사람–Judge 일치율을 측정한다.
4. 실제 모델·Judge 비용 및 API 실패를 기록한다. 논문 등급이나 accept/reject로 확장하지 않는다.

원문 PDF와 그래프의 저작권·제3자 자료 이용 조건은 각각 별도다. 이 로컬 작업은 공개 재배포 라이선스 확인을 대체하지 않는다.
