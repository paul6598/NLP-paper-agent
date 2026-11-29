# Smooth Action Chunking 직접 점검

2026-11-17. arXiv:2610.39451v1, 2026-10-29 공개본, 전체 8페이지. [공식 원문](https://arxiv.org/abs/2610.39451v1), [저장 PDF](../paper/Smooth_Action_Chunking_2610.39451v1.pdf). 별도 부록은 이 PDF에 없으며 외부 코드·영상·실험 재현은 점검하지 않았다. assistant가 본문 전체와 p.4–7 표·figure 이미지를 확인해 작성했다. 아래 기준은 OpenRouter 실행 전에 고정한 개발용 참조이며 독립적인 사람 gold가 아니다.

## 연구 내용과 긍정적 근거

주장은 chunk 내부의 매끄러움과 chunk 경계의 연결을 분리한다. MP basis 표현은 내부 commanded jerk를 줄이고, 추론 시 conditioning은 경계 불연속을 줄인다. 동일 +MP 가중치에서 conditioning을 켜므로 재학습 효과와 구분한다. ACT/DiT, simulation/실제 ALOHA에서 평가하고 commanded jerk와 executed jerk를 구분하며, blending이 더 좋은 지표도 공개한다. 논문에 문제가 있다는 결론을 전제할 수 없다.

## 직접 평가한 핵심 쟁점

1. **성공률 결론의 적용 범위:** p.5는 simulation DiT Transfer Cube의 85.7→77.3 감소와 p=.01 예외를 명시한다. abstract/결론의 비열등성 문구를 모든 조건으로 확대하면 안 된다. 비유의한 차이 검정과 비열등성 입증은 별개다. p.5는 margin을 제시하지만 비열등성 confidence bound·paired discordant counts를 제공하지 않아 PDF 수치만으로 독립 검산하기 어렵다. 잘못된 실험임을 확정한 것은 아니다.
2. **실행 스케줄 교란:** p.4 및 p.8에서 conditioning 조건만 inference 동안 경과한 단계를 skip하지 않는다고 밝힌다. 지연·executed jerk·완료 시간 차이를 순수 conditioning 효과로 모두 귀속할 수 없다. 저자도 한계로 인정한다.
3. **baseline 대비 장단점:** p.5–7은 WS blending이 boundary/executed jerk에서 더 좋음을 명시한다. ACT에서 fresh prediction 보존은 conditioning의 장점이지만 DiT에서는 유지되지 않는다(p.6). 무조건 우월한 방법이라는 설명은 오답이다.
4. **실시간성:** RTX 6000 Ada, ACT 약33ms, DiT113ms, conditioning116ms, RTC205ms(p.7). conditioning 추가 비용이 작다는 것과 20ms step budget 충족은 다르다.
5. **평가 규모와 일반화:** 본 실험3seeds, 실제10episodes/seed이고 quasi-static·거의 unimodal한 과제다. 교란·빠른 동작·multimodal task 성능은 확인되지 않았다. 실제 성공 판정은 operator가 하며 구체적 판정 rubric·맹검 여부는 제한적이다. 주관적 편향이 발생했다는 증거로 취급하지 않는다.
6. **재현 정보:** LR·batch·training steps·input resolution·GPU·error-bar 의미·checkpoint 규칙은 보고돼 있다. optimizer 이름·seed 정수·1–5Hz filter의 구체적 설계는 PDF에서 확인되지 않는다. released implementations를 참조하므로 코드에도 없다고 단정하지 않는다.

## 그림·표에서 사전 대조한 사실

- Table I(a), p.5: DiT Transfer Cube success baseline85.7, +MP77.3.
- Table II(b), p.6: ACT Fold Cloth within-chunk jerk434.2→33.4, 약13.0배 감소.
- Table II(d), p.6: DiT Fold Cloth executed band jerk +MP12.81, +Cond12.53. 작은 평균차만으로 유의한 개선을 확정하지 않는다.
- Figure3(a), p.7: x tick -0.2,0.0,0.2,0.4s; Figure3(b):0.0,0.2,0.4s. 곡선 개별 수치나 정확한 교차점을 추정하지 않았다.

## 평가 설계

[참조 답안 22개](../data/smooth_action/reference.json)를 실행 전 고정하고 [모델 입력](../data/smooth_action/requests.json)에서 답·정답 근거를 분리했다. 보고/해석 판정16개는 issue8개, no_issue8개다. 수치문항은4개, 그림의 축 눈금2개다. 동일 모델의 text-only와 text+image를 비교한다. 이는 입력 모달리티 비교이며 Agent 대 baseline 비교가 아니다.

판정 precision/recall/F1·accuracy, 수치 element accuracy·문항 전체 exact match, 시각 전용 exact match, 인용 ID 존재율을 계산한다. 근거의 의미적 적합성과 설명 품질을 인용 ID 존재율로 대체하지 않는다. unknown은 확정 gold 문항에서 오답이며, 미확정 응답 수를 별도 표시한다. judge를 추가 호출해 같은 모델의 답을 정당화하지 않는다. 실제 paired episode 로그가 없어 논문 자체 McNemar p-value를 재계산한 결과는 아니다.
