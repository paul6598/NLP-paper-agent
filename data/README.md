# 평가 데이터

12편의 정답 초안에 독립 실험 82개와 개정 채점 기준 319개가 있다. 같은 판본으로 출력이 확보된 11편을 채점했다. 50개 직접 작성 요건을 위한 팀원 교차 검토가 남아 있다. [평가 규약](EVALUATION_PROTOCOL.md) · [재채점 결과](SCORECARD_RESULTS_20261130.md) · [397개 기준 검토와 개정 기록](CRITERIA_AUDIT_20261130.md)

## 논문과 기준 판본

| 논문 | 실험 | 원문 | 채점표 |
|---|---:|---|---|
| Domain Adaptation of VLM | 9 | [arXiv v2](https://arxiv.org/pdf/2505.13860v2) | [JSON](adapt/scorecard.json) |
| Spatial Audio QA | 2 | [arXiv v1](https://arxiv.org/pdf/2602.16334v1) | [JSON](audio/scorecard.json) |
| CALM | 8 | [arXiv v1](https://arxiv.org/pdf/2305.02195v1) | [JSON](calm/scorecard.json) |
| Player-aware EPV | 11 | [Hudl 공개 원문](https://static.hudl.com/craft/performance-insights-research-stage/2026/Player-aware-EPV-Separating-Skill-from-Tactical-Context-in-Possession-Value-Lee-Hong-Cho-Jeong-Prifti-Bauer-Ko.pdf?v=1795099008) | [JSON](epv/scorecard.json) |
| HLAS | 3 | [arXiv v2](https://arxiv.org/pdf/2110.00044v2) | [JSON](hlas/scorecard.json) |
| InternVideo2 | 22 | [arXiv v4](https://arxiv.org/pdf/2403.15377v4) | [JSON](intern/scorecard.json) |
| V-GEPF | 4 | [arXiv v1](https://arxiv.org/pdf/2502.13430v1) | [JSON](marl/scorecard.json) |
| Pixels or Positions | 5 | [CVPRW 게재본](https://openaccess.thecvf.com/content/CVPR2026W/CVsports/papers/Karki_Pixels_or_Positions_Benchmarking_Modalities_in_Group_Activity_Recognition_CVPRW_2026_paper.pdf) | [JSON](pixels/scorecard.json) |
| Soccer-CLIP | 6 | [IEEE Access](https://doi.org/10.1109/ACCESS.2025.3549293) | [JSON](soccerclip/scorecard.json) |
| Towards Universal Soccer Video Understanding | 5 | [arXiv v3](https://arxiv.org/pdf/2412.01820v3) | [JSON](unisoccer/scorecard.json) |
| 이름 신호와 면접 연락률 | 4 | [AER 게재본](https://jenni.uchicago.edu/econ341/readings/Bertrand_Mullainathan_2004_AER_v94_n4.pdf) | [JSON](callback_audit/scorecard.json) |
| 유럽 소설의 내면 묘사 | 3 | [논문 PDF](https://www.linguateca.pt/Diana/download/Radaketal2024.pdf) | [JSON](novel_inner_life/scorecard.json) |

Soccer-CLIP은 동일 판본 로컬 PDF의 연결이 남아 있다. 마지막 두 편은 교차 도메인 파일럿이다. [정리 전 논문별 원문 검토 기록](https://github.com/paul6598/NLP-paper-agent/tree/52cd387/data)

## 파일

- `metadata.json`에는 판본 해시와 검토 상태가 있다.
- `inventory_reference.json`에는 전체 실험과 경계 판단 근거가 있다.
- `evaluation_revised.jsonl`은 현재 평가 기준이고, `scorecard.json`은 이를 컴파일한 Judge 입력이다. `evaluation_draft.jsonl`과 `archive/`는 이전 결과를 재현할 때 사용한다.
- 원문 위치는 PDF의 1부터 시작하는 페이지 번호로 기록한다. GitHub 체크아웃에서 전체 판본 검증을 실행하려면 메타데이터가 가리키는 PDF와 파일럿 예측 파일을 팀 작업 환경에서 별도로 확보해야 한다.
