# 27 - Week 2 - Conclusion

End of week 2, and of the probability part of the course. What this week added:

- **Center:** expected value (mean) as balance point and fair price, median and mode for when the mean is dragged by outliers. Linearity: $E[aX+b] = aE[X]+b$ and $E[X+Y] = E[X]+E[Y]$ always, independence or not — the matching-names trick.
- **Spread and shape:** variance $E[(X-\mu)^2] = E[X^2] - \mu^2$, standard deviation for sane units, the 68-95-99.7 rule, sums of independent Gaussians (variances add), standardizing to mean 0 and sd 1. Moments beyond the second: skewness (3rd, asymmetry) and kurtosis (4th, tail thickness).
- **Visualization:** quantiles and box plots, kernel density estimation, violin plots, QQ plots for checking normality.
- **Two variables:** joint, marginal and conditional distributions; covariance for co-movement, the covariance matrix collecting all pairs, correlation as the standardized, unit-free version in $[-1, 1]$; and the multivariate Gaussian tying mean vector and covariance matrix into one density.

`week02_code.py` in this folder verifies every number quoted in these notes: the kids' mean, die moments, matching-names simulation, lottery/insurance skewness $\pm 9.85$, kurtosis games 1 vs 99.01, the children joint table and its marginals and conditionals, the covariance/correlation examples, and multivariate Gaussian sampling.

Next week the course turns from probability to statistics: estimating these quantities from samples instead of knowing the distribution.
