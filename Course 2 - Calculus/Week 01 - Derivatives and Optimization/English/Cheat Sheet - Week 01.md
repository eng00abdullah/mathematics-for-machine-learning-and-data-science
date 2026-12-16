# Cheat Sheet - Week 01: Derivatives and Optimization

## Core idea

The derivative is the instantaneous rate of change = slope of the tangent line at a point. It is the limit of secant slopes as the interval shrinks:

$$f'(x) = \lim_{\Delta x \to 0} \frac{f(x+\Delta x) - f(x)}{\Delta x} = \frac{dy}{dx}$$

Notation: Lagrange $f'(x)$, Leibniz $\frac{dy}{dx}$ or $\frac{d}{dx}f(x)$.

## Derivatives to know by heart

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
| inverse $g = f^{-1}$ | $g'(y) = 1/f'(x)$ where $y = f(x)$ |

## Rules

- Scalar: $(c\,g)' = c\,g'$
- Sum: $(g + h)' = g' + h'$
- Product: $(g h)' = g'h + g h'$
- Chain: $\dfrac{d}{dt} g(h(t)) = g'(h(t)) \cdot h'(t)$ — outer derivative evaluated at the inside, times inner derivative.

## When the derivative does not exist

Corner/cusp (e.g. $|x|$ at 0), jump discontinuity, vertical tangent (e.g. $x^{1/3}$ at 0). Not continuous at a point $\Rightarrow$ not differentiable there.

## Optimization

Candidates for maximum/minimum (where $f$ is differentiable): points with $f'(x) = 0$ (horizontal tangent). Several candidates = local minima/maxima; the best one is the global minimum/maximum. Slope $< 0$ means moving right goes downhill; slope $> 0$ means moving left does.

## Squared loss

$$\min_x \sum_i (x - a_i)^2 \quad\Longrightarrow\quad x = \text{average of the } a_i$$

Two power lines: midpoint $(a+b)/2$. Three: $(a+b+c)/3$.

## Log loss

For 7 heads / 3 tails with $p = P(\text{heads})$: maximize $g(p) = p^7(1-p)^3$, equivalently maximize $G(p) = 7\log p + 3\log(1-p)$, equivalently minimize the log loss $-G(p)$.

$$G'(p) = \frac{7}{p} - \frac{3}{1-p} = 0 \;\Longrightarrow\; p = 0.7$$

Log turns products into sums (easy derivatives) and tiny probabilities into manageable negative numbers (no underflow).

## The number e

$$e = \lim_{n\to\infty}\left(1 + \frac{1}{n}\right)^n \approx 2.71828$$

\$1 at 100% interest compounded $n$ times a year becomes $(1+1/n)^n$; continuous compounding gives $e$.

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

## Numbers to remember from the lectures

- Car: 10–15 s average velocity 16 m/s; 12–13 s estimate 15 m/s; stopped at 19–20 s (265 m both).
- Secant slopes $\to$ derivative: $x^2$ at 1 $\to 2$; $x^3$ at 0.5 $\to 0.75$; $1/x$ at 1 $\to -1$; $e^x$ at 2 $\to e^2 \approx 7.39$.
- Banks after 1 year: \$2, \$2.25, \$2.37; after 4 years: \$16, \$25.63, \$31.57.
- Coins: $P(\text{win})$ = 0.00222 ($p=0.7$), 0.00098 ($p=0.5$), 0.000075 ($p=0.3$); optimal $p = 0.7$.
