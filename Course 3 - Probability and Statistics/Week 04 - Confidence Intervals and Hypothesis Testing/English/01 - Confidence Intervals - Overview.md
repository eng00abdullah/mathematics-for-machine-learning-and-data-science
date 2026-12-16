# 01 - Confidence Intervals - Overview

A sample mean is only an estimate. Take another sample and $\bar{x}$ changes, so any single $\bar{x}$ comes with uncertainty about the true population mean $\mu$. A **confidence interval** handles that by giving a range instead of one number: a lower and upper limit built around $\bar{x}$, designed so that the recipe captures $\mu$ with a chosen long-run success rate.

## The lost key picture

The lecture's analogy: you dropped a key somewhere on a road. You park at your best guess of where it is, then search the same distance in both directions. Park somewhere else and the whole search range shifts. Want to be more sure of finding it? Search farther each way — but that means covering more road. That is the whole trade-off: higher confidence needs a wider interval.

Two things in that picture matter. The key never moves: $\mu$ is fixed, just unknown. What is random is your guess, i.e. $\bar{x}$, and therefore the interval built around it. So it makes no sense to say "50% of keys fall in this interval" — there is one key. The right statement is about the guesses: a certain percentage of them land within one search distance of the key.

## Setting it up for Statistopia

Heights are normal with unknown mean $\mu$ and, for now, known variance $\sigma^2$. Start with a sample of size $n = 1$: one person, so $\bar{x}$ is just that person's height, and $\bar{X}$ has the same distribution as the population, $N(\mu, \sigma^2)$.

Three quantities run the construction:

- **Significance level** $\alpha$: the probability that $\bar{x}$ falls outside the margin of error. The usual choice is $\alpha = 0.05$.
- **Confidence level** $1 - \alpha$: the probability that a randomly drawn $\bar{x}$ falls inside the margin of error. With $\alpha = 0.05$ that is $0.95$, i.e. 95%.
- **Margin of error**: the distance on either side of $\mu$ that contains that 95%. By symmetry, 2.5% of sample means fall above it and 2.5% below — that is $\alpha/2$ in each tail.

The interval itself is then just

$$\bar{x} \pm \text{margin of error}$$

The logic is a flip: if your $\bar{x}$ is one of the typical 95% that land close to $\mu$, then $\mu$ is also close to your $\bar{x}$ — inside your interval. You only miss when your sample was unusually large or unusually small.

## What 95% actually means

Build the interval from many fresh samples and colour each one green if it contains $\mu$, red if not. About 95% come out green. That is the meaning of a 95% confidence interval: the *recipe* succeeds 95% of the time. In real life you build one interval and never learn whether yours is a green or a red one — you just know the recipe's track record.

The chart below simulates exactly that for $\mu = 170$ cm, $\sigma = 25$ cm, $n = 49$ (margin of error 7 cm, from `week04_code.py`): 100 intervals, green ones covering $\mu$, red ones missing it.

![](../Charts/chart-ci-coverage.png)

In a 10,000-interval run of the same simulation, 9,486 intervals contained $\mu$ — a coverage of 0.9486, close to the promised 0.95.

Next video: how the interval changes with sample size and confidence level.
