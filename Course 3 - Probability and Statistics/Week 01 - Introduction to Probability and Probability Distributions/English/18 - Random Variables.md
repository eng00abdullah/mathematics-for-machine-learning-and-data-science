# 18 - Random Variables

Lesson 2: distributions. First the object they describe.

A **random variable** $X$ assigns a number to each outcome of an experiment. Unlike an algebra variable ($x = 3$ forever), it takes different values with different probabilities. Examples: temperature, number of heads in 10 coin tosses, wait time for a bus, number of defective products in a shipment.

One coin, $X$ = number of heads: $P(X = 1) = 0.5$, $P(X = 0) = 0.5$. Ten coins, $X$ = number of heads: $X$ ranges over $0, 1, \dots, 10$, but the values are not equally likely — $X = 5$ can happen in many ways, $X = 10$ in only one. Each specific sequence has probability $(1/2)^{10}$, and $P(X = k)$ groups all sequences with $k$ heads.

You can also invent random variables: $X = 1$ with probability 0.5, $X = -7$ with probability 0.2, $X = 3.14159$ with probability 0.3. Legal, as long as probabilities are non-negative and sum to 1.

Two types:

- **Discrete**: values can be listed (countable) — heads in 10 tosses, number of 1s rolled, flips until first heads ($1, 2, 3, \dots$ without bound, still a list).
- **Continuous**: values fill an interval — bus wait time can be 1, 1.01, 1.001, $\pi$ minutes.

The left panel of the chart below is my own simulation of the lecture's experiment (500 repeats of 10 fair tosses, seed 42) against the exact probabilities; the lecture's exact bar heights are screen-only, but the shape — peak at 5, tiny at 0 and 10 — is the point. Exact values: $P(X=5) \approx 0.246$, $P(X=0) = P(X=10) \approx 0.001$.

![](../Charts/chart-random-variable-pmf.png)

> [!note] Transcript slip
> The transcript says $P(X = 0)$ "is the same as obtaining all the heads". It is all *tails*. Both have probability $(1/2)^{10}$, which is probably how the slip happened.
