# 18 - Properties of the derivative - Multiplication by scalars

Now the rules for building derivatives of complicated functions from simple ones: scalar multiplication, sum, product, chain. First one is the easiest.

If $f = c \cdot g$ for a constant $c$, then:

$$f'(x) = c \cdot g'(x)$$

Why: compare $y = x^2$ with $y = 2x^2$. On $x^2$, the secant from $(1,1)$ to $(2,4)$ has slope $\frac{4-1}{2-1} = 3$. On $2x^2$ the matching points are $(1,2)$ and $(2,8)$, slope $\frac{8-2}{2-1} = 6$ — exactly double. The run is unchanged, the rise doubled, so every secant slope doubles; taking the limit, the tangent slope doubles too: at $x=1$ it goes from 2 to 4.

Picture: multiplying a function by $c$ stretches its graph vertically by a factor $c$, so all slopes scale by $c$. Works for any constant, including negative ones (which flip the graph and the sign of every slope).

Quick use: $(5x^3)' = 5 \cdot 3x^2 = 15x^2$. Numeric check in `week01_code.py`: $(2x^2)'$ at $x = 1.3$ is $5.2 = 4 \times 1.3$.
