# 20 - Paired t-Test

Two groups again, but not independent: the same 10 people weighed before a training programme and again after four weeks. Each person appears in both groups, so the samples are **paired**, and the two-sample test from the last video does not apply.

## Reduce to differences

What matters is the change per person. Define

$$D_i = X_i - Y_i \qquad (\text{before} - \text{after})$$

for $i = 1, \dots, 10$, and study the mean difference $\bar{D}$. If $X$ and $Y$ are Gaussian, so is $D$, and standardising $\bar{D}$ with the sample standard deviation of the differences gives a t statistic:

$$T = \frac{\bar{D} - \mu_D}{s_D/\sqrt{n}} \sim t_{\,n-1}$$

The null hypothesis is $\mu_D = 0$ (no average change); $H_1: \mu_D > 0$ says the programme works, since before-minus-after positive means weight lost. Once you are working with the $D_i$, this is exactly a one-sample t-test — all the earlier machinery applies unchanged. Pairing is powerful because person-to-person variation (some people are just heavier) cancels out of the differences; only the variation in *change* remains.

## The example

Individual weights and differences were shown on screen only; the summaries given are $\bar{D} = 1.09$ and $s_D = 1.485$ (units as in the lecture), $n = 10$. Then

$$t = \frac{1.09}{1.485/\sqrt{10}} \approx 2.321, \qquad \nu = 9$$

Right-tailed p-value: $p = P(T > 2.321) \approx 0.0227 < 0.05$. Reject $H_0$: evidence that the programme produces weight loss on average.

The chart below shows the test itself — the $t_9$ distribution under $H_0$ with the p-value area shaded. It deliberately does not plot invented per-person differences, since those were screen-only.

![](../Charts/chart-paired-differences.png)

Next video: A/B testing, the ML application that ties the week together.
