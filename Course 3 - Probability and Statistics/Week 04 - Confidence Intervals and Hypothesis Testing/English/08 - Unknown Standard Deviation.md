# 08 - Unknown Standard Deviation

Everything so far assumed $\sigma$ known, which almost never happens. The fix is one substitution plus one adjustment.

## Replace sigma with s, z with t

Estimate $\sigma$ from the sample itself, using the sample standard deviation $s$. But then the standardised quantity

$$T = \frac{\bar{X} - \mu}{s/\sqrt{n}}$$

no longer follows a standard normal distribution — $s$ is itself random, which adds extra uncertainty. Instead $T$ follows **Student's t-distribution**: bell-shaped and symmetric like the normal, but with fatter tails, meaning values far from the centre are more likely.

So the margin of error must use a t critical value instead of a z one:

$$\bar{x} \pm t_{1-\alpha/2,\,n-1}\,\frac{s}{\sqrt{n}}$$

Side by side: known $\sigma$ → $\sigma$ in the formula and a z-score; unknown $\sigma$ → $s$ in the formula and a t-score. Using $s$ with a z critical value would understate the uncertainty and give intervals that cover $\mu$ less often than promised.

## Degrees of freedom

There is not one t-distribution but a family, indexed by **degrees of freedom** $\nu = n - 1$. Small $\nu$: very fat tails. As $\nu$ grows the t curve approaches the standard normal, which makes sense — with more data, $s$ gets closer to $\sigma$, and knowing $\sigma$ is exactly the normal case.

The chart below compares t curves for $\nu = 1, 5, 10, 30$ against the standard normal. The fat tails at $\nu = 1$ are dramatic; by $\nu = 30$ the curves are hard to tell apart.

![](../Charts/chart-t-vs-normal.png)

The price of not knowing $\sigma$ shows up in the critical values. For 95% confidence: $t = 12.706$ at $\nu = 1$, $2.571$ at $\nu = 5$, $2.262$ at $\nu = 9$, $2.042$ at $\nu = 30$, approaching $z = 1.960$ (values from `week04_code.py`). Wider intervals, honestly reflecting the extra uncertainty.

Example: the height sample used later in the week has $\bar{x} = 68.442$ inches, $s = 3.113$, $n = 10$. The 95% interval is $68.442 \pm 2.262 \times 3.113/\sqrt{10} = 68.442 \pm 2.227$, i.e. $(66.22,\ 70.67)$ inches.

Next video: intervals for a proportion instead of a mean.
