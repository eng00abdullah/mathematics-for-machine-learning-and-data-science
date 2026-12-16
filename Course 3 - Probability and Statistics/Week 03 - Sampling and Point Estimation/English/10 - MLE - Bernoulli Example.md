# 10 - MLE - Bernoulli Example

Toss a coin 10 times: 8 heads, 2 tails. Three candidate coins: $p = 0.7$, $p = 0.5$ (fair), $p = 0.3$, where $p = P(\text{heads})$. Probability of exactly this sequence under each:

| coin | likelihood $p^8(1-p)^2$ |
|---|---|
| $p = 0.7$ | $0.7^8 \cdot 0.3^2 \approx 0.00519$ |
| $p = 0.5$ | $0.5^{10} \approx 0.00098$ |
| $p = 0.3$ | $0.3^8 \cdot 0.7^2 \approx 0.00003$ |

Coin 1 wins among the three. But can we do better than all three? Let $p$ be free. The **likelihood function** is

$$L(p) = p^8 (1-p)^2$$

Take the log — the standard trick, turning products into sums and tiny numbers into manageable ones. Maximizing $L$ and maximizing $\log L$ give the same answer:

$$\ell(p) = \log L(p) = 8\log p + 2\log(1-p), \qquad \ell'(p) = \frac{8}{p} - \frac{2}{1-p}$$

(The minus sign in the second term is the chain rule acting on $1-p$.) Setting $\ell'(p) = 0$:

$$\frac{8}{p} = \frac{2}{1-p} \;\Longrightarrow\; \hat{p} = \frac{8}{10} = 0.8$$

Makes sense: 8 heads out of 10, best coin is $p = 0.8$. Here is the whole likelihood curve with the three candidates and the peak:

![](../Charts/chart-likelihood-bernoulli.png)

## General case

$n$ flips, $k$ heads, each flip Bernoulli($p$). With $x_i \in \{0,1\}$:

$$L(p) = \prod_{i=1}^{n} p^{x_i}(1-p)^{1-x_i} = p^k (1-p)^{n-k}, \qquad \ell(p) = k\log p + (n-k)\log(1-p)$$

$$\ell'(p) = \frac{k}{p} - \frac{n-k}{1-p} = 0 \;\Longrightarrow\; \hat{p} = \frac{k}{n}$$

The MLE is the sample proportion — equivalently the sample mean of the 0/1 values, same as lecture 03 promised.

> [!note] Slips in the transcript
> Coin 3 is written as "$0.3$ to the $7$" — it should be $0.3^8$ (8 heads), and the quoted value 0.00003 matches $0.3^8 \cdot 0.7^2$. Also $\hat{p} = k/n$ is the *sample* mean, not "the mean of the population" as the transcript says at the end.
