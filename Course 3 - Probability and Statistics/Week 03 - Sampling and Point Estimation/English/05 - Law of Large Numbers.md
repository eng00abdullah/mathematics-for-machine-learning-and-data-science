# 05 - Law of Large Numbers

Estimate the average human height with 1 person: noisy. With 3: a bit better. With 10, 100, 1000: better and better. That steady improvement is the **law of large numbers (LLN)**.

## The die example

A fair 4-sided die with outcomes $\{1, 2, 3, 4\}$ has mean $\mu = 2.5$. Roll it in pairs and average each pair — 16 possible pairs, and the average of all those pair-averages is again 2.5.

Now just keep rolling and watch the running mean. The lecture's run starts with rolls 4, 3 (mean 3.5), and by 9 samples the mean is already 2.56, close to 2.5. The more rolls, the closer the running mean sits to $\mu$.

Three simulated runs of 2000 rolls each — wild at the start, settling onto 2.5:

![](../Charts/chart-lln-convergence.png)

In `week03_code.py` (seed 42) the running mean after 100 / 1000 / 10000 rolls is 2.580 / 2.509 / 2.486.

## Formal statement

Let $X_1, \dots, X_n$ be i.i.d. copies of a random variable $X$ with mean $\mu = E[X]$. Then

$$\bar{X}_n = \frac{1}{n}\sum_{i=1}^{n} X_i \;\longrightarrow\; \mu \qquad \text{as } n \to \infty$$

Conditions, as listed in the lecture:

1. Samples drawn randomly from the population.
2. Sample size sufficiently large — larger $n$, more accurate $\bar{x}$ is likely to be.
3. Observations independent of each other.

Note what LLN does *not* say: it does not promise the mean moves closer at every single step, and it says nothing about the *shape* of the distribution of $\bar{x}$. The shape is the next video's job (CLT).
