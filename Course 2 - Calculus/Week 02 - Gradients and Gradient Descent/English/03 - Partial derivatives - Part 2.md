# 03 - Partial derivatives - Part 2

One more example to make partial derivatives stick, this time where the variables are multiplied together instead of added:

$$f(x, y) = 3x^2 y^3$$

## Partial derivative with respect to $x$

Step 1: treat $y$ as a constant. Cover $y^3$ with a box so you remember it is just a constant number.

Step 2: differentiate with the normal rules. The $3$ is a constant and multiplies through, the derivative of $x^2$ is $2x$, and the boxed constant $y^3$ multiplies through unchanged:

$$\frac{\partial f}{\partial x} = 3 \cdot 2x \cdot y^3 = 6xy^3$$

## Partial derivative with respect to $y$

Now treat $x$ as the constant and box $x^2$. The $3$ multiplies through, the boxed $x^2$ multiplies through, and the derivative of $y^3$ is $3y^2$:

$$\frac{\partial f}{\partial y} = 3x^2 \cdot 3y^2 = 9x^2y^2$$

Quick check at a point, say $(1, 2)$: $\frac{\partial f}{\partial x} = 6 \cdot 1 \cdot 8 = 48$ and $\frac{\partial f}{\partial y} = 9 \cdot 1 \cdot 4 = 36$. (`week02_code.py` confirms.)

The habit to build: before differentiating, decide which variable is "alive" and treat everything else as a plain number.
