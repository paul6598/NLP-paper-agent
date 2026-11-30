# PR 배포 범위와 로컬 원문 복원

## 추가만 하는 Draft PR

저장소 루트에 `NLP_QA/`를 추가한다. 기존 `data/`, 코드, 프롬프트, 평가 규약을 수정하지 않는다. `NLP_QA/data/audio`는 고정 상류 커밋의 보관 사본이며 현재 팀 데이터의 교체본이 아니다.

10편의 QA 60문항, 저장소 형식 63 checks/66 criteria, 원천 주석, 표 발췌 13개, 출처·검수 기록 및 로컬 재생성 코드를 배포한다. 모두 assistant 초안이다. 새 9편의 `coverage_complete=false`와 인간 검수·Judge 미실행 상태를 유지한다.

## 공개하지 않는 파일

상류 `.gitignore`와 README의 원문 로컬 관리 정책에 맞춰 **모든 PDF, SVG 원본 그래프, LaTeX 원문 조각**을 제외한다. 저작권 허락이나 재배포 가능성을 일괄 추정하지 않는다. API 키·환경 파일·캐시·임시 PR 작업 파일도 포함하지 않는다.

`delivery_manifest.json`은 배포 파일의 SHA-256과 제외한 원문 파일의 경로·SHA-256을 기록한다. `corpus/*/paper.json`, `assets.json`, `asset_specs.json`에 판본 고정 PDF URL과 그림 출처·아카이브 멤버·처리 방식이 있다. 표 CSV는 지정 행·열의 주석자 전사본이며 전체 표 추출 정답이 아니다.

PDF 링크와 일부 그림 링크는 **원문 복원 전에는 로컬에서 열리지 않는다.** 원격 PDF 페이지 링크로 근거를 확인할 수 있다. `prepare.py`와 `build.py`도 원문 복원 전에는 실행할 수 없다. 그림을 대체 생성하거나 다른 판본 PDF로 해시를 맞춘 척하지 않는다.

## 검증과 복원

저장소 루트에서 다음 검사는 원문 없이 실행할 수 있으며 API·모델을 호출하지 않는다.

```bash
python3 NLP_QA/tools/delivery.py
```

배포 파일 해시, 문항 수, 입력/정답 분리, 체크/기준 수, scorecard 매핑과 해시 결합을 검사하고 원문 파일 누락 수를 별도로 보고한다. 이것은 원문 의미 검증이나 상류 validator 실행이 아니다.

원본 로컬 `NLP_QA` 폴더가 있으면 다음 명령으로 배포에서 제외한 파일만 복원할 수 있다. 원본과 대상은 서로 다른 폴더여야 한다.

```bash
python3 NLP_QA/tools/delivery.py --restore-from /path/to/original/NLP_QA
python3 NLP_QA/tools/delivery.py --require-local-sources
PYTHONDONTWRITEBYTECODE=1 python3 NLP_QA/prepare.py
```

복원은 복사 전에 원본 파일들의 해시를 전부 확인한다. 대상에 이미 다른 내용의 파일이 있으면 중단하며 덮어쓰지 않는다. 네트워크 다운로드·도구 설치·논문 코드 실행은 하지 않는다. 원본 폴더가 없다면 출처 명세를 따라 원문을 별도로 확보해야 하며, helper가 arXiv에서 자동 다운로드하는 것은 아니다. inline SVG는 네임스페이스 보완 이력이 있어 단순 URL 저장만으로 저장본 해시와 같지 않을 수 있다.

원본 파일을 복원한 다음에만 README의 로컬 재생성 절차를 사용할 수 있다. `data/*/paper.pdf` 경로는 `NLP_QA/` 내부 상대 경로다. 상류 Agent에 사용할 때는 예를 들어 저장소 루트에서 `--pdf NLP_QA/data/bert/paper.pdf`를 지정한다. 정답·인벤토리·문항은 생성 모델 입력에서 제외한다.

`AUDIT.md`, `validation.json`, `audit_receipt.json`은 원본 로컬 자료 검수 기록으로 보존한다. 배포 준비 중 README·도구·포장 명세가 추가되었지만 의미 주석과 기존 감사 대상 파일은 변경하지 않았다. 복원·재생성이 의미적 재검수나 인간 합의를 자동으로 추가하지는 않는다.
