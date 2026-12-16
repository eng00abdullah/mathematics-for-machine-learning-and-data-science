# 28 - (Optional) Chi-Squared Distribution

Optional. Setting: transmitting bits through a noisy channel. Noise $Z$ is modeled as standard normal, $Z \sim \mathcal{N}(0, 1)$. Noise *power* is roughly $W = Z^2$ — what distribution does $W$ have?

$W \le w$ means $-\sqrt{w} \le Z \le \sqrt{w}$, so $F_W(w)$ is the Gaussian area between $-\sqrt{w}$ and $\sqrt{w}$. Since $Z$ concentrates near 0, small $w$ already captures a lot of area: the CDF rises steeply at first, so its derivative, the PDF, is large near 0 and decays. This is the **chi-squared distribution with 1 degree of freedom**, $\chi^2_1$.

Generalize: power accumulated over $k$ transmissions,

$$W = Z_1^2 + Z_2^2 + \cdots + Z_k^2 \sim \chi^2_k$$

with $Z_i$ independent standard normals and $k$ the **degrees of freedom**. As $k$ grows the PDF spreads out, shifts right, and becomes more symmetric (another sum-of-many-things effect, like the normal approximation of the binomial).

Numbers to anchor it (`week01_code.py`): mean of $\chi^2_k$ is $k$. $P(W \le 1)$ for $k = 1$ equals $P(-1 \le Z \le 1) = 0.6827$. Medians: $k=1$: 0.455, $k=2$: 1.386, $k=5$: 4.351, $k=10$: 9.342 — always below the mean, since the distribution is right-skewed.

The chart below shows $\chi^2$ PDFs for $k = 1, 2, 5, 10$.

![](../Charts/chart-chi-squared.png)

This distribution returns later for variance estimates and hypothesis tests; for now, remember the definition: sum of squared standard normals.
