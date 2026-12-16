# 17 - Bayesian Statistics - Updating Priors

الماكينة هي Bayes' theorem بس، اللي تعرفه أصلاً:

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

اقراها كتحديث: **posterior** $P(A\mid B)$ = **likelihood** $P(B\mid A)$ في **prior** $P(A)$، مقسوم على **evidence** $P(B)$ (احتمال رؤية $B$ أصلاً، بيتحسب بجمع الطريقتين اللي ممكن يحصل بيهم: $P(B) = P(B\mid A)P(A) + P(B\mid \neg A)P(\neg A)$).

## عملة عادلة ولا منحازة؟

عملة غامضة يا عادلة ($\theta = 0.5$) يا منحازة ($\theta = 0.8$). الاعتقاد المسبق: 75% عادلة، 25% منحازة. ارميها مرة: heads. حدّث:

$$P(\text{head}) = 0.5 \cdot 0.75 + 0.8 \cdot 0.25 = 0.575$$

$$P(\text{fair} \mid \text{head}) = \frac{0.5 \cdot 0.75}{0.575} \approx 0.652, \qquad P(\text{biased} \mid \text{head}) = \frac{0.8 \cdot 0.25}{0.575} \approx 0.348$$

Head واحدة حرّكت الاعتقاد من 75% عادلة لنزول حوالي 65% عادلة. الـ posteriors الاتنين لسه مجموعهم 1، زي ما لازم. لاحظ الاتجاه والحجم: دليل على الانحياز، بس رمية واحدة دليل ضعيف، فالحركة متواضعة. التناسب ده هو الأسلوب الـ Bayesian.

## الشكل العام

بدّل الأحداث بـ random variables: $Y$ للمجهول (هنا نوع العملة)، $X$ للدليل (هنا الرمية). لمتغيرات discrete، بـ PMFs:

$$P(Y = y \mid X = x) = \frac{P(X = x \mid Y = y)\,P(Y = y)}{P(X = x)}$$

فيه أربع تركيبات — discrete/continuous لكل من $X$ و $Y$ — والقاعدة ميكانيكية: استخدم PMF لمتغير discrete، و PDF لمتغير continuous. في ML المجهول عادة باراميتر، بيتكتب $\theta$ بدل $Y$:

$$P(\theta \mid \text{data}) \propto P(\text{data} \mid \theta)\,P(\theta)$$

الـ $\propto$ (يتناسب مع) لأن $P(\text{data})$ ثابت بمجرد ما البيانات تتثبت — هو بس بيعيد تحجيم المنحنى عشان تكامله يبقى 1، وإعادة التحجيم عمرها ما بتحرّك القمة. الفيديو الجاي بيستخدم ده بالظبط.
