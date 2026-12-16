# 19 - Two Sample t-Test

So far: one sample, one population. Now compare two independent populations — mean height of 18-year-olds in the US vs Argentina.

Data (individual values were shown on screen only; the summaries are what matter): US, $n_x = 10$, $\bar{x} = 68.442$, $s_x = 3.113$; Argentina, $n_y = 9$, $\bar{y} = 65.949$, $s_y = 3.106$ inches.

## Hypotheses and assumptions

$H_0: \mu_{US} = \mu_{Arg}$ in all versions; $H_1$ is $\mu_{US} > \mu_{Arg}$, $<$, or $\ne$. Written in terms of the difference $\mu_{US} - \mu_{Arg}$, these are right-, left- and two-tailed tests of "difference $= 0$".

Assumptions: nobody is in both groups, all measurements independent, and both populations approximately normal.

## The statistic

$\bar{X} - \bar{Y}$ is a linear combination of Gaussians, hence Gaussian, with mean $\mu_{US} - \mu_{Arg}$ and variance $\sigma_{US}^2/n_x + \sigma_{Arg}^2/n_y$. The $\sigma$'s are unknown, so replace them with the sample standard deviations — the **Welch two-sample t statistic**:

$$T = \frac{(\bar{X} - \bar{Y}) - (\mu_{US} - \mu_{Arg})}{\sqrt{s_x^2/n_x + s_y^2/n_y}}$$

It follows a t-distribution, but the degrees of freedom come from the Welch–Satterthwaite formula, which the lecture rightly calls cumbersome and leaves to software. For this data it gives $\nu \approx 16.8$. (Note it is not a whole number, and not simply $n_x + n_y - 2 = 17$, though it lands close.)

> Correction: when restating the statistic the lecture writes the denominator with $s_y^2/10$; Argentina has $n_y = 9$, so it should be $s_y^2/9$, as in the formula just before. The reported numbers match the $/9$ version.

## Results

Difference of means: $68.442 - 65.949 = 2.493$ inches. Standard error of the difference: $\sqrt{3.113^2/10 + 3.106^2/9} \approx 1.429$. Observed statistic: $t = 2.493/1.429 \approx 1.745$ on $\nu \approx 16.8$ degrees of freedom.

- **Right-tailed** ($H_1: \mu_{US} > \mu_{Arg}$): $p \approx 0.0496 < 0.05$. Reject $H_0$ — just barely — in favour of US 18-year-olds being taller on average.
- **Two-tailed** ($H_1: \mu_{US} \ne \mu_{Arg}$): $p \approx 0.0992 > 0.05$. Not enough evidence of a difference.

The chart below shows the two group means with their standard errors, and the right-tailed p-value area under the $t_{16.8}$ curve.

![](../Charts/chart-two-sample-t.png)

A p-value of 0.0496 against a threshold of 0.05 should make you a little nervous: the conclusion flips with the shape of the test, and would flip with tiny changes in the data. Report the p-value itself, not just "significant".

Next video: paired samples, where the two groups are the same people twice.
