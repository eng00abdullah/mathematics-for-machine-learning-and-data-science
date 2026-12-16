# 11 - Some common derivatives - Other power functions

دلوقتي واحدة "معقدة": $f(x) = 1/x = x^{-1}$، hyperbola. عند $x = 1$، $y = 1$، secant slopes:

| $\Delta x$ | slope |
|---|---|
| 1 | $\frac{1/2 - 1}{1} = -0.5$ |
| 1/2 | $\frac{2/3 - 1}{1/2} = -2/3 \approx -0.67$ |
| 1/4 | $-0.8$ |
| 1/8 | $\approx -0.89$ |
| 1/16 | $\approx -0.94$ |
| 1/1000 | $\approx -0.999$ |

بتقرب من $-1$. رسمياً:

$$\frac{1}{x+\Delta x} - \frac{1}{x} \text{ over } \Delta x = \frac{-\Delta x}{x(x+\Delta x)} \cdot \frac{1}{\Delta x} = \frac{-1}{x(x+\Delta x)} \;\xrightarrow[\Delta x \to 0]{}\; \frac{-1}{x^2}$$

$$f(x) = x^{-1} \qquad\Longrightarrow\qquad f'(x) = -x^{-2}$$

## الـ power rule

رص اللي عندنا: $(x^2)' = 2x^1$ و $(x^3)' = 3x^2$ و $(x^{-1})' = -1x^{-2}$. النمط: الأس ينزل كمعامل ضرب، وبعدين اطرح 1 من الأس. عموماً:

$$\frac{d}{dx} x^n = n x^{n-1}$$

أمثلة: $(x^{100})' = 100x^{99}$ و $(x^{-100})' = -100x^{-101}$. القاعدة الواحدة دي بتغطي lines ($x^1 \to 1$) و constants ($x^0 \to 0$) و quadratics و cubics وقوى سالبة.

الـ chart اللي تحت بيعرض الأمثلة التلاتة مع الـ derivatives بتاعتهم.

![](../Charts/chart-power-rule.png)

> غلطات في الـ transcript: الجبر في النص متلخبط ("x minus Delta x plus x" و "we have 1 minus 1 over x squared" — المفروض $-1/x^2$)، وفي ملخص النمط $x^2$ بيتقال إنها بتبقى "$2x$ to the minus 1" بدل $2x^1$. الصيغ النهائية كلها صح.
