# 13 - Derivative of trigonometric functions

قارن slopes $\sin x$ بقيم $\cos x$ عند كام نقطة:

| $x$ | slope $\sin x$ | $\cos x$ |
|---|---|---|
| $-\pi$ | $-1$ | $-1$ |
| $-\pi/2$ | $0$ | $0$ |
| $0$ | $1$ | $1$ |
| $\pi/2$ | $0$ | $0$ |

مش صدفة:

$$(\sin x)' = \cos x$$

نفس اللعبة للـ cosine — slopes $\cos x$ ضد قيم $\sin x$ بتتطابق لحد إشارة:

| $x$ | slope $\cos x$ | $-\sin x$ |
|---|---|---|
| $-\pi$ | $0$ | $0$ |
| $-\pi/2$ | $1$ | $1$ |
| $0$ | $0$ | $0$ |
| $\pi/2$ | $-1$ | $-1$ |

$$(\cos x)' = -\sin x$$

الـ chart اللي تحت بيرسم كل function مع الـ derivative بتاعها dashed.

![](../Charts/chart-trig-derivatives.png)

## ليه (رسم هندسي)

على unit circle، خط قطري بزاوية $x$ إسقاطاته $\cos x$ (أفقي) و $\sin x$ (رأسي). زق الزاوية بـ $\Delta x$: الإسقاطات تتغير بـ $\Delta \cos x$ و $\Delta \sin x$، مكوّنة مثلث قائم صغير وتره $h \approx \Delta x$ (القوس) وزاويته العليا $\phi \to x$. من المثلث ده، $\Delta \sin x = h\cos\phi$ و $-\Delta \cos x = h\sin\phi$. في الـ limit:

$$\Delta \sin x \approx \Delta x \cos x, \qquad \Delta \cos x \approx -\Delta x \sin x$$

اقسم على $\Delta x$ وقاعدتين الـ derivative يقعوا. (الزوايا هنا بالـ radians — ده اللي بيخلي $h \approx \Delta x$ تشتغل.)

> غلطات في الـ transcript: الزاوية بتتسمى $\Phi$ و Theta في جملتين ورا بعض، و "negative cos x equals Delta x sine x" المفروض $-\Delta\cos x \approx \Delta x \sin x$.
