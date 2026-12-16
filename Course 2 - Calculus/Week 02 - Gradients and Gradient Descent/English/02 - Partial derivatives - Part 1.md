# 02 - Partial derivatives - Part 1

A partial derivative is just an ordinary derivative after you freeze all the other variables. Slice the surface, and the slope of the tangent line in that slice is the partial derivative.

## The picture

Take $f(x, y) = x^2 + y^2$ plotted in 3D. Cut it with a vertical plane and you get a parabola, a function of one variable, with a tangent line. Cut it in the other direction and you get another parabola with another tangent line. The two slopes are the two partial derivatives.

The chart below shows both slices through the point $(2, 4)$: fixing $y = 4$ on the left, fixing $x = 2$ on the right.

![](../Charts/chart-partial-derivative-slices.png)

## The calculation

Fix $y$ (say $y = 4$, but the value does not matter) and treat it as a constant. Then $f$ is a function of $x$ only:

$$\frac{\partial f}{\partial x} = 2x + 0 = 2x$$

because $y^2$ is now a constant and the derivative of a constant is $0$.

Fix $x$ instead and differentiate with respect to $y$:

$$\frac{\partial f}{\partial y} = 0 + 2y = 2y$$

Notation: $\frac{\partial f}{\partial x}$ or $f_x$ for the partial derivative with respect to $x$, and $\frac{\partial f}{\partial y}$ or $f_y$ for the one with respect to $y$. The symbol $\partial$ is what marks it as partial.

A function of 10 variables has 10 partial derivatives, one per variable.

## The two steps, slowly

For $f(x, y) = x^2 + y^2$:

1. Treat the other variable as a constant. For $\frac{\partial f}{\partial x}$, $y$ is constant, so $y^2$ might as well be $1$: think of the function as $x^2 + 1$.
2. Differentiate with the normal rules. $\frac{\partial f}{\partial x} = 2x$.

Same for the other one: $x$ is constant, think of the function as $1 + y^2$ (or $7 + y^2$, any constant), so $\frac{\partial f}{\partial y} = 2y$.

> Transcript slip: the notation is read out once as "di f over di y" while differentiating with respect to $x$; it should be $\frac{\partial f}{\partial x}$.
