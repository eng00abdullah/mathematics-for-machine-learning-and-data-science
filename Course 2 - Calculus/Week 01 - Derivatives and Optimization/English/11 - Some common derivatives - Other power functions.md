# 11 - Some common derivatives - Other power functions

Now a "complicated" one: $f(x) = 1/x = x^{-1}$, a hyperbola. At $x = 1$, $y = 1$, secant slopes:

| $\Delta x$ | slope |
|---|---|
| 1 | $\frac{1/2 - 1}{1} = -0.5$ |
| 1/2 | $\frac{2/3 - 1}{1/2} = -2/3 \approx -0.67$ |
| 1/4 | $-0.8$ |
| 1/8 | $\approx -0.89$ |
| 1/16 | $\approx -0.94$ |
| 1/1000 | $\approx -0.999$ |

Converging to $-1$. Formally:

$$\frac{1}{x+\Delta x} - \frac{1}{x} \text{ over } \Delta x = \frac{-\Delta x}{x(x+\Delta x)} \cdot \frac{1}{\Delta x} = \frac{-1}{x(x+\Delta x)} \;\xrightarrow[\Delta x \to 0]{}\; \frac{-1}{x^2}$$

$$f(x) = x^{-1} \qquad\Longrightarrow\qquad f'(x) = -x^{-2}$$

## The power rule

Line up what we have: $(x^2)' = 2x^1$, $(x^3)' = 3x^2$, $(x^{-1})' = -1x^{-2}$. The pattern: the exponent comes down as a multiplier, then subtract 1 from the exponent. In general:

$$\frac{d}{dx} x^n = n x^{n-1}$$

Examples: $(x^{100})' = 100x^{99}$ and $(x^{-100})' = -100x^{-101}$. This one rule covers lines ($x^1 \to 1$), constants ($x^0 \to 0$), quadratics, cubics and negative powers.

The chart below shows the three examples with their derivatives.

![](../Charts/chart-power-rule.png)

> Transcript slips: the algebra in the middle is garbled ("x minus Delta x plus x", "we have 1 minus 1 over x squared" — it should be $-1/x^2$), and in the pattern summary $x^2$ is said to become "$2x$ to the minus 1" instead of $2x^1$. The final formulas are all correct.
