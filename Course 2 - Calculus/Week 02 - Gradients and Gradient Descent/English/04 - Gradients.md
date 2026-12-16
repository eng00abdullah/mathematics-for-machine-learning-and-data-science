# 04 - Gradients

The gradient is just all the partial derivatives collected into one vector. Nothing new to calculate, just a tidy package.

For $f(x, y) = x^2 + y^2$ the partial derivatives are $\frac{\partial f}{\partial x} = 2x$ and $\frac{\partial f}{\partial y} = 2y$, so the gradient is the vector

$$\nabla f = \begin{pmatrix} 2x \\ 2y \end{pmatrix}$$

The symbol $\nabla$ is called nabla. In general $\nabla f$ is the vector of partial derivatives with respect to every variable: 2 entries for 2 variables, 17 entries for 17 variables.

The gradient is also a good description of the tangent plane, because its entries are the slopes of the two tangent lines that form the plane.

## Exercise

Find the gradient of $f(x, y) = x^2 + y^2$ at the point $(2, 3)$.

Replace $x = 2$ and $y = 3$ in $(2x, 2y)$: the gradient is $(4, 6)$.

The chart below shows the gradient arrows on the contour circles of $x^2 + y^2$. They point straight outwards, across the contours, in the direction where $f$ grows fastest.

![](../Charts/chart-gradient-contours.png)

That uphill direction is the key fact for later: the negative gradient $-\nabla f$ points downhill, which is exactly where gradient descent steps.
