# 13 - p-Value

"Reject $H_0$ if $\bar{x}$ is much larger than 66.7" needs a definition of "much". The p-value provides it.

## Setup

Height test, right-tailed: $H_0: \mu = 66.7$, $H_1: \mu > 66.7$, with $\sigma = 3$ assumed known, $n = 10$, observed $\bar{x} = 68.442$. If $H_0$ is true, $\bar{X}$ is normal with mean 66.7 and standard deviation $3/\sqrt{10} \approx 0.949$.

If 68.442 is enough to reject, then any larger $\bar{x}$ should also reject. So the Type I error probability of that rule is $P(\bar{X} > 68.442 \mid \mu = 66.7)$ — the area in the right tail beyond the observed value. That area is the **p-value**:

> The p-value is the probability, assuming $H_0$ is true, that the test statistic takes a value as extreme as, or more extreme than, the one observed — where "extreme" means in the direction of $H_1$.

Decision rule: if $p < \alpha$, reject $H_0$; if $p > \alpha$, the evidence is not strong enough and you do not reject.

## The three tails, computed

Standardising first: $z = (68.442 - 66.7)/(3/\sqrt{10}) \approx 1.836$.

- **Right-tailed**: $p = P(Z > 1.836) \approx 0.0332 < 0.05$. Reject $H_0$: evidence that mean height increased.
- **Two-tailed**: $p = P(|\bar{X} - 66.7| > 1.742) \approx 0.0663$, exactly double, since both tails count. Now $p > 0.05$: do not reject. Same data, different question, different conclusion.
- **Left-tailed**: needs a sample below 66.7, so imagine $\bar{x} = 64.252$ instead. Then $z \approx -2.580$ and $p = P(Z < -2.580) \approx 0.0049 < 0.05$ (even $< 0.01$). Reject $H_0$ in favour of a decrease.

> Correction: the lecture gives the right-tailed p-value as 0.332, twice. That is a decimal slip — the correct value is 0.0332, which is also the only value consistent with the lecture's own two-tailed p-value of 0.0663 (double the one-tailed one) and with its conclusion to reject at $\alpha = 0.05$. If $p$ really were 0.332, nothing would be rejected.

The chart below shades the p-value area for the right-tailed test, with the $\alpha = 0.05$ cut-off at $z = 1.645$ for comparison: the observed $z = 1.836$ clears it.

![](../Charts/chart-p-value.png)

Working with $\bar{X}$ or with the standardised $z$ is the same test — standardising just moves the picture to $N(0,1)$, and the p-value is unchanged.

Next video: critical values — the same decision made from a threshold fixed in advance.
