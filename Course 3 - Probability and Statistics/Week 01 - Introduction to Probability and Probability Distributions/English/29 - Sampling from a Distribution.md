# 29 - Sampling from a Distribution

**Sampling**: generating random values that follow a given distribution — e.g. synthetic data that looks like your real data when collecting more is too expensive.

Discrete case: colors with $P(\text{green}) = 0.3$, $P(\text{blue}) = 0.5$, $P(\text{orange}) = 0.2$. Stack the probabilities into a strip on $[0, 1]$: green $[0, 0.3)$, blue $[0.3, 0.8)$, orange $[0.8, 1)$. Draw $u$ uniformly from $[0,1)$ (computers do this natively), see which interval it lands in, output that color. Bigger probability = wider interval = hit more often. Simulation check, 10,000 draws (seed 42): green 0.304, blue 0.500, orange 0.195 — close to targets, not exact, as expected from randomness.

Continuous case, same idea rotated: draw $u$ uniformly on the vertical $[0,1]$ axis, go across to the CDF curve, read down to $x$. That is the **inverse CDF method**:

$$u \sim \text{Uniform}(0,1), \qquad x = F_X^{-1}(u) \;\Rightarrow\; x \sim X$$

Why it works: the CDF is steep where the PDF is high, so a uniform $u$ lands in steep regions often, producing many $x$ values there — exactly the density you wanted. Check with the standard normal, 10,000 samples (seed 42): mean 0.009, std 1.006, fraction within $1\sigma$ is 0.684 vs exact 0.6827.

The chart below shows the color strip with uniform draws, and inverse-CDF normal samples against the PDF.

![](../Charts/chart-sampling-inverse-cdf.png)

Course logistics from the end of the video: two EDA labs this week (intro to Pandas with a world-happiness dataset; applying week 1 ideas to a Chicago rideshare dataset), then a graded quiz and a graded programming assignment applying Bayes theorem to spam prediction.
