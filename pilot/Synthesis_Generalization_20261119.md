# 종합 프롬프트 일반화 — 2026-11-19

- 종합 system/user를 `prompts/synthesis_system.txt`, `prompts/synthesis_user.txt`로 분리했다.
- 특정 논문/데이터셋 질문과 고정 findings 개수를 제거했다. 연구 질문·비교 단위의 잠정 실험 목록을 만들도록 지시한다.
- 실험별 설정 적용 범위·부정/혼합 결과·불확실성을 보존하고, 정상 결과의 빈 findings를 허용한다.
- 시각 결과가 없어도 텍스트 종합을 실행할 수 있다. 사용하지 않은 이미지를 검토했다고 주장하지 않게 한다.
- `--prepare-only`는 실제 프롬프트와 schema만 저장한다. `--out`으로 기존 실험 기록을 보존한다.
- 캐시 키에 실제 프롬프트·schema·생성 설정·PDF hash를 반영하고, 다른 PDF의 시각 관찰 혼입을 거부한다.

검증: 단위 테스트4개 통과. 실제 무료 API에 BitFit(시각 관찰3개)와 Smooth Action(텍스트만)을 각각 한 번 호출해 JSON 구조·인용 ID 검사와 보고서 생성에 성공했다. 수신 usage.cost는 모두0. 이전 평가 결과는 변경하지 않았다.

- [BitFit 새 보고서](../runs/bitfit_generalized_20261119/inspection.md)
- [Smooth Action 새 보고서](../runs/smooth_action_generalized_20261119/inspection.md)

내용 검토의 한계: BitFit 목록은 유사한 bias 변화 분석을 별개 항목으로 나누었고, Table6 값이 입력 텍스트에 있는데 제공되지 않았다고 서술한 오류가 남았다. 따라서 일반화 성공은 프롬프트의 논문 독립성과 실행 경로에 대한 확인이며 실험 경계·완전성·미보고 판정의 정확도 입증이 아니다. Smooth Action 실행은 기존 평가의 이미지 요청 형식과 종합 관찰 형식이 달라 시각 관찰0개로 수행했고, 보고서가 이 제한을 명시한다.

현재 실험 개별 추출은 종합 호출의 experiments 배열 생성뿐이다. 독립 추출 단계·실험 ID 연결·중복 제거·실험별 검증 호출은 아직 없다. 시각 task는 실험이 아니라 페이지/영역/질문으로 지정한 VLM 판독 요청이다.
