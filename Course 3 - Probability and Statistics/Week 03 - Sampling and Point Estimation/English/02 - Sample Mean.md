# 02 - Sample Mean

The first estimate: use the average of your sample to estimate the average of the population.

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i \qquad \text{estimates} \qquad \mu = \text{population mean}$$

$\mu$ (mu) is the population mean — the thing you want. $\bar{x}$ (x-bar) is the sample mean — the thing you can compute.

## Statistopia with 10 people

Population mean height is $\mu = 160$ cm. Now suppose you can only measure 6 people, chosen at random. Their average comes out $\bar{x}_1 = 160.97$ cm. Pretty close to 160.

Take a different sample of 6 — but this time the six shortest people. Their average is $\bar{x}_2 = 156$ cm. Same sample size, worse estimate, because the sample was not random. This is exactly the bias problem from the last video.

Now a random sample of only $n = 2$: $\bar{x}_3 = 158$ cm. Worse than $\bar{x}_1$ (error 2 cm vs about 1 cm), because 2 people carry less information than 6.

Two lessons:

1. Random beats non-random at the same size.
2. Bigger $n$ gives a better estimate. Later videos (law of large numbers, CLT) make this precise.

> [!note] Screen-only numbers
> The individual heights behind 160.97 / 156 / 158 were only shown on screen, so I cannot recompute them from the transcript. The pattern is what matters: random and larger is better.

## How the sample mean wobbles

If you repeat the sampling many times, $\bar{x}$ lands in different places each time. The spread of those values shrinks as $n$ grows. Simulated here from a Normal(160, 10) population — note the standard deviation of $\bar{x}$ is $\sigma/\sqrt{n}$:

![](../Charts/chart-sampling-distribution-mean.png)

This distribution of $\bar{x}$ over repeated samples is called the **sampling distribution** of the mean. Week 4 builds confidence intervals on top of it.
