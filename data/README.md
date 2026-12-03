# 평가 데이터

기말 발표는 논문 9편의 실험 50건을 평가한다. 아래 표는 개발용 자료를 포함한 전체 13편의 출처와 기본 채점표를 담고 있다. [발표 범위, 읽기 자료와 최종 결과](PRESENTATION_SCOPE.md) · [12월 1일 집계](SCORECARD_RESULTS_20261201.md) · [11월 30일 집계](archive/SCORECARD_RESULTS_20261130.md)

## 논문과 기준 판본

| 논문 | 실험 | 원문 | 채점표 |
|---|---:|---|---|
| Domain Adaptation of VLM | 9 | [arXiv v2](https://arxiv.org/pdf/2505.13860v2) | [JSON](adapt/scorecard.json) |
| Spatial Audio QA | 3 | [arXiv v1](https://arxiv.org/pdf/2602.16334v1) | [JSON](audio/scorecard.json) |
| CALM | 13 | [arXiv v1](https://arxiv.org/pdf/2305.02195v1) | [JSON](calm/scorecard.json) |
| Player-aware EPV | 11 | [Hudl 공개 원문](https://static.hudl.com/craft/performance-insights-research-stage/2026/Player-aware-EPV-Separating-Skill-from-Tactical-Context-in-Possession-Value-Lee-Hong-Cho-Jeong-Prifti-Bauer-Ko.pdf?v=1795099008) | [JSON](epv/scorecard.json) |
| HLAS | 3 | [arXiv v2](https://arxiv.org/pdf/2110.00044v2) | [JSON](hlas/scorecard.json) |
| InternVideo2 | 22 | [arXiv v4](https://arxiv.org/pdf/2403.15377v4) | [JSON](intern/scorecard.json) |
| V-GEPF | 5 | [arXiv v1](https://arxiv.org/pdf/2502.13430v1) | [JSON](marl/scorecard.json) |
| Pixels or Positions | 5 | [CVPRW 게재본](https://openaccess.thecvf.com/content/CVPR2026W/CVsports/papers/Karki_Pixels_or_Positions_Benchmarking_Modalities_in_Group_Activity_Recognition_CVPRW_2026_paper.pdf) | [JSON](pixels/scorecard.json) |
| Towards Universal Soccer Video Understanding | 7 | [arXiv v3](https://arxiv.org/pdf/2412.01820v3) | [JSON](unisoccer/scorecard.json) |
| RARe · Risk-Aware Action Repetition via Expected Skip Evaluation | 6 | 사용자 제공 PDF | [JSON](rare/scorecard.json) |
| Attention Is All You Need | 6 | [NeurIPS 2017 게재본](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) | [JSON](attention/scorecard.json) |
| 이름 신호와 면접 연락률 | 6 | [AER 게재본](https://jenni.uchicago.edu/econ341/readings/Bertrand_Mullainathan_2004_AER_v94_n4.pdf) | [JSON](callback_audit/scorecard.json) |
| 유럽 소설의 내면 묘사 | 3 | [논문 PDF](https://www.linguateca.pt/Diana/download/Radaketal2024.pdf) | [JSON](novel_inner_life/scorecard.json) |

HLAS, CALM, RARe는 개발·검증 사례다. Attention Is All You Need는 기계번역 평가 후보이며 시연에 사용한 11쪽 판본을 기준으로 삼는다. 노동경제학과 디지털 인문학 논문은 교차 도메인 파일럿이다. [정리 전 논문별 원문 검토 기록](https://github.com/paul6598/NLP-paper-agent/tree/52cd387/data)

## 파일

- `metadata.json`에는 판본 해시와 검토 상태가 있다.
- `inventory_reference.json`에는 전체 실험과 경계 판단 근거가 있다.
- `evaluation_revised.jsonl`은 결과·주장 채점 기준의 원본이다. 발표용 9편은 `settings_reference.json`에 원문에 명시된 재현 설정을 별도로 둔다. `scorecard.json`은 두 자료를 컴파일한 평가 입력이다. `evaluation_draft.jsonl`과 `archive/`는 이전 결과를 재현할 때 사용한다.
- 발표용 결과 채점표는 기본 채점표에 [수치·해석 분리 기준](analysis_score_splits.json)을 적용해 생성한다. [생성 방법](../docs/EVALUATION_PIPELINE.md#5-저장-결과-재채점)
- 원문 위치는 PDF의 1부터 시작하는 페이지 번호로 기록한다. GitHub 체크아웃에서 전체 판본 검증을 실행하려면 메타데이터가 가리키는 PDF와 파일럿 예측 파일을 팀 작업 환경에서 별도로 확보해야 한다.
