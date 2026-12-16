# 09 - Some common Derivatives - Quadratics

The simplest quadratic: $y = x^2$, a parabola. Tangents on the left of the $y$-axis have negative slope, on the right positive slope, and at the bottom the slope is 0.

## Numerically at $x = 1$

Here $y = 1$. Secant slopes $\frac{\Delta f}{\Delta x}$ for shrinking $\Delta x$:

| $\Delta x$ | $\Delta f = (1+\Delta x)^2 - 1$ | slope $\Delta f / \Delta x$ |
|---|---|---|
| 1 | $4 - 1 = 3$ | 3 |
| 1/2 | $2.25 - 1 = 1.25$ | 2.5 |
| 1/4 | $1.5625 - 1 = 0.5625$ | 2.25 |
| 1/8 | | 2.125 |
| 1/16 | | 2.0625 |
| 1/1000 | | 2.001 |

The slopes head to 2, so the tangent at $x=1$ has slope 2 — which is $2 \times 1$. (`week01_code.py` reproduces this table.)

## Formally

$$\frac{\Delta f}{\Delta x} = \frac{(x+\Delta x)^2 - x^2}{\Delta x} = \frac{2x\Delta x + \Delta x^2}{\Delta x} = 2x + \Delta x \;\xrightarrow[\Delta x \to 0]{}\; 2x$$

$$f(x) = x^2 \qquad\Longrightarrow\qquad f'(x) = 2x$$

The chart below shows the parabola with a few tangents, next to its derivative $2x$ — negative on the left, positive on the right, zero at the minimum.

![](../Charts/chart-quadratic-derivative.png)

> Transcript slips: for $\Delta x = 1/4$, $\Delta f$ is read as 0.56 (it is 0.5625) and the $\Delta x = 1/16$ slope as 2.065 (it is 2.0625). Also "an integral of 1 over 1,000" should be "an interval".
