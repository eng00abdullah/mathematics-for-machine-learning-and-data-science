# 24 - Optimization of squared loss - The two powerline problem

Two power lines: blue at position $a$, orange at position $b$ (distances from the origin), house at position $x$. Distances are $x - a$ and $b - x$; since $(b-x)^2 = (x-b)^2$, signs do not matter after squaring, so write both costs the same way. Total cost:

$$C(x) = (x-a)^2 + (x-b)^2$$

Picture each cost as the area of a square with side equal to the distance. Too far left and the orange square is huge; too far right and the blue square is huge; somewhere in the middle the total area is smallest.

## Solving with calculus

$C(x)$ is a quadratic opening upward (the $x^2$ coefficient is 2, positive), so its minimum is where the derivative is zero. Using the chain rule, $\frac{d}{dx}(x-a)^2 = 2(x-a)$:

$$C'(x) = 2(x-a) + 2(x-b) = 0$$
$$2x - a - b = 0 \qquad\Longrightarrow\qquad x = \frac{a+b}{2}$$

The optimal spot is exactly the **midpoint** of the two power lines — the average of their positions. That word "average" is the hint for three lines.

The chart below shows squared-cost parabolas adding up to one total parabola with its minimum at the average (drawn for three lines, next video; the two-line case is the same picture with one parabola fewer).

![](../Charts/chart-squared-loss.png)

> Transcript slip: mid-derivation it says "x equal a plus b" before correcting to $x = (a+b)/2$.
