# 22 - Bernoulli Distribution

The **Bernoulli distribution** is one single trial with two outcomes: success ($X = 1$) with probability $p$, failure ($X = 0$) with probability $1-p$.

$$P(X = 1) = p, \qquad P(X = 0) = 1 - p, \qquad X \sim \text{Bernoulli}(p)$$

Examples from the lecture:

- Fair coin, success = heads: $p = 0.5$.
- Die roll, success = rolling a 1: $p = 1/6 \approx 0.167$, failure $5/6 \approx 0.833$.
- Patient sick/healthy: $p$ = probability sick. "Success" just means "the outcome we are counting" — it does not have to be good news.

One parameter, $p$. It is the building block of the binomial: $\text{Binomial}(n, p)$ is the sum of $n$ independent $\text{Bernoulli}(p)$ trials, and $\text{Binomial}(1, p)$ is Bernoulli itself.

The right panel of the chart below shows the two-bar PMF for the coin and the die.

![](../Charts/chart-binomial-bernoulli.png)
