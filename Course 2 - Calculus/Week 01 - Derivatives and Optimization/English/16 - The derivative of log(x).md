# 16 - The derivative of log(x)

The (natural) logarithm answers: "$e$ to what power gives $x$?" So $\log 3$ is the number with $e^{\log 3} = 3$. In this course log always means base $e$ (not base 2 or 10).

Since $e^{\log x} = x$ and $\log(e^y) = y$, the functions $f(x) = e^x$ and $g(y) = \log y$ are inverses — reflections of each other over $y = x$. So use the inverse rule from lecture 12: slopes are reciprocals.

At $(2, e^2) = (2, 7.39)$ on $e^x$, the slope is $f'(2) = e^2 = 7.39$. The matching point on $\log$ is $(7.39, 2)$, and its tangent slope is the reciprocal $1/e^2 \approx 0.135$. Since $e^2$ is exactly the horizontal coordinate $y$ there, in general:

$$\frac{d}{dy} \log y = \frac{1}{y}$$

Formally: $\frac{d}{dy} f^{-1}(y) = \frac{1}{f'(f^{-1}(y))} = \frac{1}{e^{\log y}} = \frac{1}{y}$.

The chart below shows $\log y$ with its derivative $1/y$ and the tangent at $y = e^2$ on the right; the left panel is $e^x$ from last video.

![](../Charts/chart-exp-log-derivative.png)

Note the shape: log grows fast near 0 (huge slope, since $1/y$ is huge) and flattens out for large $y$. That flattening is exactly why log-loss behaves the way it does later this week.
