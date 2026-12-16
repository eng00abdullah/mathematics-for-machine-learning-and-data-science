# 13 - Regularization

Three models fit the same dataset: a line, a quadratic, and a degree-10 polynomial. Their losses (squared error) are 10, 2, and 0.1. By loss alone the degree-10 polynomial wins — but it is a chaotic curve that chases every point and will not generalize. The data's real shape is an upward quadratic.

**Regularization** fixes this by adding a penalty for complexity to the loss. With **L2 regularization** the penalty is the sum of squares of the coefficients (excluding the constant term):

| model | loss | L2 penalty | loss + penalty |
|---|---|---|---|
| $y = 4x + 3$ | 10 | $4^2 = 16$ | 26 |
| $y = 2x^2 - 4x + 5$ | 2 | $2^2 + (-4)^2 = 20$ | 22 |
| degree-10 polynomial | 0.1 | 262 | 262.1 |

Now the quadratic wins, which is the model we actually want. We traded a little fit for a much simpler model.

In general, with regularization parameter $\lambda$ controlling how hard to penalize:

$$\text{regularized loss} = \text{loss} + \lambda \sum_i a_i^2$$

The table above is the case $\lambda = 1$. Small $\lambda$: penalty barely matters, risk overfitting. Large $\lambda$: coefficients get crushed toward 0, risk underfitting. Choosing $\lambda$ is part of model design.

What the three fits look like on quadratic-shaped data (simulated, same idea as the lecture picture):

![](../Charts/chart-regularization-models.png)

> [!note] Screen-only numbers
> The degree-10 coefficients and the losses 10 / 2 / 0.1 were shown on screen; only the penalty total 262 is stated in the transcript. Treat the table as an illustration of the mechanism, not numbers to recompute.

Hold on to the question the lecture ends with: what does penalizing coefficients have to do with probability and MLE? Lecture 19 answers it — the penalty is a prior in disguise.
