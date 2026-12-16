# 08 - Some common derivatives - Lines

Goal for the next videos: derivatives of the functions we actually know — constants, lines, quadratics, polynomials, exponentials, logarithms, trig. They all have nice simple derivatives.

## Constant function

$f(x) = c$, a horizontal line ($c$ could be $-173.5$, anything, as long as it never changes). The tangent everywhere is the line itself. Slope between any two points: $\Delta y = c - c = 0$, so

$$\frac{\Delta y}{\Delta x} = 0 \qquad\Longrightarrow\qquad f'(x) = 0$$

## General line

$f(x) = ax + b$, where $a$ is the slope and $b$ the $y$-intercept. The tangent at every point is the line itself, so the derivative should just be $a$. Checking with the definition, using the points $(x, ax+b)$ and $(x+\Delta x,\ a(x+\Delta x)+b)$:

$$\frac{\Delta y}{\Delta x} = \frac{a(x+\Delta x)+b - (ax+b)}{\Delta x} = \frac{a\Delta x}{\Delta x} = a$$

So:

$$f(x) = ax + b \qquad\Longrightarrow\qquad f'(x) = a$$

Note the intercept $b$ disappears — shifting a line up or down does not change its slope. (This is also the constant rule hiding inside: $b$ alone would differentiate to 0.)

> Transcript slip: the second point's coordinates and the numerator are garbled in the transcript ("a x plus Delta x b plus b"); the correct expansion is the one above. Also "this line has a slope of eight" is a mis-hearing of "slope of $a$".
