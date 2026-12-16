# 17 - Existence of the derivative

Not every function has a derivative everywhere. A function is **differentiable at a point** if you can draw a *unique* tangent there; differentiable on an interval if that holds at every point of the interval. Three ways it can fail:

## 1. Corner or cusp

$f(x) = |x|$: that is $x$ for $x \ge 0$ and $-x$ for $x < 0$ (so $|7| = 7$, $|-7| = 7$). Differentiable everywhere except the origin, where the left slope is $-1$, the right slope is $+1$, and no single tangent fits. Quiz version: a function with a corner at $x = 1$ is not differentiable at $x = 1$ (and so not differentiable as a whole function). Pencil test: if you have to stop and turn a corner while drawing, no derivative there.

## 2. Jump discontinuity

Example: $f(x) = 2$ for $x < -1$, and $f(x) = x + 1$ for $x > -1$. At $x = -1$ the graph jumps; you must lift the pencil. A function that is not continuous at a point is not differentiable there — there is no sensible tangent.

## 3. Vertical tangent

$f(x) = x^{1/3}$ looks smooth, but at the origin the tangent is vertical. A vertical line has undefined slope (rise over a run of 0 — "infinity" is not a number), so $f$ is not differentiable at $x = 0$.

The chart below shows all three failure modes side by side.

![](../Charts/chart-non-differentiable.png)

Recap: corners/cusps, jump discontinuities and vertical tangents are the three non-differentiable cases to recognize on sight. This matters later: optimization by "derivative = 0" only searches points where the derivative exists.
