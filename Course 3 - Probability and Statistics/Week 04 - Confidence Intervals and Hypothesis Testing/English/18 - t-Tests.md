# 18 - t-Tests

Same height tests as videos 12–13, but now $\sigma$ is unknown, so everything runs through the t statistic instead of $\bar{x}$ directly. The picture moves from being centred at 66.7 to being centred at 0.

Data: $n = 10$, $\bar{x} = 68.442$, and now also the sample standard deviation $s = 3.113$ inches. Under $H_0: \mu = 66.7$,

$$T = \frac{\bar{X} - 66.7}{s/\sqrt{10}} \sim t_9$$

> Correction: the lecture calls 3.113 the "sample variance". It is the sample standard deviation — the arithmetic that follows ($t \approx 1.77$) only works if 3.113 is $s$, not $s^2$.

## The three tests

Observed statistic: $t = (68.442 - 66.7)/(3.113/\sqrt{10}) \approx 1.770$.

- **Right-tailed** ($H_1: \mu > 66.7$): $p = P(T > 1.770) \approx 0.0553$. Now $p > 0.05$, so do **not** reject $H_0$ — the opposite conclusion from the z-test in video 13, where $p \approx 0.0332$ and we rejected. Nothing about the data changed; not knowing $\sigma$ added uncertainty, the t tails are fatter, and the same evidence is no longer quite enough at the 5% level.
- **Two-tailed** ($H_1: \mu \ne 66.7$): $p = P(|T| > 1.770) \approx 0.1106$, double the right-tailed value. Do not reject.
- **Left-tailed**: with the imagined sample $\bar{x} = 64.252$ and the same $s$, $t \approx -2.487$ and $p = P(T < -2.487) \approx 0.0173 < 0.05$. Reject $H_0$ in favour of a decrease.

This flip between the z and t versions is the practical lesson: pretending $\sigma$ is known when it is not makes you overconfident. With $n = 10$ the difference matters; with large $n$, $t$ and $z$ nearly coincide and it stops mattering.

Next video: comparing two populations — US vs Argentina heights.
