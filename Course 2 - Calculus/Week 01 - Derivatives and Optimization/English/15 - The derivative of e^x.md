# 15 - The derivative of e^x

The claim: $y = e^x$ is its own derivative. At the point $(x, e^x)$ the height is $e^x$ and the tangent slope is also $e^x$.

Numerical check at $x = 2$, where $e^2 \approx 7.39$. Secant slopes $\frac{e^{2+\Delta x} - e^2}{\Delta x}$:

| $\Delta x$ | $\Delta f$ | slope |
|---|---|---|
| 1 | $e^3 - e^2 \approx 12.70$ | 12.70 |
| 1/2 | $\approx 4.79$ | 9.59 |
| 1/4 | $\approx 2.10$ | 8.39 |
| 1/8 | | 7.87 |
| 1/16 | | 7.62 |
| 1/1000 | | 7.39 |

The slopes approach $e^2 \approx 7.39$ itself. This happens at every point:

$$\frac{d}{dx} e^x = e^x$$

The chart below shows $e^x$ with its tangent at $x = 2$ on the left; the right panel is its inverse $\log$, next video.

![](../Charts/chart-exp-log-derivative.png)
