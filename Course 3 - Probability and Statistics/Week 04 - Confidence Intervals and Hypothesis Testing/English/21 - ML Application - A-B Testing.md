# 21 - ML Application - A/B Testing

**A/B testing** is two-sample hypothesis testing as an experimental method: randomly split users between the current version A and a new version B, measure an outcome, and let a statistical test decide whether B is actually better. Two examples, one on means and one on proportions.

## Example 1: mean purchase amount

Two placements of a "buy now" button. Customers are randomly assigned, with fewer sent to the unproven design: A gets $n_A = 80$, mean purchase \$50, $s_A = \$10$; B gets $n_B = 20$, mean \$55, $s_B = \$15$.

$H_0: \mu_A = \mu_B$, $H_1: \mu_B > \mu_A$, $\alpha = 0.05$. Assuming roughly Gaussian purchases (or large enough samples), this is the Welch two-sample t-test from video 19. Written as A minus B, the statistic is

$$t = \frac{50 - 55}{\sqrt{10^2/80 + 15^2/20}} = \frac{-5}{3.536} \approx -1.414$$

on $\nu \approx 23.4$ degrees of freedom. Because the statistic is A $-$ B and $H_1$ says B is bigger, this is a left-tailed test: $p = P(T < -1.414) \approx 0.085 > 0.05$. Do not reject $H_0$ — a \$5 higher average in a group of only 20 is not convincing evidence.

> Correction: the lecture describes this p-value as "the probability that the standard normal is smaller than $-1.414$". The value it reports, 0.085, is the t-distribution value on 23.4 degrees of freedom (the standard normal would give about 0.079). The conclusion is the same either way, but the distribution named is wrong.

## A/B testing is bigger than the t-test

The t-test is only the last step. A/B testing as a methodology also includes: proposing the variation, randomly splitting subjects, presenting each group its version, choosing what to measure (mean, proportion, spread...), and only then running the appropriate test. Different outcome types need different tests — which is the second example.

## Example 2: conversion rate

Now the outcome is a proportion: did the visitor buy or not? A: 20 conversions out of 80, so $\hat{p}_A = 0.25$. B: 8 out of 20, so $\hat{p}_B = 0.40$. Counts are binomial; by the central limit theorem the sample proportions are approximately normal.

Under $H_0: p_A = p_B = p$, both groups estimate the same $p$, so pool them:

$$\hat{p} = \frac{20 + 8}{80 + 20} = 0.28$$

The test statistic standardises the difference using the pooled standard error:

$$z = \frac{\hat{p}_A - \hat{p}_B}{\sqrt{\hat{p}(1-\hat{p})\left(\frac{1}{n_A} + \frac{1}{n_B}\right)}} = \frac{0.25 - 0.40}{\sqrt{0.28 \times 0.72 \times (1/80 + 1/20)}} = \frac{-0.15}{0.1122} \approx -1.336$$

Left-tailed p-value: $p = P(Z < -1.336) \approx 0.091 > 0.05$. Do not reject $H_0$.

> Correction: the lecture's closing sentence for this example says the opposite — that since $p$ is bigger than $\alpha$ "you can reject the null hypothesis and accept that the conversion rate of design B is bigger". That is backwards. $p = 0.091 > 0.05$ means the evidence is *not* strong enough: you cannot reject $H_0$, and you have not established that B converts better, however promising 40% vs 25% looks. With only 20 users in group B, a gap that size can plausibly be luck. (Earlier in the derivation the lecture also states the standard deviation of a sample proportion without the square root; the formula actually used has it.)

The chart below shows both conversion rates with their individual 95% intervals — B's is very wide because $n_B = 20$ — and the pooled z-test with its p-value area failing to reach the $\alpha = 0.05$ cut-off.

![](../Charts/chart-ab-test.png)

Both examples land in the same place, and it is the honest lesson of the week: a better-looking number for B is not the same as evidence. Small B groups make wide intervals and weak tests; if the decision matters, collect more data before shipping.

Next video: wrapping up the course.
