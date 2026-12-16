# 09 - Confidence Intervals for Proportion

Same idea, different parameter: instead of a mean $\mu$, estimate a population proportion $p$ — say the fraction of Statistopia adults who own a car.

## The formula

Sample 30 people, 24 own a car. The sample proportion is

$$\hat{p} = \frac{24}{30} = 0.80$$

The interval has the same shape, $\hat{p} \pm \text{MOE}$, but the standard error changes. For proportions it is

$$\text{SE} = \sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$

so

$$\hat{p} \pm z_{1-\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$

> Correction: at one point the lecture states the standard deviation of the sampling distribution of proportions as "$\hat{p}$ times one minus $\hat{p}$ divided by $n$" — the square root is missing in that sentence. The formula it then uses for the margin of error has the root, and that is the correct version.

## The example

95% confidence, so $z = 1.96$:

$$\text{MOE} = 1.96\sqrt{\frac{0.8 \times 0.2}{30}} = 1.96 \times 0.0730 \approx 0.143$$

$$\text{CI} = 0.80 \pm 0.143 = (0.657,\ 0.943)$$

We are 95% confident that between about 66% and 94% of Statistopia adults own a car. (The lecture rounds the margin of error to 0.14 and the interval to $(0.66, 0.94)$; the unrounded values are above.)

Two things to notice. The interval is wide because $n = 30$ is small. And this normal-approximation interval can misbehave when $\hat{p}$ is near 0 or 1 or $n$ is tiny — it can even produce limits outside $[0, 1]$. A common check is that both $n\hat{p}$ and $n(1-\hat{p})$ should be at least about 10; here they are 24 and 6, so treat the result as rough.

Next video: hypothesis testing — deciding between two competing claims.
