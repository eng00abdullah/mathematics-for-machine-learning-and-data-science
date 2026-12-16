# 13 - Bayes Theorem - Mathematical Formula

نفس مثال المرض، دلوقتي جبر. خلي $A$ = مريض، $B$ = طلع positive. عايزين $P(A \mid B)$، وعارفين $P(A) = 0.0001$، $P(A') = 0.9999$، $P(B \mid A) = 0.99$، $P(B \mid A') = 0.01$.

ابدأ من التعريف $P(A \mid B) = P(A \cap B)/P(B)$، وبعدين فك الجزئين بالـ product rule. البسط $P(A \cap B) = P(A)P(B \mid A)$. المقام بيتقسم للطريقتين الـ disjoint للطلوع positive (مريض واتكشف، أو سليم وإنذار كاذب):

$$P(B) = P(A)P(B \mid A) + P(A')P(B \mid A')$$

تجميعهم بيدي **Bayes theorem**:

$$P(A \mid B) = \frac{P(A)\,P(B \mid A)}{P(A)\,P(B \mid A) + P(A')\,P(B \mid A')}$$

عوّض بالأرقام:

$$P(\text{sick} \mid \text{positive}) = \frac{0.0001 \times 0.99}{0.0001 \times 0.99 + 0.9999 \times 0.01} \approx 0.0098$$

نفس ناتج عدّ 99 من 10,098 شخص — الـ formula هي حجة العدّ وحجم السكان ملغي منها. اقراها: (prior) × (مدى مناسبة B لـ A)، متطبعة على كل طرق حدوث B.

الـ chart اللي تحت نفس صورة الفيديو اللي فات: true قصاد false positives، و prior قصاد posterior.

![](../Charts/chart-bayes-disease.png)

المحاضرة بتخلص بالإشارة لـ Monty Hall lab — مسألة conditional probability تانية الـ simulation والتحليل يقدروا يتقارنوا فيها.
