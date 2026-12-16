# Variance and Covariance

PCA needs a few statistics ideas: mean, variance, and covariance.

## Mean

The mean is the average of each feature separately. For data points $(x_i, y_i)$ the mean point is $(\mu_x, \mu_y)$ where $\mu_x = \frac{1}{n}\sum x_i$ and likewise for $y$. Centring the data means subtracting this mean point from every observation.

## Variance

Variance measures spread: how far values typically are from the mean, squared.

$$\text{var}(x) = \frac{1}{n-1} \sum_{i=1}^{n} (x_i - \mu_x)^2$$

Lecture example: 5 values summing to 45, so the mean is 9. The squared differences from 9 sum to 64, and dividing by $n - 1 = 4$ gives a variance of 16. (In `week04_code.py` the values $3, 8, 10, 10, 14$ reproduce exactly these totals.) A dataset with no spread has variance 0; more spread means bigger variance. Note the units are squared, which is why standard deviation (the square root) is often reported alongside.

> Note: dividing by $n-1$ gives the sample variance, which is what the lecture and `np.cov` use. Dividing by $n$ gives the population variance (12.8 in the example above). For PCA the choice only scales all eigenvalues by the same factor, so the components and explained-variance ratios are unchanged.

## Covariance

Variance alone cannot tell two datasets apart if they have the same $x$-spread and $y$-spread but opposite patterns, one trending down and one trending up. Covariance measures how two features vary together:

$$\text{cov}(x, y) = \frac{1}{n-1} \sum_{i=1}^{n} (x_i - \mu_x)(y_i - \mu_y)$$

Think of the mean point splitting the plane into four quadrants. Points where $x$ and $y$ are both above their means, or both below, contribute a positive product. Points in the other two quadrants contribute a negative product. Averaging the products: mostly positive quadrants means positive covariance (upward trend), mostly negative means negative covariance (downward trend), and a balance means covariance near zero.

This chart shows the three cases: negative, near-zero, and positive covariance.

![](../Charts/chart-variance-covariance.png)

> Note: covariance near zero means no linear trend, not "no relationship" in general. Points on a circle, for example, have covariance about zero even though $x$ and $y$ are strongly related. Also, the size of a covariance depends on the units of the features, so compare signs and relative sizes, not absolute values across different datasets. Correlation is the unit-free version.
