# 26 - Optimization of log-loss - Part 1

The other great loss function: **log loss**, introduced through a coin game. A coin is tossed 10 times; you win big only if it lands heads 7 times then tails 3 times. You may pick a biased coin:

- Coin 1: $P(\text{heads}) = 0.7$
- Coin 2: fair, $0.5$
- Coin 3: $P(\text{heads}) = 0.3$

Winning probabilities (independent tosses multiply):

| Coin | Calculation | $P(\text{win})$ |
|---|---|---|
| 1 | $0.7^7 \cdot 0.3^3$ | 0.00222 |
| 2 | $0.5^7 \cdot 0.5^3 = 0.5^{10}$ | 0.00098 |
| 3 | $0.3^7 \cdot 0.7^3$ | 0.000075 |

Coin 1 is best of the three. But is it the best coin possible?

## Optimize over all coins

Let $p = P(\text{heads})$, so $P(\text{tails}) = 1-p$, and $g(p) = p^7(1-p)^3$. Maximize: derivative (product + chain rules) set to zero gives, after factoring, three candidates: $p = 0$, $p = 1$, $p = 0.7$. The first two give zero chance of winning (all tails or all heads), so the optimum is $p = 0.7$. Coin 1 really was the best possible coin.

## The log trick

That derivative was work. Easier: maximize $\log g(p)$ instead — since log is increasing, $g$ and $\log g$ peak at the same $p$. And log turns products into sums and powers into multipliers:

$$G(p) = \log\left(p^7(1-p)^3\right) = 7\log p + 3\log(1-p)$$

$$G'(p) = \frac{7}{p} - \frac{3}{1-p} = \frac{7(1-p) - 3p}{p(1-p)} = 0 \;\Longrightarrow\; 7 - 10p = 0 \;\Longrightarrow\; p = 0.7$$

Same answer, far less algebra. (The $-3/(1-p)$ term: derivative of $3\log(1-p)$ via the chain rule, the $-1$ coming from differentiating $1-p$.)

Since $\log p < 0$ for $0 < p < 1$, ML uses the **negative**: $-G(p)$ is the **log loss**, a positive number that we *minimize* instead of maximizing $G$. At the optimum $p = 0.7$ the log loss is $\approx 6.1086$ (see `week01_code.py`).

The chart below shows $g(p)$ peaking at $p = 0.7$ on the left and the log loss bottoming out at the same place on the right.

![](../Charts/chart-log-loss.png)

> Transcript slips: coin 3's probability is read as 0.00008 (exact: 0.000075); near the end "the negative of $g(p)$" / "negative $g(p)$" should be the negative of $G(p)$, the log version.
