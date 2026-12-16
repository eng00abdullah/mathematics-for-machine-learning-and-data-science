# 06 - Central Limit Theorem - Discrete Random Variable

The **central limit theorem (CLT)** is one of the most surprising results in statistics: take *any* distribution, however skewed, average $n$ i.i.d. samples from it, repeat many times, plot those averages — and as $n$ grows you get a **normal distribution**, no matter what you started with.

## Coin flips

Let $X$ be the number of heads in $n$ fair coin flips. For $n = 1$: $P(X=1) = P(X=0) = 1/2$, two flat bars, nothing bell-like. But watch $n = 2, 3, 4, 10$: the distribution of the head count becomes a bell. Counting heads is adding $n$ Bernoulli variables, and the CLT says the sum (equivalently the average) tends to Gaussian.

![](../Charts/chart-clt-coin-sums.png)

## Mean and variance of the sum

For $n$ flips with $P(\text{heads}) = p$:

$$\mu = np, \qquad \sigma^2 = np(1-p)$$

Fair coin ($p = 0.5$): $n=1$ gives mean 0.5, variance 0.25; $n=2$ gives 1 and 0.5; $n=3$ gives 1.5 and 0.75; $n=4$ gives 2 and 1; $n=10$ gives 5 and 2.5. The approximating normal curve uses exactly this mean and variance — that is the orange curve on the $n=10$ panel above.

> [!note] Slip in the lecture
> For $n = 2$ the transcript says the variance is "1.5". That is wrong: $np(1-p) = 2 \cdot 0.5 \cdot 0.5 = 0.5$. The other values (0.25, 0.75, 1, 2.5) are correct, so it is a one-off slip.
