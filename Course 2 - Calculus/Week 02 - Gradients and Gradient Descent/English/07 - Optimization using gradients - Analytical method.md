# 07 - Optimization using gradients - Analytical method

The power line example, now in two dimensions, and it turns into linear regression. Three power lines sit at points in the $xy$ plane. You want to place a straight fiber line $y = mx + b$ so that connecting each power line to it (with a wire parallel to the $y$-axis) costs as little as possible, where the cost of one connection is the square of the wire length.

The three power lines are at $(1, 2)$, $(2, 5)$ and $(3, 3)$.

## Building the cost function

The variables now are $m$ (slope) and $b$ (intercept), not $x$ and $y$. For the point $(1, 2)$: the line at $x = 1$ has height $m + b$, so the wire length is $m + b - 2$ and its cost is $(m + b - 2)^2$. Same for the others:

$$E(m, b) = (m + b - 2)^2 + (2m + b - 5)^2 + (3m + b - 3)^2$$

Expanding and collecting terms:

$$E(m, b) = 14m^2 + 3b^2 + 12mb - 42m - 20b + 38$$

## Setting the gradient to zero

Quiz 1: $\frac{\partial E}{\partial m} = 28m + 12b - 42$.

Quiz 2: $\frac{\partial E}{\partial b} = 12m + 6b - 20$.

Set both to $0$ and solve the linear system (this is the linear algebra from Course 1):

$$28m + 12b = 42, \qquad 12m + 6b = 20$$

Double the second equation to get $24m + 12b = 40$, subtract it from the first: $4m - 2 = 0$, so $m = \frac{1}{2}$. Plug back into the second: $6b + 12 \cdot 0.5 - 20 = 0$, so $6b = 14$ and $b = \frac{7}{3}$.

The best line is $y = \frac{1}{2}x + \frac{7}{3}$, and the minimum cost is

$$E\left(\tfrac{1}{2}, \tfrac{7}{3}\right) = 4.167$$

The chart below shows the three points, the best line, and the vertical gaps whose squares add up to that cost.

![](../Charts/chart-least-squares-line.png)

## Why this matters, and its limit

This is linear regression: given points, find the closest line to them, where "closest" means smallest sum of squared vertical gaps (least squares). It is one of the most important models in machine learning.

The catch: solving the system exactly gets expensive when there are many variables. Is there a faster way? Yes, gradient descent, next videos.

> Transcript slips: the connection point for $(1, 2)$ is read as "0.1m plus b" (it is the point $(1, m + b)$); $\frac{\partial E}{\partial b}$ is read as "6b plus 12 and minus 20" (it is $12m + 6b - 20$); and doubling the second equation is garbled, it gives $24m + 12b - 40 = 0$, which is what makes the subtraction give $4m - 2 = 0$.
