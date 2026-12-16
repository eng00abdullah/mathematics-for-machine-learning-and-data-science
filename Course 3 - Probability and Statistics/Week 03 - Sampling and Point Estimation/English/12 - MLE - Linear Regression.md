# 12 - MLE - Linear Regression

How does a line "generate" points? Picture the line as a road and the data points as houses: houses get built near the road, rarely far from it. Formally, at each $x_i$ there is a vertical Gaussian centered on the line $y = mx + b$, and the observed $y_i$ is sampled from it. The vertical distance from point to line is the residual $d_i$.

With Gaussian noise of $\sigma = 1$, the likelihood of point $i$ is

$$\frac{1}{\sqrt{2\pi}} e^{-d_i^2/2}$$

Points are independent, so the total likelihood is the product over all points. Drop the constant $1/\sqrt{2\pi}$ factors, combine the exponents:

$$L \;\propto\; e^{-\frac{1}{2}\sum_i d_i^2}$$

Maximizing $L$ = maximizing $\log L = -\frac{1}{2}\sum d_i^2$ = **minimizing $\sum_i d_i^2$**, the sum of squared residuals. That is exactly least-squares linear regression. MLE and least squares are the same line, under Gaussian noise.

## Numbers from the code

`week03_code.py` fits 12 points generated around $y = 2x + 1$ with noise $\sigma = 0.8$. Least squares gives $y = 2.0716x + 0.7425$ with SSE $= 2.9375$ and log-likelihood $-12.496$. A deliberately worse line $y = 1.5x + 2$ has SSE $= 12.9442$ and log-likelihood $-17.499$. Smaller SSE, higher likelihood — same ranking, always.

The fitted line, the worse line, and the residuals:

![](../Charts/chart-mle-linear-regression.png)

This is why squared loss is not an arbitrary choice in ML: it is what you get when you assume Gaussian noise and do maximum likelihood. Change the noise assumption and you get a different loss (Laplace noise gives absolute error, for instance).
