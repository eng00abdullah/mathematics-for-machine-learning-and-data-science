# Cheat Sheet - Week 01: Derivatives and Optimization

## الفكرة الأساسية

الـ derivative هو instantaneous rate of change = slope الـ tangent line عند نقطة. هو limit secant slopes لما الفترة تصغر:

$$f'(x) = \lim_{\Delta x \to 0} \frac{f(x+\Delta x) - f(x)}{\Delta x} = \frac{dy}{dx}$$

Notation: Lagrange $f'(x)$، Leibniz $\frac{dy}{dx}$ أو $\frac{d}{dx}f(x)$.

## Derivatives تتحفظ

| $f(x)$ | $f'(x)$ |
|---|---|
| constant $c$ | $0$ |
| line $ax + b$ | $a$ |
| $x^n$ | $n x^{n-1}$ |
| $1/x = x^{-1}$ | $-x^{-2} = -1/x^2$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $e^x$ | $e^x$ |
| $\log x$ (base $e$) | $1/x$ |
| inverse $g = f^{-1}$ | $g'(y) = 1/f'(x)$ حيث $y = f(x)$ |

## القواعد

- Scalar: $(c\,g)' = c\,g'$
- Sum: $(g + h)' = g' + h'$
- Product: $(g h)' = g'h + g h'$
- Chain: $\dfrac{d}{dt} g(h(t)) = g'(h(t)) \cdot h'(t)$ — outer derivative متقيّم عند الداخلي، مضروب في inner derivative.

## امتى الـ derivative مش موجود

Corner/cusp (مثلاً $|x|$ عند 0)، jump discontinuity، vertical tangent (مثلاً $x^{1/3}$ عند 0). مش continuous عند نقطة $\Rightarrow$ مش differentiable هناك.

## Optimization

Candidates الـ maximum/minimum (حيث $f$ differentiable): نقط $f'(x) = 0$ (tangent أفقي). Candidates كتير = local minima/maxima؛ أحسن واحدة هي global minimum/maximum. Slope $< 0$ معناه التحرك يمين بينزّل؛ slope $> 0$ معناه التحرك شمال بينزّل.

## Squared loss

$$\min_x \sum_i (x - a_i)^2 \quad\Longrightarrow\quad x = \text{average الـ } a_i$$

Power lines اتنين: midpoint $(a+b)/2$. تلاتة: $(a+b+c)/3$.

## Log loss

لـ 7 heads / 3 tails بـ $p = P(\text{heads})$: كبّر $g(p) = p^7(1-p)^3$، أو بالمثل كبّر $G(p) = 7\log p + 3\log(1-p)$، أو بالمثل صغّر log loss $-G(p)$.

$$G'(p) = \frac{7}{p} - \frac{3}{1-p} = 0 \;\Longrightarrow\; p = 0.7$$

Log بيحوّل حاصل الضرب لمجاميع (derivatives سهلة) واحتمالات صغيرة لأرقام سالبة قابلة للتعامل (مفيش underflow).

## الرقم e

$$e = \lim_{n\to\infty}\left(1 + \frac{1}{n}\right)^n \approx 2.71828$$

\$1 بفايدة 100% compound $n$ مرة في السنة بتبقى $(1+1/n)^n$؛ compound مستمر يديلك $e$.

## NumPy

```python
import numpy as np

def secant(f, x, dx):            # average rate of change
    return (f(x + dx) - f(x)) / dx

secant(lambda x: x**2, 1.0, 0.001)   # 2.001 -> derivative 2
secant(np.exp, 2.0, 0.001)           # 7.3928 -> e^2 = 7.3891
(1 + 1/365)**365                     # 2.714567 -> e
0.7**7 * 0.3**3                      # 0.00222, best coin
-(7*np.log(0.7) + 3*np.log(0.3))     # 6.1086, log loss at p = 0.7
```

## أرقام تفتكرها من المحاضرات

- العربية: average velocity 10–15 ثانية 16 m/s؛ تقدير 12–13 ثانية 15 m/s؛ واقفة 19–20 ثانية (265 m في الاتنين).
- Secant slopes $\to$ derivative: $x^2$ عند 1 $\to 2$؛ $x^3$ عند 0.5 $\to 0.75$؛ $1/x$ عند 1 $\to -1$؛ $e^x$ عند 2 $\to e^2 \approx 7.39$.
- البنوك بعد سنة: \$2 و \$2.25 و \$2.37؛ بعد 4 سنين: \$16 و \$25.63 و \$31.57.
- العملات: $P(\text{win})$ = 0.00222 ($p=0.7$) و 0.00098 ($p=0.5$) و 0.000075 ($p=0.3$)؛ الأمثل $p = 0.7$.
