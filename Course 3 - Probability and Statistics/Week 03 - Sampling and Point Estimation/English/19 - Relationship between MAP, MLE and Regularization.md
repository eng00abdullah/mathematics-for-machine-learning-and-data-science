# 19 - Relationship between MAP, MLE and Regularization

The payoff video: regularization *is* MAP estimation with a Gaussian prior on the coefficients.

## Setup

Three models fit the data — line, quadratic, degree-10 polynomial. By likelihood $P(\text{data} \mid \text{model})$ alone, the degree-10 wins (best fit). But now also ask: how probable was that model in the first place? Simple models are more plausible than complex ones, so multiply:

$$P(\text{data} \mid \text{model}) \times P(\text{model})$$

With a sensible $P(\text{model})$ the winner flips to the quadratic — same flip regularization produced in lecture 13.

## Where the penalty comes from

Say each coefficient $a_i$ is drawn from a standard normal, $a_i \sim N(0,1)$. Then

$$P(\text{model}) = \prod_i \frac{1}{\sqrt{2\pi}} e^{-a_i^2/2}$$

Big coefficients are improbable under this prior — that is the simplicity preference, made precise. And from lecture 12, with Gaussian noise,

$$P(\text{data} \mid \text{model}) \propto e^{-\frac{1}{2}\sum_i d_i^2}$$

MAP maximizes the product. Take logs (products become sums), drop constants:

$$\log P(\text{data}\mid\text{model}) + \log P(\text{model}) = -\frac{1}{2}\sum_i d_i^2 \;-\; \frac{1}{2}\sum_i a_i^2 + \text{const}$$

Maximizing this = minimizing

$$\sum_i d_i^2 + \sum_i a_i^2 = \text{squared loss} + \text{L2 penalty}$$

That is ridge regression. The correspondence is exact:

| Bayesian (MAP) | ML practice |
|---|---|
| maximize $P(\text{data} \mid \text{model})$ | minimize squared loss |
| maximize $P(\text{model})$, Gaussian prior | minimize $\sum a_i^2$ (L2 penalty) |
| prior strength / noise variance ratio | regularization parameter $\lambda$ |

A tighter prior (smaller prior variance) means stronger belief that coefficients are small, i.e. larger $\lambda$. MLE is the special case $\lambda = 0$ — no prior, no penalty.

`week03_code.py` checks this numerically: on simulated data the MLE weights are $(2.184, -1.023, 0.859)$; ridge with $\lambda = 5$ shrinks them to $(1.852, -0.731, 0.752)$, and the ridge weights indeed give the lower value of SSE $+ \lambda\sum a_i^2$ (48.06 vs 53.63). Shrinkage as $\lambda$ grows:

![](../Charts/chart-map-vs-mle-ridge.png)

So when you add weight decay to a neural network, you are — whether you say it or not — putting a Gaussian prior on the weights and doing MAP.
