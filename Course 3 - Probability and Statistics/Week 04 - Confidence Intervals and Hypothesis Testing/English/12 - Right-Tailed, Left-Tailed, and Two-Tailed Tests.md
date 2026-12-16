# 12 - Right-Tailed, Left-Tailed, and Two-Tailed Tests

The example for the rest of the hypothesis-testing videos: heights of 18-year-olds in the US. Historical data from the 1970s says the mean was 66.7 inches. A fresh sample of $n = 10$ gives $\bar{x} = 68.442$ inches. Has the mean actually increased, or is that just sampling noise?

First, data quality: the sample must be representative and randomised (sampling only basketball players would bias heights upward), and bigger is better — 30 or more is the usual rule of thumb, though this example uses 10.

## Test statistic vs observed statistic

The decision is based on the sample mean, so $\bar{X}$ is the **test statistic** — a random variable, defined before seeing data. The number 68.442 computed from the actual sample is the **observed statistic**. In general a test statistic is any function of the sample that carries information about the parameter: $\bar{X}$ for a mean, $s^2$ for a variance, and so on. It is not unique — other functions can serve too.

## Three shapes of test

$H_0$ stays $\mu = 66.7$ in all three; what changes is $H_1$, depending on the question:

- **Right-tailed**: $H_1: \mu > 66.7$ ("has height increased?"). Reject $H_0$ if $\bar{x}$ is much larger than 66.7. (Also written $H_0: \mu \le 66.7$; equivalent for the test.)
- **Left-tailed**: $H_1: \mu < 66.7$ ("has height decreased?"). Reject if $\bar{x}$ is much smaller than 66.7.
- **Two-tailed**: $H_1: \mu \ne 66.7$ ("has height changed at all?"). Reject if $\bar{x}$ is far from 66.7 in either direction, i.e. $|\bar{x} - 66.7|$ is large.

The name comes from where $H_1$ lives relative to $H_0$ — right, left, or both sides. The chart below shows the rejection regions for the three shapes at $\alpha = 0.05$ on the standardised scale: one tail of area 0.05 for the one-tailed tests, two tails of 0.025 each for the two-tailed test.

![](../Charts/chart-tail-tests.png)

Errors, in the right-tailed version: Type I is concluding $\mu > 66.7$ when it is really still 66.7; Type II is failing to conclude an increase when there really was one. The other two shapes are analogous.

The choice of shape must come from the question, decided before looking at the data. Picking "right-tailed" only because your sample happened to come out high is cheating — it quietly doubles your real Type I error rate compared with the two-tailed test you should have run.

Next video: the p-value, which turns "much larger" into a number.
