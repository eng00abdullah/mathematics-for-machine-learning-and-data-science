# 19 - Probability Distributions (Discrete)

A **probability distribution** lists every value a random variable can take together with its probability. For $X$ = heads in 3 fair tosses, count sequences: 1 way to get 0 heads, 3 ways for 1, 3 ways for 2, 1 way for 3, out of 8 total.

The function $p(x) = P(X = x)$ is the **probability mass function (PMF)**. Requirements: $p(x) \ge 0$ for all $x$, and $\sum_x p(x) = 1$.

| tosses $n$ | counts for $k = 0..n$ | PMF |
|---|---|---|
| 3 | 1, 3, 3, 1 | 0.125, 0.375, 0.375, 0.125 |
| 4 | 1, 4, 6, 4, 1 | 0.0625, 0.25, 0.375, 0.25, 0.0625 |
| 5 | 1, 5, 10, 10, 5, 1 | 0.031, 0.156, 0.313, 0.313, 0.156, 0.031 |

Middle values win because more sequences produce them. All three PMFs have the same bell-ish shape — they are the same family with different $n$, which is the binomial distribution of the next video.

The right panel of the chart below plots these three PMFs.

![](../Charts/chart-random-variable-pmf.png)

> [!note] Transcript slip
> For 4 tosses the transcript says "assign 1/16 to 1 and 4 heads". It should be **0 and 4** heads (the two all-same outcomes); 1 and 3 heads get $4/16$ each, 2 heads gets $6/16$.
