# 22 - Covariance of a Dataset

Age and height each have a mean and variance, but neither says how they move **together**. That is **covariance**.

The lecture's data: 10 children, age $X$ against three different $Y$ variables (the raw tables are screen-only; the summary numbers are read out). Mean age is 10.5 with variance 9.17 in all three.

| Pair | Mean of $Y$ | Var($Y$) | Covariance | Pattern |
|---|---|---|---|---|
| Age vs height | 60 in | 39.56 | $+17$ | older, taller |
| Age vs grades | 5 | 9.78 | $+0.1$ | no relation |
| Age vs naps/day | 3.7 | 7.57 | $-7.45$ | older, fewer naps |

## The formula

Center both variables (subtract their means, so the balance point moves to the origin), multiply the centered coordinates point by point, and average:

$$\mathrm{Cov}(X, Y) = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})$$

Why it works: if $X$ and $Y$ grow together, points sit mostly in the top-right and bottom-left quadrants, where the product of coordinates is positive, so the average is positive. If one grows while the other shrinks, points sit in the other two quadrants and products are negative. If there is no relation, positive and negative products cancel and the covariance is near 0.

The lecture's arithmetic: for age vs height the products sum to 170, and $170/10 = 17$. Age vs naps: sum $-74.5$, covariance $-7.45$. Age vs grades: sum $1$, covariance $0.1$, essentially zero.

The chart below shows the sign pattern on synthetic data at several correlation strengths; covariance has the same sign as the correlation shown.

![](../Charts/chart-covariance-correlation.png)

Two things to keep in mind. First, covariance has units — here, years times inches — and its size depends on the scales of both variables, so 17 is not automatically "stronger" than $-7.45$. Fixing that is the correlation coefficient (video 25). Second, this dataset version divides by $n$; the sample covariance taught in statistics courses often divides by $n - 1$ instead (Bessel's correction, next week's topic). NumPy's `np.cov` uses $n-1$ by default, so pass `ddof=0` to match the lecture.

> Transcript slip: "the opposite things happen on the left graph" should be the right graph (age vs naps). The lecture also mentions standardizing before computing, but the covariance formula itself only centers; standardizing both variables is what turns covariance into correlation.
