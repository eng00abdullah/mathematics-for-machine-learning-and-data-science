# 05 - Gradients and maxima-minima

The gradient finds minima and maxima of multi-variable functions the same way the derivative does for one variable: set it to zero and solve.

## One variable reminder

For $f(x) = x^2$, the minimum is where the slope is $0$. Solve $f'(x) = 2x = 0$ and you get $x = 0$.

## Two variables

For $f(x, y) = x^2 + y^2$, at the minimum the tangent plane is parallel to the floor. That happens at every local minimum and maximum. Parallel to the floor means both tangent lines in the two slices are flat, so both partial derivatives are $0$:

$$\frac{\partial f}{\partial x} = 2x = 0, \qquad \frac{\partial f}{\partial y} = 2y = 0$$

Solving gives $(x, y) = (0, 0)$, the bottom of the bowl.

The chart below puts the two cases side by side: flat tangent line in one variable, both partial derivatives zero in two variables.

![](../Charts/chart-gradient-zero-minimum.png)

With more variables it is the same idea with more equations: a function of 12 variables needs all 12 partial derivatives equal to $0$ at a minimum or maximum.

So the recipe is: set every partial derivative to $0$, solve the system of equations, and the solutions are your candidates for minima and maxima. Sometimes solving that system is easy, sometimes it takes work, and sometimes (later this week) it is not practical at all, which is where gradient descent comes in.
