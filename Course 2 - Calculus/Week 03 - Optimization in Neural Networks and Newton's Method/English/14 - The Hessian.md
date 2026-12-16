# 14 - The Hessian

In several variables, the second derivative is a matrix full of second derivatives: the **Hessian**. It is what multivariable Newton's method uses, and it carries the curvature information for optimization.

## One variable vs two

One variable: $f(x)$, first derivative $f'(x)$, second derivative $f''(x)$ — rate of change of the rate of change.

Two variables: $f(x, y)$ has two first derivatives, $f_x$ and $f_y$, packaged as the gradient $\nabla f$. For second derivatives, each of $f_x$ and $f_y$ can be differentiated with respect to $x$ or $y$: four second partials.

## Example

$$f(x, y) = 2x^2 + 3y^2 - xy$$

First derivatives:

$$f_x = 4x - y, \qquad f_y = 6y - x$$

Second derivatives:

$$f_{xx} = 4, \qquad f_{xy} = -1, \qquad f_{yx} = -1, \qquad f_{yy} = 6$$

Notice $f_{xy} = f_{yx}$: differentiating first in $x$ then in $y$ gives the same as first in $y$ then in $x$. This holds almost always — precisely, when both mixed partials are continuous (the lecture says "when both partial derivatives are differentiable", which is close enough for practice). So the Hessian is symmetric.

The pure terms $f_{xx}$ and $f_{yy}$ work like the one-variable second derivative along each axis. The mixed terms say how the slope along one axis changes as you move along the other.

## The Hessian matrix

Put the four second partials in a matrix:

$$H = \begin{pmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{pmatrix} = \begin{pmatrix} 4 & -1 \\ -1 & 6 \end{pmatrix}$$

In Leibniz notation the entries are $\frac{\partial^2 f}{\partial x^2}$, $\frac{\partial^2 f}{\partial x \, \partial y}$, $\frac{\partial^2 f}{\partial y \, \partial x}$, $\frac{\partial^2 f}{\partial y^2}$.

> Correction: the lecture's spoken Leibniz list includes "$d^2 x$ over $dy^2$" — every entry is a second derivative of $f$, so it should be $\frac{\partial^2 f}{\partial y^2}$.

Summary of the analogy: one variable, second derivative is the number $f''(x)$; two (or $n$) variables, it is the Hessian matrix of all second partials. For $n$ variables the Hessian is $n \times n$.

Next: what the Hessian tells you about minima, maxima and saddle points.
