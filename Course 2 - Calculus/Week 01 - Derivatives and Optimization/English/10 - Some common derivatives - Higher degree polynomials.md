# 10 - Some common derivatives - Higher degree polynomials

Next: the cubic $y = x^3$, same secant game, this time at $x = 0.5$ where $y = (1/2)^3 = 1/8$.

| $\Delta x$ | slope $\frac{(0.5+\Delta x)^3 - 0.125}{\Delta x}$ |
|---|---|
| 1 | $\frac{27/8 - 1/8}{1} = 3.25$ |
| 1/2 | $\frac{1 - 1/8}{1/2} = 1.75$ |
| 1/4 | 1.1875 |
| 1/8 | 0.953125 |
| 1/16 | 0.84765625 |
| 1/1000 | 0.7515 |

The slopes converge to $0.75$, so $f'(0.5) = 0.75 = 3 \times 0.5^2$. Formally:

$$\frac{(x+\Delta x)^3 - x^3}{\Delta x} = 3x^2 + 3x\Delta x + \Delta x^2 \;\xrightarrow[\Delta x \to 0]{}\; 3x^2$$

(every term still containing $\Delta x$ dies in the limit). So:

$$f(x) = x^3 \qquad\Longrightarrow\qquad f'(x) = 3x^2$$

Same pattern as $x^2 \to 2x$: bring the exponent down as a multiplier, subtract 1 from the exponent. Next video makes that a general rule.

> Transcript slips: $7/8$ is read as "0.86" (it is 0.875; the slope 1.75 is still right), and a few $\Delta f$ values are rounded hard (0.3, 0.12). The slopes in the table above are the exact ones, verified in `week01_code.py`.
