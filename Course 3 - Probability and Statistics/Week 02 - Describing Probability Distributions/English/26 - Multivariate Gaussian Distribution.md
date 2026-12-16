# 26 - Multivariate Gaussian Distribution

The Gaussian in several variables at once. Take height $H$ and weight $W$ of adults: each marginal is roughly bell-shaped, but the joint distribution is not a round bell — it is elongated along a line with positive slope, because taller people tend to weigh more. Seen from above, its level curves (contours of equal density) are tilted ellipses. The tilt is the covariance.

## Building the formula

If $H$ and $W$ were independent, the joint density would be the product of the marginals, and the exponent would be a sum of two squares. That sum can be written with vectors and a diagonal matrix:

$$-\frac12 \begin{pmatrix} h - \mu_H & w - \mu_W \end{pmatrix} \begin{pmatrix} 1/\sigma_H^2 & 0 \\ 0 & 1/\sigma_W^2 \end{pmatrix} \begin{pmatrix} h - \mu_H \\ w - \mu_W \end{pmatrix}$$

The diagonal matrix is the inverse of the covariance matrix $\Sigma$ (diagonal because independent), the vector $(\mu_H, \mu_W)$ is the mean vector $\boldsymbol{\mu}$, and $\sigma_H\sigma_W = \sqrt{\det\Sigma}$. The pleasant surprise: the same formula works when the variables are dependent — you just let $\Sigma$ have off-diagonal covariance entries.

## The general formula

For a random vector $\mathbf{x}$ in $n$ dimensions with mean vector $\boldsymbol{\mu}$ and covariance matrix $\Sigma$:

$$f(\mathbf{x}) = \frac{1}{(2\pi)^{n/2}\sqrt{\det\Sigma}} \exp\left(-\frac12 (\mathbf{x} - \boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu})\right)$$

Compare with one variable, $f(x) = \frac{1}{\sqrt{2\pi}\sigma} e^{-(x-\mu)^2/(2\sigma^2)}$: scalars become vectors, $\sigma^2$ becomes the matrix $\Sigma$, division by $\sigma^2$ becomes multiplication by $\Sigma^{-1}$, and $\sigma$ in the normalizing constant becomes $\sqrt{\det\Sigma}$, which measures the volume of the spread — bigger determinant, more spread out, lower peak.

The quantity $(\mathbf{x} - \boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu})$ is the squared **Mahalanobis distance**: distance from the mean measured in standard-deviation units, accounting for correlation. Contours of the density are ellipses of constant Mahalanobis distance.

The chart below shows the contours for two standard-normal variables with correlation $0$, $+0.8$ and $-0.8$: circles when independent, ellipses tilted along the diagonal when correlated.

![](../Charts/chart-multivariate-gaussian.png)

In `week02_code.py`, height/weight-style parameters $\boldsymbol{\mu} = (68, 170)$, $\Sigma = \begin{pmatrix} 9 & 24 \\ 24 & 225 \end{pmatrix}$ (standard deviations 3 and 15, correlation $24/45 \approx 0.533$) are sampled 20000 times; the sample mean and covariance come back close to $\boldsymbol{\mu}$ and $\Sigma$, and the density at the mean matches $1/(2\pi\sqrt{\det\Sigma}) \approx 0.00418$. (These parameter values are illustrative, not from the lecture, which keeps its height/weight numbers on screen.)

One caution the lecture does not state: each marginal being Gaussian does not by itself guarantee the joint distribution is multivariate Gaussian. The formula above is a model you assume or verify, and under it — and only under it — zero covariance is equivalent to independence.
