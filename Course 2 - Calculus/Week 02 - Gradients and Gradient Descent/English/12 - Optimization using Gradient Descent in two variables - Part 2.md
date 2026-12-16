# 12 - Optimization using Gradient Descent in two variables - Part 2

Gradient descent in two variables is the one-variable method with the derivative replaced by the gradient.

## Why the negative gradient

At your position there are two tangent lines, one per slice, with slopes given by the two partial derivatives. Drawn on the floor as vectors and added together, they give the gradient $\nabla f$.

The gradient points in the direction of steepest ascent: one small step that way gets you to the hottest place reachable in one tiny step. You want the opposite, so step in the direction of the negative gradient $-\nabla f$, the direction of steepest descent. Scale the step by the learning rate $\alpha$:

$$(x_1, y_1) = (x_0, y_0) - \alpha \, \nabla f(x_0, y_0)$$

Exactly the one-variable formula, with the gradient in place of the derivative.

## On the sauna

$$T(x, y) = 85 - \frac{1}{90} x^2 (x - 6) \, y^2 (y - 6)$$

The partial derivatives were already calculated in the earlier sauna video, so the gradient is just those two put into a vector:

$$\nabla T = \begin{pmatrix} -\frac{1}{90} x (3x - 12) y^2 (y - 6) \\ -\frac{1}{90} x^2 (x - 6) y (3y - 12) \end{pmatrix}$$

Start at $(0.5, 0.6)$ with learning rate $\alpha = 0.05$. The gradient there is about $(-0.1134, -0.0935)$, and one step lands at

$$(0.5057, \ 0.6047)$$

a little closer to the minimum. Repeat many times and you get really close to $(4, 4)$.

The chart below shows the full path from the lecture's starting point and learning rate, over the sauna temperature map.

![](../Charts/chart-gradient-descent-2d-path.png)

## The algorithm, and the same warnings

1. Choose a learning rate $\alpha$ and a starting point $(x_0, y_0)$.
2. Update: $(x_k, y_k) = (x_{k-1}, y_{k-1}) - \alpha \, \nabla f(x_{k-1}, y_{k-1})$.
3. Repeat until close enough to the minimum; you can tell because the steps become tiny.

The drawbacks carry over from one variable: you can end up in a local minimum instead of the global one. Starting from several very different places helps: in the lecture's picture, three starts land in three different local minima, one of them the global minimum. There is still no way to be sure you found the global minimum, but with many runs the best result is probably pretty good.

> Transcript slips: the summary calls it the "gradient ascent algorithm" once (it is descent), and the step is described as moving "in the direction of the gradient" where the formula correctly subtracts it. (`week02_code.py` reproduces the first step $(0.5057, 0.6047)$ and reaches $(4, 4)$ with $T = 73.6222$.)
