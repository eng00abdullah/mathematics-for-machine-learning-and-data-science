# 15 - Power of a Test

So far everything was about Type I errors. Now the other side: if $H_0$ is actually false, how likely is the test to catch it?

## Beta and power

Keep the right-tailed height test: $\alpha = 0.05$, critical value 68.26, reject $H_0$ if $\bar{x} > 68.26$. Type I error can only happen at the single value $\mu = 66.7$. Type II error can happen at any $\mu > 66.7$, so its probability depends on which $\mu$ is true.

Suppose the true mean is $\mu = 70$. Then $\bar{X} \sim N(70,\ 3^2/10)$, and failing to reject means $\bar{x} \le 68.26$:

$$\beta = P(\bar{X} \le 68.26 \mid \mu = 70) \approx 0.033$$

> Correction: the lecture gives this probability as 0.33. The correct value is about 0.033 — the critical value 68.26 is roughly 1.83 standard errors below 70, so only about 3.3% of sample means fall under it. (Same factor-of-ten slip as the p-value in video 13.)

The **power** of the test at a given $\mu$ is the probability of correctly rejecting $H_0$ when that $\mu$ is the truth:

$$\text{power}(\mu) = 1 - \beta(\mu)$$

At $\mu = 70$: power $\approx 0.967$. At $\mu = 68$, closer to $H_0$ and harder to detect: power $\approx 0.392$, so $\beta \approx 0.608$ — the test would miss a real increase to 68 more often than not, with only $n = 10$. At $\mu = 66.7$ itself, "power" is exactly $\alpha = 0.05$, since rejecting there is the Type I error.

## The trade-off, as a curve

Power is a function of $\mu$: it starts at $\alpha$ when $\mu = 66.7$ and climbs towards 1 as $\mu$ moves away from $H_0$. The chart below plots it for $\alpha = 0.01, 0.05, 0.10$. Bigger $\alpha$ shifts the whole curve up — more power at every $\mu$, bought with more Type I errors. At $\mu = 70$ the powers are 0.875, 0.967 and 0.986 respectively.

![](../Charts/chart-power-curve.png)

For fixed $n$ there is no escaping the trade-off between $\alpha$ and $\beta$. The only way to make both small is more data: larger $n$ shrinks the standard error, separates the $H_0$ and true distributions, and lifts the power curve.

Next video: how to interpret test results without fooling yourself.
