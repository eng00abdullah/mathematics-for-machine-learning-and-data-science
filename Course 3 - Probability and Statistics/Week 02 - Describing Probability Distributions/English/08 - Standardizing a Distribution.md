# 08 - Standardizing a Distribution

Distributions are easier to compare when they share a center and a scale. **Standardizing** turns any variable $X$ with mean $\mu$ and standard deviation $\sigma$ into

$$Z = \frac{X - \mu}{\sigma}$$

which has mean 0 and standard deviation 1. It is two steps:

**Centering.** Subtract the mean: $X - \mu$. By linearity, $E[X - \mu] = E[X] - \mu = 0$. The shape and spread do not change, only the location.

**Scaling.** Divide by $\sigma$. Since $\mathrm{Var}(cX) = c^2\mathrm{Var}(X)$ with $c = 1/\sigma$:

$$\mathrm{Var}\left(\frac{X-\mu}{\sigma}\right) = \frac{1}{\sigma^2}\mathrm{Var}(X) = \frac{\sigma^2}{\sigma^2} = 1$$

so the new standard deviation is $\sqrt1 = 1$.

The chart below runs through the two steps on a Gaussian with $\mu = 50$, $\sigma = 10$. The shape never changes; only the axis labels do (the density gets taller in the last panel because the same total area 1 is squeezed into a narrower range).

![](../Charts/chart-standardization.png)

A standardized value is read in "sigmas from the mean": $Z = 2$ means two standard deviations above average, whatever the original units were. For a die roll, the standardized values of 1 to 6 are about $-1.464, -0.878, -0.293, 0.293, 0.878, 1.464$ (from the code) — even the most extreme roll is under $1.5\sigma$ from the mean.

Standardizing is everywhere in ML: feature scaling before training, z-scores for outliers, and it is the setup for skewness and kurtosis in the next videos, which are defined on the standardized variable so that units and scale cancel out.

One caution: standardizing does not make a distribution normal. It only fixes the mean and standard deviation; the shape, skew included, stays exactly as it was.
