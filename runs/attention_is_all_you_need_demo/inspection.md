# Attention\_Is\_All\_You\_Need\_NeurIPS\_2017 — 논문 실험 분석

**부분 완료** · 찾은 실험 10개 · 분석 완료 7/10개 · 추가 읽기 후 재분석 0회

## 논문 개요

Transformer architecture for sequence transduction; empirical comparisons on WMT 2014 EN-DE and EN-FR translation, plus ablations on newstest2013 dev set.

## 실험 목록

- [E001 — Transformer vs prior state-of-the-art translation models in quality and training cost](#e001) · 분석 완료
- [E002 — Effect of number of attention heads and key/value dimensions at constant computation](#e002) · 분석 완료
- [E003 — Effect of attention key dimension dk on model quality](#e003) · 추가 자료 요청 실패
- [E004 — Effect of model size (layers N, dimensions dmodel/dff, parameters, training steps)](#e004) · 분석 완료
- [E005 — Effect of dropout rate on overfitting and quality](#e005) · 추가 자료 요청 실패
- [E006 — Sinusoidal vs learned positional embeddings](#e006) · 분석 완료
- [E007 — Training speed / cost of base vs big Transformer on eight P100 GPUs](#e007) · 분석 완료
- [E008 — Interpretability of attention heads](#e008) · 인용 검증 실패
- [E009 — Restricted self-attention for long sequences (proposed future direction)](#e009) · 분석 완료
- [E010 — Positional encoding extrapolation to longer sequences](#e010) · 분석 완료

## E001

**Transformer vs prior state-of-the-art translation models in quality and training cost**

**비교 설계** · Transformer (base, big) vs ByteNet, Deep-Att + PosUnk, GNMT + RL, ConvS2S, MoE, and their ensembles on WMT 2014 newstest2014; metrics BLEU and estimated training FLOPs.

**평가 절차** · Beam search size 4, length penalty α=0.6, max output length input+50; base: average last 5 checkpoints, big: average last 20 checkpoints; training cost estimated from time × GPUs × sustained TFLOPS.

**실험 조건** · Transformer (base, big) vs prior single models (ByteNet, Deep-Att + PosUnk, GNMT + RL, ConvS2S, MoE) and prior ensembles (Deep-Att + PosUnk Ensemble, GNMT + RL Ensemble, ConvS2S Ensemble) on WMT 2014 newstest2014 EN-DE and EN-FR.

### 핵심 결과

EN-DE에서 Transformer big(28.4 BLEU, 2.3·10^19 FLOPs)은 이전 최고 모델(앙상블 포함)보다 2.0 BLEU 이상 높으며, Transformer base(27.3 BLEU, 3.3·10^18 FLOPs)도 이전 경쟁 모델보다 훨씬 낮은 학습 비용으로 더 높은 품질을 달성함. EN-FR에서 Transformer big(41.0 BLEU, 2.3·10^19 FLOPs)은 이전 단일 모델들을 앞섰으나, ConvS2S 앙상블(41.29)보다는 낮고, base(38.1)는 일부 이전 단일 모델(MoE 40.56, ConvS2S 40.46)보다 낮음. 따라서 '품질과 학습 비용 모두 우수'라는 결론은 EN-DE에서는 강하게 지지되지만, EN-FR에서는 모델 크기와 언어쌍에 따라 성능 순위가 달라져 일반화에 제한이 있음.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 2에서 ByteNet, Deep-Att + PosUnk, Deep-Att + PosUnk Ensemble 등은 한쪽 언어쌍의 BLEU 또는 학습 비용이 누락되어 있음.
  - 일부 비교 모델의 EN-DE 또는 EN-FR BLEU/학습 비용 셀이 공백이므로, 해당 조건 간 직접 수치 비교는 부분적으로만 가능함.
- **해석 범위** · 학습 비용 추정 프로토콜과 GPU TFLOPS 가정은 문서에 기술됨.
  - 학습 비용은 시간 × GPU 수 × 지속 단정밀도 TFLOPS로 추정한 값이며, 실제 측정된 런타임이나 파라미터 수는 아님. GPU별 TFLOPS 값(K80 2.8, K40 3.7, M40 6.0, P100 9.5)은 각 비교 모델이 어떤 GPU를 썼는지 명시하지 않아 절대 비교에 불확실성이 있음.
- **미확인 사항** · 섹션 6.1 본문은 EN-DE에서 base 모델이 모든 이전에 발표된 모델과 앙상블을 능가한다고 주장하지만, Table 2 수치상 EN-FR에서는 base가 일부 단일 모델보다 낮음.
  - EN-FR에서 Transformer base(38.1)가 ConvS2S 단일 모델(40.46) 및 MoE(40.56)보다 낮아, '모든 이전에 발표된 모델과 앙상블을 능가'라는 문장은 EN-DE에 한정되거나 문맥상 제한적 해석이 필요함.

### 추가 확인이 필요한 사항

- EN-FR에서 Transformer base가 일부 이전 단일 모델보다 낮은 BLEU를 기록한 원인과 일반화 한계
- 비교 모델들의 학습 비용 산출에 사용된 실제 GPU 종류와 학습 시간이 문서에 미기재되어 추정치의 절대적 비교 신뢰도 불확실

## E002

**Effect of number of attention heads and key/value dimensions at constant computation**

**비교 설계** · Ablation rows (A): vary h ∈ \{1, 2, 4, 8, 16, 32\} with dk=dv=dmodel/h on base Transformer; single-head 0.9 BLEU worse than best, quality drops with too many heads.

**평가 절차** · Base model hyperparameters; beam search as in 6.1; no checkpoint averaging; BLEU and perplexity on dev set.

**실험 조건** · h=1 dk=dv=512, h=4 dk=dv=128, h=8 dk=dv=64 (base), h=16 dk=dv=32, h=32 dk=dv=16

### 핵심 결과

상수 연산 조건에서 헤드 수 h를 1, 4, 8(base), 16, 32로 변화시킬 때 BLEU는 24.9, 25.5, 25.8, 25.8, 25.4이고 PPL은 5.29, 5.00, 4.92, 4.91, 5.01입니다. 단일 헤드(h=1)는 최상위 설정보다 0.9 BLEU 낮고, 헤드가 너무 많아도(h=32) 품질이 하락합니다. h=8과 h=16이 유사하게 가장 높은 BLEU(25.8)를 기록하며, h=16이 PPL(4.91)에서 약간 더 좋습니다.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Table 3 행 (A)에는 h=1, 4, 16, 32만 나열되고, h=8은 base 행에 있습니다. h=2 행은 누락되어 있습니다.
  - 요청된 h=2 조건은 Table 3 행 (A)에 나타나지 않으며, 본문에서도 h=2에 대한 결과는 보고되지 않았습니다. 따라서 h=2에 대한 결론은 이 자료에서 확인할 수 없습니다.

### 추가 확인이 필요한 사항

- h=2 조건의 결과 누락

## E003

**Effect of attention key dimension dk on model quality**

**비교 설계** · Ablation rows (B): vary dk ∈ \{128, 64, 32, 16\} (with h adjusted) on base Transformer; reducing dk hurts quality.

**평가 절차** · Same as Table 3 base ablation protocol; beam search, no checkpoint averaging.

**추가 자료 요청 실패** · 현재까지의 분석입니다.

**실험 조건** · dk=128 h=4, dk=64 h=8 (base), dk=32 h=16, dk=16 h=32

### 핵심 결과

Rows (B) show that as dk decreases from 32 to 16, BLEU drops from 25.4 to 25.1 and PPL rises from 5.01 to 5.16; the base dk=64 row shows BLEU 25.8 / PPL 4.92. The paper concludes reducing dk hurts quality, but full results for dk=128 and dk=64 within rows (B) are not visible in the supplied material.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Rows (B) visible values: dk=16 → PPL 5.16, BLEU 25.1, params 58; dk=32 → PPL 5.01, BLEU 25.4, params 60. Base dk=64 row: PPL 4.92, BLEU 25.8. dk=128 row (B) value not found in read text/image.
  - Table 3 rows (B) as printed show only dk=16 and dk=32 rows; dk=128 and dk=64 base values for rows (B) are not separately visible in the supplied text/image, so condition-specific results for all four dk values cannot be fully extracted from the read material.
- **해석 범위** · Text states reducing dk hurts model quality and suggests dot product may be insufficient, but does not establish causation or report significance.
  - The paper attributes the quality drop to dot-product compatibility being insufficient and suggests a more sophisticated compatibility function may help, but this is an interpretation/suggestion, not a causal test; no statistical significance tests are reported.

### 추가 확인이 필요한 사항

- dk=128 and dk=64 row (B) BLEU/PPL values not visible in supplied text/image; only dk=16 and dk=32 are clearly shown for rows (B).
- No statistical significance tests reported for the dk ablation.

## E004

**Effect of model size (layers N, dimensions dmodel/dff, parameters, training steps)**

**비교 설계** · Ablation rows (C): vary model capacity from small (N=2, dmodel=256) to big (N=6, dmodel=1024, dff=4096, 213M params, 300K steps); bigger models are better.

**평가 절차** · Same as Table 3 base ablation protocol; beam search, no checkpoint averaging.

**실험 조건** · Ablation rows (C) on WMT 2014 EN-DE dev set (newstest2013), beam search, no checkpoint averaging. Varied model capacity: (1) N=2, dmodel=256, dff=1024, 36M params; (2) N=4, dmodel=256, dff=1024, 50M params; (3) N=8, dmodel=256, dff=1024, 80M params; (4) N=6, dmodel=512, dff=2048, dk=32, dv=32, 28M params; (5) N=6, dmodel=1024, dff=4096, dk=128, dv=128, 168M params; (6) N=6, dmodel=1024, dff=4096, h=16, dk=64, dv=64, 53M params; (7) N=6, dmodel=1024, dff=4096, 90M params; big: N=6, dmodel=1024, dff=4096, h=16, Pdrop=0.3, 300K steps, 213M params. Metrics: PPL (per-wordpiece dev) and BLEU (dev).

### 핵심 결과

모델 용량이 커질수록 개발 세트 BLEU가 전반적으로 상승하고 PPL이 하락하는 경향이 확인됨 (작은 모델 23.7 BLEU/6.11 PPL → big 모델 26.4 BLEU/4.33 PPL). 단, 중간 구성들 간에 단조적 개선이 항상 나타나지는 않으며, 층 수/폭/학습 스텝이 혼합되어 변동되어 인과적 분리가 어렵음. 모든 결과는 newstest2013 개발 세트에 한정됨.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · Rows (C) include multiple capacity dimensions (N, dmodel, dff, params, steps) varied together; exact training-step values for non-big rows are not listed in Table 3 beyond the big model's 300K.
  - Table 3 rows (C) show BLEU increasing from 23.7 (N=2, 36M) to 26.4 (big, 213M, 300K steps), with PPL generally decreasing from 6.11 to 4.33. However, some intermediate rows do not monotonically improve (e.g., 28M params row has BLEU 24.5 and PPL 5.75; 53M params row has BLEU 25.4 and PPL 5.12), so capacity alone does not perfectly predict quality across every configuration. The text states 'bigger models are better' but does not isolate layers vs. width vs. training steps as independent causal factors.
- **해석 범위** · Evaluation is limited to the English-to-German development set; generalization to newstest2014 test or EN-FR is not reported for rows (C).
  - All results are on newstest2013 dev set only; no test-set results are reported for these ablation rows. Parameter count is not runtime, and no training time or FLOPs are given for these specific ablation configurations.

### 추가 확인이 필요한 사항

- 비-big 행들의 정확한 학습 스텝 수 미기재
- 개발 세트 외 테스트 세트 결과 부재
- 층 수·폭·스텝의 독립적 효과 분리 불가

## E005

**Effect of dropout rate on overfitting and quality**

**비교 설계** · Ablation rows (D): vary Pdrop ∈ \{0.0, 0.1, 0.2, 0.3\} on base Transformer; dropout is very helpful in avoiding overfitting.

**평가 절차** · Same as Table 3 base ablation protocol; beam search, no checkpoint averaging.

**추가 자료 요청 실패** · 현재까지의 분석입니다.

**실험 조건** · Pdrop=0.0, Pdrop=0.1, Pdrop=0.2, Pdrop=0.3

### 핵심 결과

PPL decreases from 5.77 (Pdrop=0.0) to 4.67 (Pdrop=0.2), then rises to 5.47 (Pdrop=0.3). BLEU rises from 24.6 (Pdrop=0.0) to 25.5 (Pdrop=0.1), dips slightly to 25.3 (Pdrop=0.2), then rises to 25.7 (Pdrop=0.3). The text states dropout is very helpful in avoiding overfitting, consistent with lower PPL at moderate dropout, but BLEU does not monotonically improve and the highest BLEU occurs at Pdrop=0.3 where PPL is higher than at Pdrop=0.2.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · OCR-extracted Pdrop labels in rows (D) appear as 0.0, 0.2, 0.0, 0.2 rather than 0.0, 0.1, 0.2, 0.3.
  - Table 3 rows (D) OCR text shows Pdrop values as 0.0, 0.2, 0.0, 0.2, which conflicts with the experiment design stating Pdrop ∈ \{0.0, 0.1, 0.2, 0.3\}. The image may clarify the actual values, but the text extraction is ambiguous.
- **해석 범위** · No test-set BLEU or training curves are available for the dropout ablation.
  - Only development-set metrics (newstest2013) are reported; no test-set results or training curves for rows (D) are provided in the read pages.

### 추가 확인이 필요한 사항

- Actual Pdrop labels in Table 3 rows (D) need visual confirmation from image:page\_009
- No test-set results or training curves for rows (D) in read pages

## E006

**Sinusoidal vs learned positional embeddings**

**비교 설계** · Ablation row (E): replace sinusoidal positional encoding with learned positional embeddings; nearly identical results to base model.

**평가 절차** · Same as Table 3 base ablation protocol; beam search, no checkpoint averaging.

**실험 조건** · sinusoidal positional encoding (base) vs learned positional embeddings

### 핵심 결과

행 (E)의 학습된 위치 임베딩은 BLEU 25.7, PPL 4.92로 베이스(정현 함수) BLEU 25.8, PPL 4.92와 거의 동일했습니다. 저자는 두 버전이 거의 동일한 결과를 냈다고 밝혔으며, 정현 함수 버전을 선택한 이유는 훈련보다 긴 시퀀스 길이로 외삽할 가능성이 있기 때문이라고 설명했습니다. 유의미성 검정이나 동등성 검증은 보고되지 않았으므로, '거의 동일'은 동등성을 입증하지 않습니다.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 행 (E)에서 학습된 위치 임베딩의 상세 설정은 누락됨.
  - 문서에서 읽은 범위 내에서, 행 (E)의 학습된 위치 임베딩에 대한 구체적 하이퍼파라미터(임베딩 차원, 초기화, 학습률 등)는 보고되지 않았습니다. 이는 전체 PDF 부재를 의미하지는 않습니다.
- **해석 범위** · 평가 단위가 개발 세트에 한정됨.
  - 결과는 WMT 2014 EN-DE 개발 세트(newstest2013) 단일 설정에서만 확인되며, 테스트 세트 일반화나 더 긴 시퀀스 외삽 성능은 본 실험 결과로 입증되지 않았습니다.

### 추가 확인이 필요한 사항

- 행 (E)의 학습된 위치 임베딩 상세 하이퍼파라미터는 읽은 범위에서 보고되지 않음
- 테스트 세트 및 더 긴 시퀀스 외삽에 대한 결과는 본 실험 설계에서 확인되지 않음

## E007

**Training speed / cost of base vs big Transformer on eight P100 GPUs**

**비교 설계** · Timing measurement: base model \~0.4 s/step, 100K steps (12 hours); big model 1.0 s/step, 300K steps (3.5 days) on one machine with 8 P100 GPUs.

**평가 절차** · Adam optimizer, warmup\_steps=4000, label smoothing εls=0.1; base 100K steps, big 300K steps; step time measured on one machine with 8 P100 GPUs.

**실험 조건** · Transformer base vs Transformer big

### 핵심 결과

베이스 모델은 스텝당 약 0.4초, 100K 스텝, 약 12시간; 빅 모델은 스텝당 1.0초, 300K 스텝, 3.5일(8 P100 GPU 1대). 표 2 기준 훈련 비용 FLOPs는 베이스 3.3·10^18, 빅 2.3·10^19로 빅 모델이 약 7배 더 높은 연산 비용을 소요함. 두 모델 모두 WMT 2014 EN-DE/EN-FR에서 학습되었으며, 빅 모델이 더 높은 BLEU(EN-DE 28.4, EN-FR 41.0)를 기록했으나 훈련 시간과 연산 비용이 더 큼.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 훈련 속도/비용 비교에 필요한 주요 수치(스텝당 시간, 총 스텝, 총 시간, FLOPs)는 페이지 7\~8 텍스트와 표 2에서 직접 확인됨.
  - 제공된 페이지(7, 8) 범위 내에서 해당 비교에 대한 누락된 보고는 확인되지 않음. 전체 PDF(11페이지) 중 미제공 페이지에 대한 단정은 불가.
- **해석 범위** · 표 2의 훈련 비용(FLOPs)은 추정치이며, 파라미터 수는 측정되지 않음.
  - FLOPs는 학습 시간 × GPU 수 × GPU 단정밀도 추산치로 산출된 추정치이며, 실제 측정된 런타임이나 파라미터 수는 아님. 따라서 FLOPs 차이만으로 실제 벽시계 시간 차이를 완전히 설명할 수 없음.

## E008

**Interpretability of attention heads**

**비교 설계** · Qualitative inspection: attention distributions from models; individual heads learn different tasks and exhibit syntactic/semantic behavior (appendix examples).

**평가 절차** · Inspect attention distributions; present and discuss examples in the appendix.

**인용 검증 실패** · 표시할 검증된 분석 결과가 없습니다.

## E009

**Restricted self-attention for long sequences (proposed future direction)**

**비교 설계** · Theoretical/complexity comparison only: self-attention restricted to neighborhood size r increases path length to O(n/r); planned future work, not empirically run in this paper.

**평가 절차** · Complexity analysis from Table 1; no empirical run reported.

**실험 조건** · 완전 셀프 어텐션 vs 제한된 셀프 어텐션(이웃 크기 r)

### 핵심 결과

제한된 셀프 어텐션은 계층당 복잡도를 O(n²·d)에서 O(r·n·d)로 낮추지만, 최대 경로 길이를 O(1)에서 O(n/r)로 증가시켜 장거리 의존성 학습 경로가 길어짐. 이는 이론적 트레이드오프이며, 본 논문에서 검증된 경험적 결과는 아님.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · 제한된 셀프 어텐션은 '미래 연구 계획'으로만 명시되며, 경험적 결과는 없음.
  - 제한된 셀프 어텐션의 실제 번역 성능(예: BLEU), 학습 곡선, 런타임 등은 본 논문에서 실험적으로 보고되지 않음. 이 관찰은 지금까지 읽은 자료(6\~7페이지) 기준이며, 나머지 페이지는 미제공.
- **해석 범위** · 복잡도 표기만 존재하며 정량적 실험 결과나 수치적 교차점은 없음.
  - r의 구체적 수치, n/r에서의 정확한 크로스오버 지점, 파라미터 수, 실제 측정된 런타임 등은 제공되지 않음. 파라미터 수는 런타임을 의미하지 않음.

### 추가 확인이 필요한 사항

- r의 구체적 값
- 실제 성능 지표(BLEU 등)
- 실측 런타임 또는 파라미터 수
- n/r에서의 수치적 교차점

## E010

**Positional encoding extrapolation to longer sequences**

**비교 설계** · Design rationale (not a separate empirical run): sinusoidal chosen because it may allow extrapolation to longer sequence lengths than seen in training; row (E) shows learned embeddings give nearly identical results on dev set.

**평가 절차** · Same ablation protocol as Table 3 row (E).

**실험 조건** · sinusoidal positional encoding (base model) vs learned positional embeddings (Table 3 row E)

### 핵심 결과

On newstest2013 dev, sinusoidal positional encoding (base) achieves BLEU 25.8 and PPL 4.92; learned positional embeddings (row E) achieve BLEU 25.7 and PPL 4.92. The two are nearly identical on this dev set, but the paper provides no measured result on longer-than-training sequences, so the extrapolation rationale remains unverified by the reported experiments.

### 결과 해석과 적용 범위

- **보고상 확인 사항** · No longer-sequence evaluation results are present in the supplied text or Table 3.
  - The paper does not report any empirical experiment measuring extrapolation to sequence lengths longer than those seen in training. The extrapolation claim is a design rationale/hypothesis stated in prose, not a measured outcome in Table 3 or elsewhere in the read pages.
- **해석 범위** · Only dev-set BLEU and perplexity are reported for the two positional encoding variants.
  - The comparison is restricted to the WMT 2014 English-to-German development set newstest2013. A 0.1 BLEU difference (25.8 vs 25.7) is described as “nearly identical,” but nonsignificance or near-identical dev-set performance does not establish equivalence, nor does it support extrapolation behavior.

### 추가 확인이 필요한 사항

- No empirical extrapolation-to-longer-sequences results are reported in pages 6 or 9; whether sinusoidal actually extrapolates better than learned embeddings is unverified by the supplied text.

## 논문 분석 범위와 한계

- Table 3 rows (A)-(E) share Section 6.2 and Table 3; grouped as separate comparisons by distinct varied condition and rationale per the paper's own row-wise discussion. The restricted-attention and extrapolation items are theoretical/design rationale rather than separately run experiments. No separate appendix pages (beyond p007\_b002 mention) are supplied in the text, so visual evidence for attention-head examples is not page-attested.

---

이 보고서는 Agent가 PDF에서 추출한 분석입니다. 완료 상태는 처리 진행도를 뜻합니다.

[구조화 결과](inspection.json) · [실행 상태](run_status.json)
