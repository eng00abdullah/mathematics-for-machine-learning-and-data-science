# 07 - Central Limit Theorem - Continuous Random Variable

Same theorem, continuous case. Tech-support wait time $X \sim \text{Uniform}(0, 15)$ minutes (from Week 1): flat density, mean $\mu = 7.5$, variance $\sigma^2 = 18.75$.

Define $Y_n$ = average wait over $n$ calls. Simulate many repetitions for $n = 1, 2, 3, 4, 5$:

- $n=1$: histogram is flat, like the uniform itself.
- $n=2$: triangle, symmetric around 7.5.
- $n=3,4,5$: increasingly bell-shaped, still centered at 7.5, and narrower.

The green kernel-density curves in the lecture and the orange Gaussian curves below get harder and harder to tell apart as $n$ grows:

![](../Charts/chart-clt-uniform-means.png)

## Mean and variance of the average

For i.i.d. $X_i$ with mean $\mu$ and variance $\sigma^2$, and $Y_n = \frac{1}{n}\sum X_i$:

$$E[Y_n] = \mu, \qquad \text{Var}(Y_n) = \frac{\sigma^2}{n}$$

Why: linearity of expectation gives $E[Y_n] = \frac{1}{n} \cdot n\mu = \mu$. For variance, the $1/n$ comes out squared, independence turns variance of the sum into sum of variances, so $\text{Var}(Y_n) = \frac{1}{n^2} \cdot n\sigma^2 = \sigma^2/n$.

For the wait times: mean stays 7.5, variance is $18.75/n$ — 18.75, 9.375, 3.75, 0.625 for $n = 1, 2, 5, 30$. The simulation in `week03_code.py` matches these closely (18.767, 9.411, 3.732, 0.616).

> [!note] Slip in the lecture
> The transcript says "as n grows, so does the variance of the average". It is the opposite: variance *shrinks* like $\sigma^2/n$, which is exactly the narrowing in the histograms. The lecture itself says it correctly a minute later.

## Formal CLT, and practical notes

Standardize the average and it converges to a standard normal:

$$\frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} \;\longrightarrow\; N(0,1) \qquad \text{equivalently} \qquad \frac{\sum X_i - n\mu}{\sqrt{n}\,\sigma} \;\longrightarrow\; N(0,1)$$

- Standardizing makes different $n$ comparable, and it is the form Week 4 uses when $\mu$ and $\sigma$ are unknown.
- The uniform example looks Gaussian already at $n = 4$ or 5 because the uniform is symmetric and well-behaved. The safe general rule from the lecture: about $n \approx 30$. Very skewed populations need more.
- This holds whatever the original distribution is — that is the whole point.
