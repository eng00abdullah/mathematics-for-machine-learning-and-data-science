# Cheat Sheet - Week 02: Describing Probability Distributions

## Center

$$E[X] = \sum_x x\,p(x) \qquad E[g(X)] = \sum_x g(x)\,p(x) \qquad E[X] = \int x f(x)\,dx \text{ (continuous)}$$

Mean = expected value = balance point = fair price of a game. Median = middle of sorted data (robust to outliers). Mode = most frequent value / highest density. Right-skewed: mode < median < mean. Normal: all three equal. Uniform$(a,b)$: $E[X] = (a+b)/2$.

Linearity (always true, no independence needed):

$$E[aX + b] = aE[X] + b, \qquad E[X + Y] = E[X] + E[Y], \qquad E[\text{constant}] = \text{constant}$$

Count = sum of 0/1 indicators trick: expected matches in random name assignment $= n \cdot \frac1n = 1$; $E[\text{Binomial}(n,p)] = np$.

## Spread and shape

$$\mathrm{Var}(X) = E\big[(X-\mu)^2\big] = E[X^2] - \mu^2, \qquad \sigma = \sqrt{\mathrm{Var}(X)}, \qquad \mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$$

Shifting changes neither variance nor sd; scaling by $a$ scales sd by $|a|$. Average deviation is always 0 — that is why deviations get squared.

Normal 68-95-99.7 rule: $\mu \pm \sigma$ holds 68.27%, $\mu \pm 2\sigma$ 95.45%, $\mu \pm 3\sigma$ 99.73%. Strips per side: 13.59% (1-2$\sigma$), 2.14% (2-3$\sigma$), 0.135% (beyond 3$\sigma$).

Sum of independent Gaussians: $aX + bY \sim N(a\mu_X + b\mu_Y,\ a^2\sigma_X^2 + b^2\sigma_Y^2)$. Variances add, standard deviations do not.

Standardizing: $Z = (X-\mu)/\sigma$ has mean 0, sd 1. Shape unchanged — standardizing does not make data normal.

Moments $E[X^k]$: 1st = mean, 2nd relates to variance, 3rd detects asymmetry, 4th detects tails.

$$\text{skewness} = E\left[\left(\tfrac{X-\mu}{\sigma}\right)^3\right], \qquad \text{kurtosis} = E\left[\left(\tfrac{X-\mu}{\sigma}\right)^4\right]$$

Skewness $>0$ long right tail, $<0$ long left tail, $=0$ symmetric. Kurtosis = tail thickness; normal raw kurtosis $=3$, excess kurtosis (raw $-3$, the SciPy/pandas default) $=0$.

## Visualization

Quantile $q_p$: value with fraction $p$ of data/area to its left. $Q_1 = q_{0.25}$, median $Q_2 = q_{0.5}$, $Q_3 = q_{0.75}$, $\mathrm{IQR} = Q_3 - Q_1$. Standard normal quartiles $\approx -0.6745, 0, 0.6745$.

Box plot: box $Q_1$ to $Q_3$, line at median, whiskers to fences $Q_1 - 1.5\,\mathrm{IQR}$ and $Q_3 + 1.5\,\mathrm{IQR}$ (cut at min/max), points outside = outliers. Median closer to $Q_1$ than $Q_3$ means right skew.

KDE: average of small Gaussians, one per data point; bandwidth $h$ too small = spiky, too large = oversmoothed. Violin plot = mirrored KDE with median/mean and quartiles inside; shows bimodality a box plot hides. QQ plot: standardized sample quantiles vs normal quantiles; straight line = normal, curve = skew, S-shape = tail weight mismatch.

## Two variables

Joint PMF $p_{XY}(x,y) = P(X=x, Y=y)$; independent iff $p_{XY}(x,y) = p_X(x)p_Y(y)$ everywhere.

$$p_Y(y) = \sum_x p_{XY}(x,y) \quad \text{(marginal: sum out the other variable)}$$

$$p_{Y|X}(y \mid x) = \frac{p_{XY}(x,y)}{p_X(x)} \quad \text{(conditional: slice, then normalize)}$$

