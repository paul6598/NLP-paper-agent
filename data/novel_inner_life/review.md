# Towards a computational history of modernism in European literary history: Mapping the Inner Lives of Characters in the European Novel (1840–1920)

정량 문학사 파일럿. 공저자가 공개한 ORE v2의 논문 본문·그림·참고문헌. PDF p.10 이후에 붙은 공개 동료심사와 저자 답변 제외.

[원문](https://www.linguateca.pt/Diana/download/Radaketal2024.pdf) · [입력 PDF](paper.pdf) · [목록 정답](inventory_reference.json) · [세 기능 채점 기준](evaluation_draft.jsonl)

본문의 10개 언어 설명과 Table 1의 본 분석 9행(세르비아어는 각주에서 예비 분석), 노르웨이어 58편을 기록한다. PDF 내부 자료만 범위에 넣었다. 외부 상세 plots와 폐기된 seed-word 방법은 독립 정답이 아니다. Fig. 1의 추세와 각주 8의 비모수 검정은 구별한다.

## LIT-E01 ELTeC 소설에서 시대가 지날수록 내면 동사 비중이 공통적으로 늘어나는가?

Fig. 1 추세선과 boxplot·density·검정은 동일 비교의 관점이다. 동사 범주별 결과도 같은 말뭉치와 절차의 결과 분해다.

- **결과** 언어별로 추세 방향이 달랐으며 초기/후기 비교에서 유의한 차이를 찾지 못했다고 보고한다. 동사 개별 범주도 공통 증가를 뒷받침하지 않는다.
- **재현 설정** 작품별 내면 동사 비중은 전체 동사 대비다. 언어별 전문가가 6범주 각각에서 빈도가 높은 동사 3개를 고른다. Table 1의 전체 단어 대비 기술 비율과 구분한다.
- **재현 설정** Fig. 1은 2차 다항 추세선이며 초기/후기 분포 검정은 본문 각주 8 기준 1840–1869 대 1890–1919 Mann–Whitney U다.
- **논문 내 역할** 동사 비중은 내면 묘사를 대신 측정하는 대리 지표다. 공통 증가 가설에 근거를 찾지 못한 결과를 문학사적 inward turn 전체의 반증으로 확대하지 않는다.

근거는 p.5 Results, p.6 Fig. 1 및 Results, p.4 Data, Table 1, p.5 Methods, p.5 Methods 및 각주 8, p.6 Fig. 1, p.3 Introduction, p.6 Discussion, p.8 Conclusion.

## LIT-E02 정전화 여부와 작가 성별에 따라 내면 동사의 시계열 추세가 달라지는가?

같은 말뭉치의 관찰 분석이다. 언어별 추세의 단순 재시각화와 달리 별도 메타데이터 기준으로 집단 간 차이를 비교하므로 1개로 분리한다. 정전화·성별은 한 결과군에 둔다.

- **결과** 정전화·성별 그룹에서 추세 차이는 작고 신뢰구간이 크게 겹쳐 뚜렷한 유의 차이를 보고하지 않았다.
- **재현 설정** 정전화 여부는 재판 횟수 기반 이분 범주이고 성별은 ELTeC의 세 범주 메타데이터를 사용한다.
- **논문 내 역할** 메타데이터로 정의한 하위 그룹을 통해 말뭉치 구성 민감도를 점검하며 유의한 그룹 차이를 입증했다고 확대하지 않는다.

근거는 p.6 Results 및 각주 9, p.7 Discussion: Canonicity, p.6 각주 9, p.6 Results, p.7 Canonicity.

## LIT-E03 더 많은 작품과 더 긴 연도를 쓰면 내면 동사 추세를 발견하는가?

새 말뭉치를 투입한 별도 민감도 분석이다. Fig. 2의 프랑스어 affect는 이 비교의 한 결과다.

- **결과** 확장 프랑스어에서 전체 내면 동사 및 특히 감정 동사 감소가 유의했다. 독일어·포르투갈어에서 장기 추세가 확인되지 않았음을 구별한다.
- **재현 설정** 프랑스 확장 말뭉치는 1750–2000년 1,086작품이며 1750–1799와 1950–1999를 Mann–Whitney U로 비교했다.
- **논문 내 역할** 더 큰 자료와 기간으로 검출 가능성을 확인했고, 프랑스 결과는 가설과 반대 방향이라는 범위를 보존한다.

근거는 p.4 Table 1 B, p.6 Results, p.7 Fig. 2, p.6 각주 10, p.6 Results/Discussion.
