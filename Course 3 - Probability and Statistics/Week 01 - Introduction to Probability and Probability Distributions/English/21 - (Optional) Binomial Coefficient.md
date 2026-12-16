# 21 - (Optional) Binomial Coefficient

Optional derivation of $\binom{n}{k}$: how many ways to choose $k$ items out of $n$, order not mattering.

Step 1, ordered choices: $n$ options for the first pick, $n-1$ for the second, down to $n-k+1$ for the $k$-th:

$$n (n-1) (n-2) \cdots (n-k+1) = \frac{n!}{(n-k)!}$$

Step 2, remove duplicates: each unordered set of $k$ items was counted once per ordering of it, and $k$ items can be ordered in $k! = k(k-1)\cdots 1$ ways (4 items: $4 \times 3 \times 2 \times 1 = 24$). Divide:

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

Edge case: $\binom{5}{0} = \frac{5!}{0!\,5!} = 1$, using $0! = 1$. Makes sense: there is exactly one way to choose nothing. In general $\binom{n}{0} = \binom{n}{n} = 1$.

Biased coin check, $p = 0.3$, $n = 5$: sequences no longer share one probability. All heads: $0.3^5 = 0.00243$. A sequence with $k$ heads: $0.3^k 0.7^{5-k}$, times $\binom{5}{k}$ sequences. Full PMF: $P(X=0) \approx 0.168$, $P(X=1) \approx 0.360$, $P(X=2) \approx 0.309$, $P(X=3) \approx 0.132$, $P(X=4) \approx 0.028$, $P(X=5) \approx 0.0024$ — shifted left compared with the fair coin, as the chart below shows.

![](../Charts/chart-binomial-bernoulli.png)

> [!note] Transcript slips
> The transcript repeatedly ends the ordered product at "$n-k-1$"; the last factor should be $n-k+1$ (you stop after $k$ picks). It also says $\binom{5}{0}$ counts "picking zero things out of zero" — it is zero things out of *five*. The final formula $\frac{n!}{k!(n-k)!}$ is stated correctly.
