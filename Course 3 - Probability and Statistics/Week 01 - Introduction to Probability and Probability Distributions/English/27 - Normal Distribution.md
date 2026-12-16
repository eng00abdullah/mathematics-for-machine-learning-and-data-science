# 27 - Normal Distribution

The **normal (Gaussian) distribution**: bell curve, everywhere in statistics and ML. Intuition first: binomial PMFs for $n = 2, 3, \dots, 100$ tosses morph into a bell shape — for large $n$, Binomial is well approximated by a normal curve. Check: $\text{Bin}(100, 0.5)$ has $P(X = 50) \approx 0.0796$; the matching normal ($\mu = 50$, $\sigma = 5$) has peak height $1/(\sigma\sqrt{2\pi}) \approx 0.0798$.

Building the formula from $e^{-x^2/2}$: shift the center to $\mu$ (the **mean**), widen with $\sigma$ (the **standard deviation**, spread), then divide by $\sigma\sqrt{2\pi}$ so the area is 1:

$$f_X(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x-\mu)^2}{2\sigma^2}}, \qquad X \sim \mathcal{N}(\mu, \sigma^2)$$

Note the convention: the second parameter is $\sigma^2$, the **variance**, not $\sigma$. Curve is symmetric about $\mu$, positive everywhere (tiny in the far tails), range all real numbers.

**Standard normal**: $\mu = 0$, $\sigma = 1$. Any normal converts to it by **standardization**:

$$z = \frac{x - \mu}{\sigma}$$

Example: $X \sim \mathcal{N}(2, 2.5^2)$, value $x = 7$ gives $z = (7-2)/2.5 = 2$, i.e. 2 standard deviations above the mean, $P(X \le 7) \approx 0.977$. Standardizing lets you compare variables measured on different scales.

Areas to know (68-95-99.7 rule): within $1\sigma$: 68.27%, $2\sigma$: 95.45%, $3\sigma$: 99.73%. Also $P(Z > 1.96) \approx 0.025$.

The chart below shows how $\mu$ and $\sigma$ change the curve, and the 68-95-99.7 shading.

![](../Charts/chart-normal.png)

Uses: heights, weights, IQ, channel noise, sums of many small independent effects — and many ML models quietly assume normality, so check whether that fits your data.

> [!note] Transcript slips
> Two fixes. (1) Widening: the transcript says "dividing the exponent by 3" for $\sigma = 3$; in the formula the exponent is $-(x-\mu)^2/(2\sigma^2)$, i.e. divided by $2\sigma^2 = 18$. (2) The CDF area: the transcript says "it can be computed analytically" — the normal CDF has *no* elementary closed form, which is exactly why tables (old days) and software (now) are used.