Continuous versions replace sums with integrals and $p$ with $f$.

$$\mathrm{Cov}(X,Y) = E\big[(X-\mu_X)(Y-\mu_Y)\big] = E[XY] - E[X]E[Y], \qquad \mathrm{Cov}(X,X) = \mathrm{Var}(X)$$

Dataset version: average of products of centered coordinates (divide by $n$ in the lecture; $n-1$ for sample covariance). Sign = direction of co-movement; size depends on units.

Covariance matrix $\Sigma_{ij} = \mathrm{Cov}(X_i, X_j)$: variances on the diagonal, symmetric. Diagonal $\Sigma$ = all pairs uncorrelated.

$$\rho = \frac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y} \in [-1, 1]$$

$\rho = \pm1$ perfect linear relation, $\rho = 0$ no *linear* relation — not the same as independence ($Y = X^2$ with symmetric $X$ has $\rho = 0$). Independence does imply $\rho = 0$.

Multivariate Gaussian, mean vector $\boldsymbol{\mu}$, covariance matrix $\Sigma$:

$$f(\mathbf{x}) = \frac{1}{(2\pi)^{n/2}\sqrt{\det\Sigma}} \exp\left(-\tfrac12 (\mathbf{x}-\boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x}-\boldsymbol{\mu})\right)$$

Contours are ellipses of constant Mahalanobis distance; off-diagonal entries of $\Sigma$ tilt them.

## Numbers to remember from the lectures

- Kids ages 0,1,2,3 with counts 3,2,4,1: mean 1.3. Coin game \$10 or \$0: fair price \$5. Three coins: $E[\text{heads}] = 1.5$.
- Die: $E[X] = 3.5$, $E[X^2] = 91/6 \approx 15.17$, $\mathrm{Var} = 35/12 \approx 2.917$, $\sigma \approx 1.708$. $Y = 2X-5$: $E[Y] = 2$, $\mathrm{Var}(Y) = 35/3 \approx 11.67$.
- Binomial(5, 0.5): mean = median 2.5, modes 2 and 3. Binomial(5, 0.3): mean 1.5, median = mode 1.
- Response time: $N(10, 2^2) + N(5, 1^2) = N(15, 5)$, $\sigma = \sqrt5 \approx 2.236$.
- Moments example $X \in \{-2, 0, 1\}$ with $p = (1/3, 1/6, 1/2)$: $E[X] = -1/6$, $E[X^2] = 11/6$, $E[X^3] = -13/6$, $E[X^4] = 35/6$.
- Lottery vs insurance: both $E = 0$, $\mathrm{Var} = 99$; skewness $+9.85$ vs $-9.85$.
- Kurtosis games: both $E = 0$, $\mathrm{Var} = 1$, skewness 0; kurtosis 1 vs 99.01.
- Newspaper budgets (12 samples): $Q_1 = 18.35$, median 27.8, $Q_3 = 52.95$, IQR 34.6, min 8.7, max 75, no outliers. Full data: min 0.3, max 114, upper fence 93.626, two outliers.
- Children joint: $P(9, 49) = 0.3$; marginal age $(0.3, 0.2, 0.4, 0.1)$; marginal height $(0.1, 0.2, 0.2, 0, 0.3, 0.2)$; $P(49 \mid \text{age } 9) = 3/4$.
- Phone calls: $E[X] = 4.903$, $E[Y] = 5.280$, $\mathrm{Var}(X) \approx 8.526$, $\mathrm{Var}(Y) \approx 10.163$, $\mathrm{Cov} \approx -7.878$, $\rho \approx -0.846$.
- Age pairs: height cov 17, $\rho \approx 0.893$; grades cov 0.1, $\rho \approx 0.011$; naps cov $-7.45$, $\rho \approx -0.894$. Var(age) $= 9.17$.
- $\pm1$ player games: covariance $1$ (together), $-1$ (opposite), $0$ (independent); game 4: $E = 1/6$, Var = Cov $= 29/36 \approx 0.806$.
