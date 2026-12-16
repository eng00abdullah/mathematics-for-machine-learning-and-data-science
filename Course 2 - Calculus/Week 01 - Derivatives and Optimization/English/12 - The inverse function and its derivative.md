# 12 - The inverse function and its derivative

An **inverse function** undoes what the original does: if $f$ sends 3 to 5, its inverse sends 5 back to 3. Serrano's image: $f$ puts a hat on a person, the inverse $g$ takes the hat off.

Notation: $g(x) = f^{-1}(x)$. Careful — that $-1$ is just notation, it does **not** mean $1/f(x)$. Applying $f$ then $g$ returns the starting value.

Example: $f(x) = x^2$ and $g(y) = \sqrt{y}$ (positive $x$, positive root). Points swap coordinates: $(1/2, 1/4)$ on $f$ matches $(1/4, 1/2)$ on $g$; $(1,1)$ is on both; $(3/2, 9/4)$ matches $(9/4, 3/2)$; $(\sqrt{3}, 3)$ matches $(3, \sqrt{3})$. The graph of the inverse is the reflection of the original over the diagonal $y = x$.

## Derivatives of inverses are reciprocals

Take a secant on the left with slope $\Delta f / \Delta x$. Under reflection, horizontal and vertical distances swap, so the matching secant on the right has slope $\Delta g / \Delta y = \Delta x / \Delta f$. Taking the limit:

$$g'(y) = \frac{1}{f'(x)} \qquad \text{where } y = f(x)$$

Examples with $f(x) = x^2$, $f'(x) = 2x$, $g(y) = \sqrt{y}$:

- At $(1,1)$: $f'(1) = 2$, so $g'(1) = 1/2$.
- At $(2,4)$ / $(4,2)$: $f'(2) = 4$, so $g'(4) = 1/4$.

The chart below shows the reflection and the reciprocal tangent slopes.

![](../Charts/chart-inverse-reflection.png)

This looks like a curiosity, but it is exactly how we get the derivative of $\log x$ in two videos: log is the inverse of $e^x$.

> Transcript slip: the last sentence says "the derivative of $g$ is 1 over the derivative of $x$" — it should be "of $f$".
