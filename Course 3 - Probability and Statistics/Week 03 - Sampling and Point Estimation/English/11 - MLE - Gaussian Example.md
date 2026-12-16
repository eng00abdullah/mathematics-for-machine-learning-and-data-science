# 11 - MLE - Gaussian Example

Two observations: $1$ and $-1$. They were sampled from some Gaussian — which one? For a continuous distribution the "likelihood" of a point is the **height of the density curve** at that point (not a probability — a single exact value has probability 0). Independent points: multiply the heights.

## Which mean?

Candidates $\mu = 10$ vs $\mu = 2$ (both $\sigma = 1$): the points sit far in the tail of the first, closer under the second, so $\mu = 2$ wins easily. Narrow it down with $\mu \in \{-1, 0, 1\}$, $\sigma = 1$:

| $\mu$ | height at $-1$ | height at $1$ | product |
|---|---|---|---|
| $-1$ | 0.399 | 0.054 | $\approx 0.0215$ |
| $0$ | 0.242 | 0.242 | $\approx 0.0585$ |
| $1$ | 0.054 | 0.399 | $\approx 0.0215$ |

$\mu = 0$ wins — and 0 is exactly the sample mean of $\{1, -1\}$. Not a coincidence: **the MLE for a Gaussian mean is $\hat{\mu} = \bar{x}$**.

## Which standard deviation?

Fix $\mu = 0$, vary $\sigma \in \{0.5, 1, 2\}$. Heights at $\pm 1$ are 0.044, 0.242, 0.176 respectively, products about 0.0117, 0.0585, 0.0310. So $\sigma = 1$ wins. And the average squared distance of the points from their mean is $\frac{1^2 + (-1)^2}{2} = 1$ — so $\hat{\sigma}^2 = 1$, matching the winner's variance.

Both rounds in one picture (dotted lines are the likelihood heights):

![](../Charts/chart-gaussian-mle.png)

## General result

For observations $x_1, \dots, x_n$ from a Gaussian:

$$\hat{\mu} = \bar{x}, \qquad \hat{\sigma}^2 = \frac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})^2$$

Note the $1/n$: MLE variance is the *biased* estimator from lecture 04, not $s^2$ with $1/(n-1)$. For our two points, $\hat{\sigma}^2 = 1$ while $s^2 = 2$. Same data, two estimators, different denominators — know which one you are holding.

> [!note] Transcript numbers
> The lecture rounds the products to 0.022 and 0.059; exact values are 0.0215 and 0.0585 (`week03_code.py`). One sentence in the transcript also garbles which heights belong to which curve in the sigma round; the table above is the correct pairing.
