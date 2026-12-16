# 14 - Optimization using Gradient Descent - Least squares with multiple observations

Two views of the same thing, then the general case with many data points.

## The line and the loss bowl

Left picture: the points and the line $y = mx + b$ trying to fit them, with squared vertical gaps as the cost. Right picture: the $(m, b)$ plane as a floor, with the cost $E(m, b)$ as height. Every point $(m, b)$ on the floor is one line on the left. A good line sits low in the bowl with small error; an awful line sits high up with large loss.

Gradient descent walks down the bowl on the right. As it changes $m$ and $b$, the line on the left fits better and better. That is how you solve linear regression with gradient descent.

The chart below is that bowl for the three power-line points, with the descent path into the minimum.

![](../Charts/chart-least-squares-loss-bowl.png)

## Many observations: TV advertising

Now a realistic version. An agency has a TV advertising budget $x$ and wants to predict sales $y$. More budget, more sales. Fit a line $y = mx + b$ to $n$ observations $(x_1, y_1), \ldots, (x_n, y_n)$.

For one point $(x_1, y_1)$, the line at $x_1$ has height $mx_1 + b$, so the gap is $y_1 - (mx_1 + b)$, or equally $(mx_1 + b) - y_1$ since it gets squared anyway. The loss at that point is the squared gap.

Add the losses over all points and average them. The cost function is

$$L(m, b) = \frac{1}{2n} \sum_{i=1}^{n} (m x_i + b - y_i)^2$$

The extra $2$ is there so that when you differentiate, it cancels the $2$ coming down from the square. It does not matter for the answer: multiplying or dividing the cost by a constant leaves the minimising $m$ and $b$ exactly where they were.

## Gradient descent on $L$

Start at $(m_0, b_0)$, some random line. Then iterate

$$(m_{k+1}, b_{k+1}) = (m_k, b_k) - \alpha \, \nabla L(m_k, b_k)$$

many times, until the fit is good. Each step gives a slightly better line. This is the formal gradient descent algorithm for linear regression, and the same pattern (cost function, gradient, small steps) is how much bigger machine learning models are trained.

(`week02_code.py` writes out the gradients of $L$ and checks them on the three power-line points, where the optimum is again $m = 0.5$, $b = 7/3$.)

> Transcript slips: the recap says "the parallel problem" (it is the power line problem); the point on the line is read as "$(x_1, x_1 + b)$" (it is $(x_1, mx_1 + b)$); and the update is described as subtracting "the learning rate times the loss" (it is the learning rate times the gradient of the loss). The formula for $L$ itself is shown on screen and described as the average with an extra $2$, which is the $\frac{1}{2n}$ form written above.
