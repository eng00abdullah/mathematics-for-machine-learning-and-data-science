# 03 - Confidence Intervals - Margin of Error

Now the formula. The margin of error comes from asking: how far from $\mu$ do sample means usually land?

## z-scores and critical values

For any normal distribution, about 68% of the curve lies within one standard deviation of the mean and about 95% within two. A point's distance from the mean, measured in standard deviations, is its **z-score**. Standardising — subtract the mean, divide by the standard deviation — turns any normal into the standard normal $N(0,1)$, where z-scores are just the values on the axis.

For exactly 95% in the middle of the standard normal, the cut-off points are $-1.96$ and $+1.96$. These cut-offs are called **critical values**. In quantile notation, $-1.96$ is $z_{0.025}$ (2.5% of the curve to its left) and $+1.96$ is $z_{0.975}$ (97.5% to its left). With significance level $\alpha$, the critical values are $z_{\alpha/2}$ and $z_{1-\alpha/2}$. For $\alpha = 0.10$ they are $z_{0.05} \approx -1.65$ and $z_{0.95} \approx 1.65$, enclosing 90%.

Critical values come from a table or a library, not from hand calculation — in code, `stats.norm.ppf(0.975)` gives 1.9600.

## From critical value to margin of error

$\bar{X}$ is normal with mean $\mu$ and variance $\sigma^2/n$, so its standard deviation — the **standard error** — is $\sigma/\sqrt{n}$. The range containing 95% of sample means is $\mu \pm 1.96\,\sigma/\sqrt{n}$, which makes the margin of error

$$\text{MOE} = z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}}$$

That range is a statement about $\bar{x}$, but a few lines of inequality algebra (subtract $\mu$, subtract $\bar{x}$, multiply by $-1$ and flip the inequality signs) turn it into a statement about $\mu$:

$$P\!\left(\bar{x} - z_{1-\alpha/2}\frac{\sigma}{\sqrt{n}} \le \mu \le \bar{x} + z_{1-\alpha/2}\frac{\sigma}{\sqrt{n}}\right) = 1 - \alpha$$

So the confidence interval is $\bar{x} \pm \text{MOE}$, as promised.

The chart below plots the margin of error against $n$ for $\sigma = 25$ cm at 95% confidence. The $1/\sqrt{n}$ decay is fast at first, then painfully slow — going from $n = 49$ (MOE 7.0 cm) to MOE 3 cm needs $n = 267$.

![](../Charts/chart-margin-of-error-n.png)

## What if the population is not normal?

It mostly does not matter. What the derivation needs is the distribution of $\bar{X}$, and by the **central limit theorem** that is approximately normal with mean $\mu$ and variance $\sigma^2/n$ once $n$ is large enough, whatever the population looks like. Same formula.

Next video: the calculation steps, listed in order.
