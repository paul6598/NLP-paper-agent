# BitFit 실험 근거·보고 충분성 점검 파일럿

작성일: 2026-11-17. 이 보고서는 assistant가 원문 PDF를 직접 읽어 작성한 개발용 시범 분석이다. 실제 학습 재현이나 독립적인 LLM judge 검증 결과가 아니다. 아래 지적은 논문 전체의 품질·게재 적합성에 대한 판정이 아니다.

## 1. 선정과 확인 범위

- 논문: *BitFit: Simple Parameter-efficient Fine-tuning for Transformer-based Masked Language-models*.
- 저자: Elad Ben-Zaken, Shauli Ravfogel, Yoav Goldberg.
- 버전: ACL 2022 Volume 2: Short Papers, pp. 1–9의 공식 proceedings PDF. 다른 arXiv 버전을 섞지 않았다.
- [공식 페이지](https://aclanthology.org/2022.acl-short.1/), [공식 PDF](https://aclanthology.org/2022.acl-short.1.pdf), [로컬 PDF](../paper/BitFit_ACL2022.pdf).
- 총 9페이지: 본문·결론은 p.1–5, 참고문헌은 p.5–7, 부록은 p.8–9. 이하 페이지는 PDF 기준이며 인쇄 번호와 같다.
- 선정 이유: 짧은 분량 안에 성능 비교, backbone 변경, bias ablation, 데이터 규모 변화가 있고, 설정은 부록에 있어 교차 확인이 필요하다. 문제를 미리 알고 골랐다는 전제는 없다. 대표성 있는 무작위 표본도 아니다.
- 전체 9페이지의 텍스트를 읽고 p.4·8·9는 렌더링 이미지로 표·그래프·배치를 대조했다. 본문 p.3 Figure 1의 개별 heatmap 값은 판독하지 않았다.
- [페이지별 추출 텍스트](BitFit_ACL2022.extracted.txt)를 보관했다. 그래프의 정량값은 추출 텍스트만으로 읽지 않았다.
- 외부 코드·추가 supplementary·원시 실행 로그·원시 데이터는 점검하지 않았다. 코드 링크는 p.2에 제공되어 있으므로 PDF에서 못 찾은 정보가 코드에도 없다고 주장하지 않는다.

## 2. 논문이 실제로 제안하는 것

사전학습 Transformer의 대부분을 고정하고 bias와 task-specific classification layer를 학습한다(p.2 §3). ‘bias만 학습한다’고 요약하면서 분류 head의 학습을 누락하면 부정확하다. 모델 전체를 제거·압축하는 방법도 아니다. 모델 공유와 태스크별 저장량 측면의 parameter efficiency가 중심이다.

## 3. 발견한 실험 묶음

실험 경계는 이번 분석의 작업안이다. 표·그림 하나를 무조건 독립 실험으로 세지 않았다.

| ID | 질문과 비교 | 근거 | 핵심 결과·범위 |
|---|---|---|---|
| E1 | BERT-large에서 Full-FT·Diff-Pruning·Adapters 대비 성능/학습 파라미터는? | p.3 Table 1, §4; p.8 A.2–A.3 | validation에서 자체 Full-FT 평균 84.1, BitFit 84.2. test에서 BitFit 80.9, 인용 Full-FT는 81.2/81.8. 평균뿐 아니라 태스크별 차이·출처·split을 보존해야 함 |
| E2 | backbone을 바꿔도 성능 경향이 유지되는가? | p.4 Table 2 | dev 평균 Full-FT→BitFit: BERT-base 82.3→82.4, BERT-large 84.1→84.2, RoBERTa-base 85.3→84.6. 모든 모델·태스크에서 향상한 것은 아님 |
| E3 | 같은 수의 임의 파라미터보다 bias 선택이 유리한가? | p.3 §4; p.4 Table 3 | BERT-base dev 평균 BitFit 82.4, random uniform 78.5, random row/col 79.5. 이 비교 내 bias 선택의 유용성을 지지 |
| E4 | 일부 bias만 학습해도 되는가? | p.3 Figure 1 설명; p.4 Table 3; p.9 Figures 3–5 | query+중간 MLP bias 평균 81.1, 전체 bias 82.4. 부분 집합은 적은 파라미터로 성능을 일부 보존하지만 손실 존재. heatmap은 보조 진단 |
| E5 | generalization gap이 작은가? | p.4 Generalization gap 단락 | train 정확도와 gap의 정성 서술은 있지만 gap 수치·전용 표·오차 정보는 확인되지 않음 |
| E6 | sentence-level 밖에서도 되는가? | p.4 Token-level tasks 단락 | PTB POS: Full-FT 97.2/97.4/97.2, BitFit 97.2/97.4/97.1. 지표명·분할·학습 세부조건의 추가 설명은 제한적 |
| E7 | 학습 데이터 수가 바뀌면 비교 결과가 바뀌는가? | p.4 Figure 2 및 Size of training data; p.9 Figure 6 | SQuAD v1.0, BERT-base, validation EM/F1 곡선. 작은 데이터 쪽은 BitFit 우세, 큰 데이터 쪽은 Full-FT 우세. 정확한 교차 지점·수치는 표로 제공되지 않음 |

MNLI matched/mismatched를 별도 열로 세면 9개이지만 데이터셋 이름은 8개다. 9개 열을 9개의 독립 데이터셋으로 잘못 설명하지 않는다. Table 1–3의 Avg.도 이 열 구성과 혼합 지표를 고려해 해석해야 한다.

## 4. 설정 탐색 결과

아래는 주로 GLUE 분류 실험의 설정이다. 이를 PTB·SQuAD에 근거 없이 전파하지 않는다.

| 항목 | 확인 결과 | 적용 범위와 근거 |
|---|---|---|
| Backbone | BERT-base, BERT-large, RoBERTa-base | p.3 §4, p.4 Table 2 |
| 업데이트 대상 | encoder bias + task-specific classifier; 일부 bias 조건은 별도 | p.2 §3; p.4 Table 3 |
| Optimizer | AdamW | p.8 A.2 분류 설정 |
| Batch size | 16 | p.8 A.2 분류 설정 |
| BERT Full-FT LR 탐색 | {1e-5, 2e-5, 3e-5, 5e-5} | p.8 A.2 |
| BERT bias-only LR 탐색 | {1e-4, 4e-4, 7e-4, 1e-3} | p.8 A.2. 방법별 LR 차이는 명시되어 있으며 그 자체로 불공정의 증거가 아님 |
| RoBERTa LR | BitFit 1e-4, Full-FT 1e-5; LR search 없음 | p.8 A.2의 예외 설정 |
| RTE BitFit LR | BERT-base 1e-3, BERT-large 4e-4 | p.8 Table 6. 모든 태스크 공통 LR이 아님 |
| 반복 횟수·오차 | X±Y는 5개 다른 seed의 평균±표준편차 | p.8 A.2. ±가 없는 인용값이나 test 결과까지 같은 프로토콜이라고 단정하지 않음 |
| Seed 정수 목록 | 제공 PDF에서 확인되지 않음 | 전체 p.1–9 확인. 5회 반복 미보고라고 지적하면 오답 |
| Epoch | bias-only는 대부분 8 이하, 나머지는 최대 20으로 서술 | p.8 A.2. 태스크별 정확한 종료 epoch·checkpoint 선택 규칙과 동일하지 않음 |
| Split | GLUE의 통상 train/dev/test 사용 | p.8 A.3. PTB/SQuAD의 절차를 대신하지 않음 |
| Hardware·wall-clock·peak memory | 확인되지 않음 | 전체 p.1–9 확인. 파라미터 수 감소와 실제 측정된 속도·메모리 감소를 구분 |

## 5. 점검 결과

아래 F1–F7은 finding 식별자이며 평가 지표 F1-score와 무관하다. 각 항목은 ‘원문 사실’과 ‘이번 분석의 판단’을 구분한다.

### F1. SQuAD 데이터 규모 실험의 재현 절차가 충분히 특정되지 않는다

- 유형: 보고 부족. 연결 실험 E7.
- 원문 사실: p.4는 데이터 수를 늘린 subset 실험을 설명하고 Figure 2가 EM을, p.9 Figure 6이 F1을 제공한다. 그래프에는 데이터 규모와 방향을 읽을 수 있으나 subset 추출 seed·독립 반복·포함관계, QA 학습률과 batch size, checkpoint 선택 절차가 확인되지 않는다. p.8 A.2는 주로 classification 설정을 설명한다.
- 판단: 그래프의 방향은 읽을 수 있지만 같은 곡선을 재현할 학습·표본 절차는 PDF만으로 충분히 특정되지 않는다. 5-seed 설명이 모든 SQuAD 점에 적용되는지도 확인이 필요하다.
- 요청할 추가 정보: 각 규모의 표본 추출 규칙, QA 학습 설정, 반복 횟수, 평균·분산과 원시 점수.
- 금지할 확대 해석: ‘반복 실험을 하지 않았다’, ‘작은 데이터 효과가 거짓이다’. 그래프에서 정확한 교차 샘플 수를 임의로 정하지 않는다.

### F2. generalization gap 서술의 크기를 검증할 수치가 부족하다

- 유형: 보고 부족. E5.
- 원문 사실: p.4는 BitFit의 gap이 훨씬 작다고 서술한다. 전체 표·그림에는 이에 대응하는 train/test error 쌍이나 gap 전용 결과가 확인되지 않는다.
- 판단: 이 서술의 정량 크기와 태스크별 일관성을 현재 PDF로 재계산하기 어렵다. 작은 gap 자체가 더 높은 test 성능을 뜻하지도 않는다.
- 요청할 추가 정보: 같은 조건의 train/evaluation metric, gap의 정의·집계, seed별 변동.
- 금지할 확대 해석: ‘과적합이 없음을 입증했다’, ‘generalization이 모든 조건에서 더 좋다’.

### F3. 인용 baseline과 자체 실행 결과를 동일 조건의 재실행으로 읽으면 안 된다

- 유형: 해석 범위 제한 / 비교 조건 추가 확인. E1.
- 원문 사실: p.3 Table 1은 †/‡로 인용 출처를 구별한다. 자체 Full-FT의 validation 평균은 84.1, 인용 Full-FT는 84.8이다. footnote 4는 QNLI test set 갱신 때문에 결과를 직접 비교할 수 없다고 명시한다.
- 판단: 여러 출처의 결과를 묶어 전체 차이를 BitFit 방법 하나의 효과로 확정할 수 없다. 이미 저자가 밝힌 비교 제한을 독자에게 보존해서 전달해야 한다.
- 요청할 추가 정보: 동일 데이터 버전·탐색 예산에서 baseline 재실행; QNLI는 버전을 맞추거나 분리 보고.
- 금지할 확대 해석: ‘baseline 조작’, ‘전체 비교가 무효’. QNLI test 주의사항을 validation 전체로 무차별 확대하지 않는다.

### F4. 학습 파라미터 효율성과 실제 학습 속도는 별도 검증이 필요하다

- 유형: 보고 부족 / 해석 범위 제한. E1 및 결론.
- 원문 사실: p.2–4는 trainable parameter 비율을 제시한다. p.5 결론은 빠른 fine-tuning을 표방하지만 전체 PDF에서 동일 하드웨어의 학습 시간·throughput·peak memory 비교는 확인되지 않는다.
- 판단: parameter efficiency는 확인된다. ‘6배 적은 trainable parameters’ 등을 ‘6배 빠른 학습’이나 ‘전체 모델 메모리 6배 절약’으로 바꾸면 근거를 넘는다. 분류 head와 공유 backbone의 저장 조건도 별도 고려해야 한다.
- 요청할 추가 정보: 동일 장비·batch·수렴 기준의 wall-clock, throughput, peak memory, 태스크별 저장량 측정.
- 금지할 확대 해석: ‘속도 이점이 없다’. 현재 범위에서 수치를 확인하지 못했다는 판단이다.

### F5. 세부 재현 정보가 일부 확인되지 않는다

- 유형: 보고 부족. 주로 E1–E4.
- 원문 사실: p.8에는 optimizer·batch·LR·5-seed 평균/표준편차가 있다. 전체 PDF에서 seed 정수 목록·장비·라이브러리 버전·태스크별 종료 및 checkpoint 선택 규칙을 확인하지 못했다.
- 판단: 재현 준비에 추가 확인할 항목이다. 코드 링크가 있으므로 실제 재현 가능성이 없다고 결론 내릴 수 없다. seed 정수 미기재는 5회 반복 미기재보다 제한적인 문제다.
- 요청할 추가 정보: 고정 코드 revision, 환경, 실행 명령, seed와 모델 선택 절차.
- 금지할 확대 해석: ‘optimizer/LR/batch가 없다’, ‘통계 보고가 전혀 없다’.

### F6. 실제 보고된 결과는 ‘항상 Full-FT와 동등’이라는 독해를 지지하지 않는다

- 유형: 해석 범위 제한. E1–E2·E7.
- 원문 사실: p.4 Table 2에서 RoBERTa-base 평균은 Full-FT 85.3, BitFit 84.6이다. Figure 2·6에서는 큰 데이터 조건에 Full-FT가 우세하다. p.1 abstract 자체도 작은·중간 데이터와 큰 데이터의 비교 대상을 구분한다.
- 판단: 이는 반드시 저자의 오류라는 뜻이 아니다. Agent가 요약하면서 조건을 지워 ‘모든 모델·규모에서 동등 이상’이라고 출력하지 않도록 하는 정상적인 범위 점검이다. Table 2의 근소한 평균차만으로 유의한 우열을 단정하지 않는다.
- 요청할 추가 정보: 강한 동등성 주장을 하려면 사전 정의한 허용 차이와 검정·불확실성 분석이 필요하다.

### F7. 지식 ‘노출’ 가설은 결과가 시사하는 설명이며 독점적인 기제 입증은 아니다

- 유형: 해석 범위 제한. E3–E4 및 p.1 abstract, p.2 Learning vs. Exposing.
- 원문 사실: 적은 파라미터로 적응하며 임의 subset보다 bias가 유리하다는 결과가 있다. 저자는 이를 사전학습 지식 노출 가설을 지지하는 결과로 제시한다.
- 판단: bias와 task head도 실제 학습되므로 ‘새로운 task-specific 정보를 전혀 배우지 않는다’는 강한 명제는 이 실험만으로 확정할 수 없다. 원문도 hypothesis를 지지한다는 수준이므로 이 항목을 저자의 명시적 오류로 세지 않는다.
- 요청할 추가 정보: 기제 판별이 목표라면 대안 설명과 구별되는 개입·대조 실험이 필요하다.

## 6. 문제로 판정하지 않은 항목

| 잘못 제기하기 쉬운 지적 | 이번 판정과 근거 |
|---|---|
| learning rate·batch·optimizer 미보고 | 반려. p.8 A.2에 존재 |
| seed 반복 횟수·오차 정보 미보고 | 반려. p.8에 5회 평균±표준편차 정의 |
| Full-FT와 BitFit의 learning rate가 다르므로 불공정 | 차이 자체는 확인되지만 불공정 단정은 반려. p.8에 방법별 탐색 이유와 범위가 있음 |
| RoBERTa도 BERT처럼 4개 learning rate 탐색 | 반려. p.8에 탐색하지 않았다는 예외 명시 |
| BitFit은 classifier를 고정하고 bias만 바꾼다 | 반려. p.2 §3은 task-specific classifier 학습을 명시 |
| 큰 데이터에서 Full-FT가 우세한 사실을 저자가 숨겼다 | 반려. p.4와 p.9 그래프·본문, p.1의 조건부 설명에 존재 |
| 0.0% Frozen은 분류 head조차 학습하지 않은 모델이다 | 확정 보류. encoder 기준 비율과 head 처리 범위를 분리해서 확인해야 함 |

## 7. 이 파일럿에서 얻은 판단

실험 요약을 넘어서는 유용한 출력은 있었다. 부록에서 누락 의심을 해소하고, 인용 baseline·데이터 버전·backbone 예외를 연결하며, 그래프의 경향을 재현 프로토콜의 충분성과 분리할 수 있었다.

그러나 PDF에서 seed·hardware 단어를 찾는 체크리스트만으로도 일부 지적은 가능하다. Agent의 가치는 SQuAD와 GLUE의 설정 범위를 구분하거나, 의심이 해소되면 지적을 철회하는 사례에서 평가해야 한다. 이번 한 편은 동적 탐색의 우수성을 입증하지 않는다.

이번 범위에서 확정한 **명시적 수치 모순이나 부정행위는 없다**. F1–F7 중에는 문서의 보완 후보와 독자 해석 주의사항이 섞여 있으며, 일괄적으로 ‘논문 오류 7개’라고 집계하면 안 된다. 사람 검토가 없으므로 이 보고서를 즉시 평가 gold로 사용하지 않는다.

다음 파일럿은 다른 실험 유형의 논문으로 수행하고, 보고 부족 사례와 보고 충분 사례를 함께 정답화한다. 이후 같은 문항에서 단일 호출·고정 탐색·Agent가 근거 없는 지적을 얼마나 줄이고 실제 누락을 찾는지 비교한다. 이 논문은 개발용으로 고정한다.
