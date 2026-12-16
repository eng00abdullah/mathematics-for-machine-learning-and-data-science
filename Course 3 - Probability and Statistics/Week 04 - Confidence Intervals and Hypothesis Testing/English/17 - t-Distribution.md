# 17 - t-Distribution

A review of video 08, now framed for hypothesis testing. Heights are modelled as Gaussian with parameters $\mu$ and $\sigma$, both unknown in practice.

## z statistic vs t statistic

If $\sigma$ were known, standardising the sample mean gives the **z statistic**:

$$Z = \frac{\bar{X} - \mu}{\sigma/\sqrt{n}} \sim N(0,1)$$

With $\sigma$ unknown, replace it by its sample estimate $s$, where

$$s = \sqrt{\frac{\sum_{i=1}^{n}(X_i - \bar{X})^2}{n-1}}$$

(note the $n-1$: that is what makes $s^2$ an unbiased estimate of $\sigma^2$). The result is the **t statistic**:

$$T = \frac{\bar{X} - \mu}{s/\sqrt{n}}$$

$T$ does not follow a standard normal. It follows Student's t-distribution, because the denominator is now random too, and that extra uncertainty fattens the tails: extreme values are more likely than the normal predicts.

> Correction: the lecture describes the z statistic as "the sample mean minus $\mu$ divided by the sample standard deviation" — the divisor should be $\sigma/\sqrt{n}$, the standard error, not $\sigma$ alone (and for z it is the population $\sigma$, not the sample one). The t formula given right after has the $\sqrt{n}$ in place.

## Degrees of freedom

The t-distribution has one parameter, the **degrees of freedom** $\nu$, written $T \sim t_\nu$. For one sample, $\nu = n - 1$ — for the height sample, $n = 10$ gives $\nu = 9$. It depends only on how much data you collected, not on $\mu$ or $\sigma$.

As $\nu$ grows, the t curve approaches the standard normal; by $\nu \approx 30$ they are nearly identical, which is one reason "30 samples" is the rule of thumb. The chart below (same as video 08) shows the convergence: fat tails at $\nu = 1$, almost normal by $\nu = 30$.

![](../Charts/chart-t-vs-normal.png)

Rule of thumb for everything that follows: Gaussian population, unknown $\sigma$ → t statistic with $\nu = n - 1$.

Next video: redoing the height tests with the t statistic.
