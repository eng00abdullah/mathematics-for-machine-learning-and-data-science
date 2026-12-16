# 07 - Sum of Gaussians

A computer system's total response time is processing time plus network latency: $R = T + L$. Suppose

- $T$ is Gaussian with mean 10 ms, standard deviation 2 ms,
- $L$ is Gaussian with mean 5 ms, standard deviation 1 ms,
- $T$ and $L$ are independent.

Simulate 10000 of each, add them pairwise, and the histogram of $R$ is still bell-shaped: **the sum of independent Gaussians is Gaussian**. Only the parameters need working out.

Mean, by linearity of expectation (no independence needed):

$$\mu_R = E[T + L] = E[T] + E[L] = 10 + 5 = 15 \text{ ms}$$

Variance: here independence is essential. For independent variables, variances add:

$$\mathrm{Var}(R) = \mathrm{Var}(T) + \mathrm{Var}(L) = 2^2 + 1^2 = 5$$

so $\sigma_R = \sqrt{5} \approx 2.236$ ms. Note the standard deviations do **not** add ($2 + 1 = 3$ would be wrong); the variances add, then you take the square root. Intuition: the two errors sometimes cancel, so the total spread is less than the sum of the spreads.

The chart below shows the two components and the simulated sum against the $N(15, 5)$ curve. In `week02_code.py` the 10000 simulated sums have mean 14.975 and standard deviation 2.211, close to 15 and 2.236.

![](../Charts/chart-sum-of-gaussians.png)

In general, if $X \sim N(\mu_X, \sigma_X^2)$ and $Y \sim N(\mu_Y, \sigma_Y^2)$ are independent, then for constants $a$ and $b$:

$$aX + bY \sim N\big(a\mu_X + b\mu_Y,\ a^2\sigma_X^2 + b^2\sigma_Y^2\big)$$

> Transcript slips: "variance of $r$" in the middle should be variance of $L$, and the sentence giving the resulting standard deviation garbles it as 5 — the variance is 5, the standard deviation is $\sqrt5 \approx 2.236$.
