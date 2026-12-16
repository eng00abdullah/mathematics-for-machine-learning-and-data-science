# 20 - Binomial Distribution

The **binomial distribution** counts successes in $n$ independent trials, each succeeding with probability $p$: heads in $n$ coin tosses, ones in $n$ die rolls, sick patients in a group.

Derivation for 5 fair tosses, $P(\text{exactly 2 heads})$: one specific sequence like HHTTT has probability $(1/2)^5 = 1/32$. But there are $\binom{5}{2} = 10$ sequences with 2 heads and 3 tails, so $P = 10/32 = 0.3125$.

The count $\binom{n}{k}$ ("n choose k", the **binomial coefficient**) is

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

— orderings of $n$ items, divided by the $k!$ swaps of the heads and $(n-k)!$ swaps of the tails that do not create a new sequence. Note $\binom{n}{k} = \binom{n}{n-k}$ ($k$ heads = $n-k$ tails), which is why the fair-coin PMF is symmetric.

General PMF, for $x = 0, 1, \dots, n$:

$$P(X = x) = \binom{n}{x} p^x (1-p)^{n-x}, \qquad X \sim \text{Binomial}(n, p)$$

Read it as: (number of sequences) x (probability of one such sequence). The $\sim$ means "is distributed as"; $n$ and $p$ are the **parameters**.

Die as a biased coin: success = rolling a 1, $p = 1/6$. Three ones in 5 rolls: $\binom{5}{3}(1/6)^3(5/6)^2 \approx 0.0322$. Ones in 10 rolls is $\text{Binomial}(10, 1/6)$, mean $np \approx 1.67$.

The chart below shows fair vs biased binomial PMFs, the die version, and Bernoulli (next lectures) for comparison.

![](../Charts/chart-binomial-bernoulli.png)
