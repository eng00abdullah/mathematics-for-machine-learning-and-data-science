# 09 - Skewness and Kurtosis: Moments of a Distribution

Mean and variance describe a distribution well, but not completely. The next two videos add **skewness** and **kurtosis**, and both are built from **moments**.

The $k$-th moment of $X$ is simply

$$E[X^k] = \sum_i p_i\, x_i^k$$

for a discrete variable taking values $x_i$ with probabilities $p_i$. You already know the first two:

- 1st moment: $E[X]$, the mean.
- 2nd moment: $E[X^2]$, related to the variance ($\mathrm{Var}(X) = E[X^2] - E[X]^2$; it becomes the variance itself once the variable is centered).

Then $E[X^3]$ is the third moment, $E[X^4]$ the fourth, and so on. The pattern of the next two videos: when the first two moments cannot tell two distributions apart, go to the third; when the third also fails, go to the fourth.

## Example

$X$ takes $-2$ with probability $1/3$, $0$ with probability $1/6$, and $1$ with probability $1/2$. The lecture leaves the arithmetic to you; from `week02_code.py`:

| Moment | Calculation | Value |
|---|---|---|
| $E[X]$ | $\frac13(-2) + \frac16(0) + \frac12(1)$ | $-1/6 \approx -0.167$ |
| $E[X^2]$ | $\frac13(4) + \frac16(0) + \frac12(1)$ | $11/6 \approx 1.833$ |
| $E[X^3]$ | $\frac13(-8) + \frac16(0) + \frac12(1)$ | $-13/6 \approx -2.167$ |
| $E[X^4]$ | $\frac13(16) + \frac16(0) + \frac12(1)$ | $35/6 \approx 5.833$ |

Notice how the higher powers amplify the far value $-2$: it contributes $-8/3$ to the third moment and $16/3$ to the fourth, dominating both. That sensitivity to far-away values is exactly what makes the third and fourth moments useful for detecting tails — and also what makes them unstable in practice, since one extreme data point can dominate them.
