# 15 - The derivative of e^x

الادعاء: $y = e^x$ هي الـ derivative بتاعة نفسها. عند النقطة $(x, e^x)$ الارتفاع $e^x$ و tangent slope كمان $e^x$.

تحقق عددي عند $x = 2$، حيث $e^2 \approx 7.39$. Secant slopes $\frac{e^{2+\Delta x} - e^2}{\Delta x}$:

| $\Delta x$ | $\Delta f$ | slope |
|---|---|---|
| 1 | $e^3 - e^2 \approx 12.70$ | 12.70 |
| 1/2 | $\approx 4.79$ | 9.59 |
| 1/4 | $\approx 2.10$ | 8.39 |
| 1/8 | | 7.87 |
| 1/16 | | 7.62 |
| 1/1000 | | 7.39 |

الـ slopes بتقرب من $e^2 \approx 7.39$ نفسه. ده بيحصل عند كل نقطة:

$$\frac{d}{dx} e^x = e^x$$

الـ chart اللي تحت بيعرض $e^x$ مع الـ tangent بتاعها عند $x = 2$ على الشمال؛ اللوحة اليمين هي الـ inverse بتاعها $\log$، الفيديو الجاي.

![](../Charts/chart-exp-log-derivative.png)
