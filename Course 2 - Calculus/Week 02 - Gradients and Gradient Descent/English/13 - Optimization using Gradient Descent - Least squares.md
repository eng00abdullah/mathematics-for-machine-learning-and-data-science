# 13 - Optimization using Gradient Descent - Least squares

Back to the power line problem, solved this time with gradient descent instead of algebra. Even with two variables the analytical solution was a bit cumbersome; gradient descent is fast and easy.

Reminder of the problem: find the line $y = mx + b$ minimising the sum of squared connection costs

$$E(m, b) = (m + b - 2)^2 + (2m + b - 5)^2 + (3m + b - 3)^2$$

Analytically the answer was $m = \frac{1}{2}$, $b = \frac{7}{3}$, with minimum cost $E = 4.167$.

## Gradient descent version

The gradient of $E$ is already known from the analytical video:

$$\nabla E = \begin{pmatrix} 28m + 12b - 42 \\ 12m + 6b - 20 \end{pmatrix}$$

Start at some initial point $(m_0, b_0)$, a random slope and intercept, then iterate:

$$(m_{k+1}, b_{k+1}) = (m_k, b_k) - \alpha \, \nabla E(m_k, b_k)$$

Tiny steps downhill in the $(m, b)$ plane, until you reach the minimum.

The chart below shows the cost $E(m, b)$ as contours over the $(m, b)$ plane, with a gradient descent path from $(0, 0)$ using $\alpha = 0.01$ (the lecture does not give a starting point or learning rate here, so these are the ones from `week02_code.py`).

![](../Charts/chart-least-squares-loss-bowl.png)

From $(0, 0)$ the first step is $(m, b) = (0.42, 0.20)$, and after enough steps it settles at $(0.5, 2.3333)$ with $E = 4.1667$, the same answer the analytical method gave.
