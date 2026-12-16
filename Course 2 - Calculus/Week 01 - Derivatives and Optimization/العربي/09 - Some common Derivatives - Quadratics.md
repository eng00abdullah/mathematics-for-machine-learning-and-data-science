# 09 - Some common Derivatives - Quadratics

أبسط quadratic: $y = x^2$، parabola. الـ tangents شمال الـ $y$-axis slope بتاعها سالب، ويمينها موجب، وعند القاع الـ slope صفر.

## عددياً عند $x = 1$

هنا $y = 1$. Secant slopes $\frac{\Delta f}{\Delta x}$ لـ $\Delta x$ بيصغر:

| $\Delta x$ | $\Delta f = (1+\Delta x)^2 - 1$ | slope $\Delta f / \Delta x$ |
|---|---|---|
| 1 | $4 - 1 = 3$ | 3 |
| 1/2 | $2.25 - 1 = 1.25$ | 2.5 |
| 1/4 | $1.5625 - 1 = 0.5625$ | 2.25 |
| 1/8 | | 2.125 |
| 1/16 | | 2.0625 |
| 1/1000 | | 2.001 |

الـ slopes رايحة لـ 2، فالـ tangent عند $x=1$ slope بتاعه 2 — اللي هو $2 \times 1$. (`week01_code.py` بيطلع الجدول ده.)

## رسمياً

$$\frac{\Delta f}{\Delta x} = \frac{(x+\Delta x)^2 - x^2}{\Delta x} = \frac{2x\Delta x + \Delta x^2}{\Delta x} = 2x + \Delta x \;\xrightarrow[\Delta x \to 0]{}\; 2x$$

$$f(x) = x^2 \qquad\Longrightarrow\qquad f'(x) = 2x$$

الـ chart اللي تحت بيعرض الـ parabola مع كام tangent، جنب الـ derivative بتاعها $2x$ — سالب على الشمال، موجب على اليمين، صفر عند الـ minimum.

![](../Charts/chart-quadratic-derivative.png)

> غلطات في الـ transcript: لـ $\Delta x = 1/4$، $\Delta f$ متقري 0.56 (هو 0.5625) و slope $\Delta x = 1/16$ متقري 2.065 (هو 2.0625). وكمان "an integral of 1 over 1,000" المفروض "an interval".
