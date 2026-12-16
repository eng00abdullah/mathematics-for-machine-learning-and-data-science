# 19 - Probability Distributions (Discrete)

**Probability distribution** بيسرد كل قيمة الـ random variable يقدر ياخدها مع احتمالها. لـ $X$ = heads في 3 رميات fair، عدّ الـ sequences: طريقة واحدة لـ 0 heads، 3 طرق لـ 1، 3 طرق لـ 2، طريقة واحدة لـ 3، من أصل 8.

الدالة $p(x) = P(X = x)$ هي الـ **probability mass function (PMF)**. الشروط: $p(x) \ge 0$ لكل $x$، و $\sum_x p(x) = 1$.

| رميات $n$ | counts لـ $k = 0..n$ | PMF |
|---|---|---|
| 3 | 1, 3, 3, 1 | 0.125, 0.375, 0.375, 0.125 |
| 4 | 1, 4, 6, 4, 1 | 0.0625, 0.25, 0.375, 0.25, 0.0625 |
| 5 | 1, 5, 10, 10, 5, 1 | 0.031, 0.156, 0.313, 0.313, 0.156, 0.031 |

القيم اللي في النص بتكسب لأن sequences أكتر بتنتجها. التلاتة PMFs عندهم نفس الشكل الشبيه بالجرس — نفس العيلة بـ $n$ مختلفة، وهي الـ binomial distribution بتاعة الفيديو الجاي.

الجزء اليمين من الـ chart اللي تحت بيرسم التلاتة PMFs دول.

![](../Charts/chart-random-variable-pmf.png)

> [!note] غلطة في الـ transcript
> لـ 4 رميات الـ transcript بيقول "assign 1/16 to 1 and 4 heads". الصح **0 و 4** heads (نتيجتين الكل زي بعض)؛ 1 و 3 heads بياخدوا $4/16$ لكل واحدة، و 2 heads بتاخد $6/16$.
