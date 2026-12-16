# Cheat Sheet - Week 02: Gradients and Gradient Descent

## Core idea

One variable: derivative = slope of tangent line. Two or more variables: slice the surface in each direction, and each slice gives a partial derivative. Collect them into the gradient, and use it either to solve for the minimum exactly (gradient $= 0$) or to walk downhill step by step (gradient descent).

## Partial derivatives

Freeze every other variable, then differentiate normally.

$$f(x, y) = x^2 + y^2 \quad\longrightarrow\quad \frac{\partial f}{\partial x} = 2x, \qquad \frac{\partial f}{\partial y} = 2y$$

$$f(x, y) = 3x^2y^3 \quad\longrightarrow\quad \frac{\partial f}{\partial x} = 6xy^3, \qquad \frac{\partial f}{\partial y} = 9x^2y^2$$

Notation: $\frac{\partial f}{\partial x}$ or $f_x$. A function of $n$ variables has $n$ partial derivatives.

## Gradient and tangent plane

$$\nabla f = \begin{pmatrix} \partial f / \partial x \\ \partial f / \partial y \end{pmatrix}$$

- $\nabla f$ points uphill, in the direction of steepest ascent, across the contour lines.
- $-\nabla f$ points downhill, steepest descent.
- Tangent plane at $(x_0, y_0)$: $z = f(x_0, y_0) + f_x(x_0, y_0)(x - x_0) + f_y(x_0, y_0)(y - y_0)$.
- Example: $f = x^2 + y^2$ at $(2, 3)$ has gradient $(4, 6)$; at $(2, 4)$ the tangent plane is $z = 20 + 4(x - 2) + 8(y - 4)$.

## Analytical optimization

At a local minimum or maximum the tangent plane is parallel to the floor:

$$\nabla f = 0 \quad\text{(every partial derivative } = 0\text{)}$$

Solve the system, then check the candidates one by one (some may be maxima, flat edges, or outside the region you care about).

## Gradient descent

| | One variable | Two (or more) variables |
|---|---|---|
| Update | $x_k = x_{k-1} - \alpha f'(x_{k-1})$ | $\mathbf{x}_k = \mathbf{x}_{k-1} - \alpha \nabla f(\mathbf{x}_{k-1})$ |
| Direction | against the slope | against the gradient (steepest descent) |
| Stop when | steps stop changing much | steps become tiny |

- $\alpha$ is the learning rate. Too big: overshoot, oscillate, diverge. Too small: crawl. No definite method finds the perfect one; adaptive methods exist.
- Steps shrink automatically near the minimum because the slope/gradient gets small.
- You never solve $f' = 0$; you only evaluate the derivative/gradient at each step.
- Local minima trap you: run from many different starting points and keep the best result. No guarantee of the global minimum.

## Least squares (linear regression)

Points $(x_i, y_i)$, line $y = mx + b$, squared vertical gaps:

$$E(m, b) = \sum_i (mx_i + b - y_i)^2, \qquad L(m, b) = \frac{1}{2n} \sum_{i=1}^{n} (mx_i + b - y_i)^2$$

The $\frac{1}{2n}$ version averages the loss and the $2$ cancels the one from differentiating the square. Scaling the cost by a constant does not move the minimum.

Gradients of $L$:

$$\frac{\partial L}{\partial m} = \frac{1}{n} \sum_i x_i (mx_i + b - y_i), \qquad \frac{\partial L}{\partial b} = \frac{1}{n} \sum_i (mx_i + b - y_i)$$

Solve $\nabla E = 0$ analytically when small, or run gradient descent on $(m, b)$ when there are many variables/observations. Every point in the $(m, b)$ plane is one line; descent in the loss bowl = better fit.

## NumPy

```python
import numpy as np

# gradient descent on E(m, b) for points (1,2), (2,5), (3,3)
m, b, alpha = 0.0, 0.0, 0.01
for _ in range(2000):
    grad_m = 28 * m + 12 * b - 42
    grad_b = 12 * m + 6 * b - 20
    m, b = m - alpha * grad_m, b - alpha * grad_b
print(m, b)   # 0.5, 2.3333... = 7/3
```

## Numbers to remember from the lectures

- $f(x, y) = x^2 + y^2$: gradient $(2x, 2y)$; at $(2, 3)$ it is $(4, 6)$; minimum at $(0, 0)$.
- $f(x, y) = 3x^2y^3$: partials $6xy^3$ and $9x^2y^2$.
- Sauna $T(x, y) = 85 - \frac{1}{90}x^2(x-6)y^2(y-6)$: coldest point $(4, 4)$, $T = 73.62$. One descent step from $(0.5, 0.6)$ with $\alpha = 0.05$ lands at $(0.5057, 0.6047)$.
- $f(x) = e^x - \log x$: minimum at $x = 0.5671$ (Omega constant). Descent from $0.05$ with $\alpha = 0.005$: $x_1 = 0.1447$, $x_2 = 0.1735$.
- Power lines $(1, 2)$, $(2, 5)$, $(3, 3)$: best line $y = \frac{1}{2}x + \frac{7}{3}$, minimum cost $E = 4.167$.
