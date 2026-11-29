# 중간발표 참고 논문

> 작성일: 2026-10-27. 프로젝트 초안에서 선정한 핵심 3편의 PDF와 한국어 요약이다.

> **2026-11-03 갱신:** 이번 중간발표의 설명 대상은 CLAIM-BENCH 한 편으로 정했다. PaperQA2·PaperMind는 보조 참고로 보관한다. 분석 입력 예시로 교수님 공저 IsLA를 추가했으며 발표할 참고 논문과 역할이 다르다. 최종 발표 내용은 [최종 PDF](../Midterm_CLAIM_BENCH_Final.pdf)를 참고한다. 발표 준비 파일은 2026-11-17에 정리했다.

| 논문 | PDF | 요약 | 프로젝트에서의 역할 |
|---|---|---|---|
| PaperQA2 | [PaperQA2.pdf](PaperQA2.pdf) | [PaperQA2.md](PaperQA2.md) | 근거 탐색·축적·설명 생성을 수행하는 Agent 설계 |
| PaperMind | [PaperMind.pdf](PaperMind.pdf) | [PaperMind.md](PaperMind.md) | 실험 해석 태스크, 멀티모달 근거, 평가와 오류 분석 |
| CLAIM-BENCH | [CLAIM-BENCH.pdf](CLAIM-BENCH.pdf) | [CLAIM-BENCH.md](CLAIM-BENCH.md) | 논증 연결의 근접 선행연구, 주석 지침과 단계별 분석 baseline |
| IsLA | [IsLA.pdf](IsLA.pdf) | — | 우리 Agent의 분석 입력 예시 후보; 황원석 교수님 공저, NLLP 2022 |

## 저장한 원문 버전

- **PaperQA2:** arXiv:2409.13740v2, 2024-09-26, PDF 25페이지. [원문](https://arxiv.org/abs/2409.13740v2)
- **PaperMind:** arXiv:2604.21304v2, 2026-04-27, PDF 18페이지. [원문](https://arxiv.org/abs/2604.21304v2)
- **CLAIM-BENCH:** IJCNLP-AACL 2025 공개 proceedings PDF, PDF 25페이지, 인쇄 페이지 2355–2379. [원문](https://aclanthology.org/2025.ijcnlp-long.127/)
- **IsLA:** NLLP 2022 proceedings PDF, PDF 10페이지, 인쇄 페이지 143–152. [원문](https://aclanthology.org/2022.nllp-1.12/)

페이지 안내는 파일을 열었을 때의 **PDF 페이지 번호(1부터 시작)**를 기준으로 한다. arXiv 두 편은 버전을 고정해 내려받았다. 게재 여부는 해당 요약에 확인한 범위만 표시했다.

## 읽는 순서

1. **PaperMind §3.3 Experimental Interpretation:** 우리가 만들 실험별 설명과 입출력을 비교한다.
2. **PaperQA2 §2–3, §8.1:** 추가 근거 탐색, 근거 상태 관리, 고정 파이프라인과의 비교를 확인한다.
3. **CLAIM-BENCH §3–5, Appendix B:** 주석 단위, 추출 평가, 단계별 prompting과 사람 간 일치도를 확인한다.

각 요약은 **논문 내용·저자 보고 결과**와 **우리 프로젝트에 적용할 제안·검토 의견**을 구분한다. 본문 전체 번역이나 독립적인 재현 결과가 아니다. 수치에는 태스크·분모·평가 조건을 함께 기재했다.

## 발표 연결

프로젝트 태스크는 **잠정 논문 이해 → 실험 분할 → 실험별 목적·설정·측정·결과·논증상 역할·한계·출처 설명**이다. 세 논문의 결과가 이 태스크의 성능을 직접 입증하는 것은 아니며, 각 요약의 연결 부분은 구현·평가 설계를 위한 제안이다.

최종 발표는 표지·목차와 태스크 1장 + CLAIM-BENCH 15장으로 구성된 총 18장이다. [최종 PPTX](../Midterm_CLAIM_BENCH_Final.pptx)와 [PDF](../Midterm_CLAIM_BENCH_Final.pdf)를 보관하며, IsLA는 참고 입력 논문으로 남긴다.

- [프로젝트 초안](../Experiment_Analysis_Agent.md)
- [수업 안내 PDF](../main.pdf)

## 실험 점검 개발용 논문 (2026-11-17)

- [BitFit (ACL 2022), PDF 9페이지](BitFit_ACL2022.pdf): [직접 점검 보고서](../pilot/BitFit_Inspection.md), [구조화 사례 8개](../pilot/BitFit_Inspection.json). 개발·시연용이며 독립 최종 평가에서 제외한다.

- [Smooth Action Chunking, arXiv:2610.39451v1, 8페이지](Smooth_Action_Chunking_2610.39451v1.pdf): 2026-10-29 공개 preprint. [직접 점검](../pilot/Smooth_Action_Inspection.md), [실제 OpenRouter 평가·지표](../runs/smooth_action_20261117/evaluation_report.md). 사용자 지정 개발용 논문이며 최종 독립 평가에서 제외한다.
