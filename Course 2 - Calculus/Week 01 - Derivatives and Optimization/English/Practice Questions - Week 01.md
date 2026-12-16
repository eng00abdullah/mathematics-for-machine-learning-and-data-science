# Practice Questions - Week 01

Try each one before opening the answer.

**Q1.** A car is at 122 m at $t = 10$ s and 202 m at $t = 15$ s. What is its average velocity on that interval, and why is that not necessarily its velocity at $t = 12.5$ s? What extra data would give a better estimate?

<details>
<summary>Answer</summary>

$(202-122)/(15-10) = 80/5 = 16$ m/s. That is the slope of the secant line, an average over the whole interval; inside the interval the car may have gone faster or slower. Measurements closer to 12.5 s give a better estimate — e.g. positions at 12 s (155 m) and 13 s (170 m) give $(170-155)/1 = 15$ m/s. The exact instantaneous velocity is the limit as the interval shrinks to a point: the tangent slope.
</details>

**Q2.** Differentiate: (a) $f(x) = 7$ (b) $f(x) = 3x - 5$ (c) $f(x) = x^5$ (d) $f(x) = x^{-3}$

<details>
<summary>Answer</summary>

(a) $0$. (b) $3$ — the intercept disappears. (c) $5x^4$. (d) $-3x^{-4}$ (power rule: exponent down, subtract 1).
</details>

**Q3.** For $f(x) = x^2$, compute the secant slope at $x = 1$ with $\Delta x = 0.5$ and with $\Delta x = 0.25$. What value are they approaching, and what is $f'(1)$?

<details>
<summary>Answer</summary>

$\Delta x = 0.5$: $(2.25-1)/0.5 = 2.5$. $\Delta x = 0.25$: $(1.5625-1)/0.25 = 2.25$. They approach 2, and indeed $f'(x) = 2x$ gives $f'(1) = 2$.
</details>

**Q4.** Where is $f(x) = x^2 - 6x + 5$ minimized? Use the derivative, and give the minimum value.

<details>
<summary>Answer</summary>

$f'(x) = 2x - 6 = 0$ gives $x = 3$ (sum and scalar rules term by term). Minimum value $f(3) = 9 - 18 + 5 = -4$. The parabola opens upward, so this candidate is the global minimum.
</details>

**Q5.** Differentiate $f(x) = 4x^3 + 2\sin x - \log x$.

<details>
<summary>Answer</summary>

Term by term (scalar + sum rules): $f'(x) = 12x^2 + 2\cos x - 1/x$.
</details>

**Q6.** Differentiate $f(x) = x^2 e^x$ and evaluate at $x = 1.3$ approximately. (Check against `week01_code.py`.)

<details>
<summary>Answer</summary>

Product rule: $f'(x) = 2x e^x + x^2 e^x = e^x(2x + x^2)$. At $x = 1.3$: $\approx 15.7413$, matching the numeric derivative in the code.
</details>

**Q7.** Differentiate $f(x) = (x^2+1)^3$. Explain where the outer derivative is evaluated.

<details>
<summary>Answer</summary>

Chain rule: $f'(x) = 3(x^2+1)^2 \cdot 2x$. The outer derivative $3(\cdot)^2$ is evaluated at the inside function $x^2+1$ (not at $x$), then multiplied by the inner derivative $2x$. At $x = 1.3$ this is $\approx 56.4416$.
</details>

**Q8.** $f(x) = x^2$ and $g(y) = \sqrt{y}$ are inverses. Without differentiating $\sqrt{y}$ directly, find $g'(9)$.

<details>
<summary>Answer</summary>

$g'(y) = 1/f'(x)$ where $y = f(x)$. $y = 9$ means $x = 3$, and $f'(3) = 6$, so $g'(9) = 1/6$. (Same pattern as $g'(1) = 1/2$ and $g'(4) = 1/4$ in the lecture.)
</details>

**Q9.** What is the slope of the tangent to $y = e^x$ at $x = 2$? And the slope of the tangent to $y = \log x$ at $x = e^2$? Why are they related?

<details>
<summary>Answer</summary>

$(e^x)' = e^x$, so at $x = 2$ the slope is $e^2 \approx 7.39$ — equal to the height. $(\log x)' = 1/x$, so at $x = e^2$ the slope is $1/e^2 \approx 0.135$. They are reciprocals because $\log$ is the inverse of $e^x$, and inverse functions have reciprocal tangent slopes at matching points.
</details>

**Q10.** For each function, say where it is not differentiable and why: (a) $|x|$ (b) $f(x) = 2$ for $x < -1$, $x+1$ for $x > -1$ (c) $x^{1/3}$.

<details>
<summary>Answer</summary>

(a) At $x = 0$: corner — left slope $-1$, right slope $+1$, no unique tangent. (b) At $x = -1$: jump discontinuity; not continuous there, so not differentiable. (c) At $x = 0$: vertical tangent, slope undefined.
</details>

**Q11.** A bank pays 100% yearly interest compounded monthly (bank 12). Starting from \$1, how much after one year? What is the absolute limit with infinitely frequent compounding?

<details>
<summary>Answer</summary>

$(1 + 1/12)^{12} \approx \$2.613$. The limit as $n \to \infty$ of $(1+1/n)^n$ is $e \approx \$2.71828$ — more compounding always helps, but with diminishing returns bounded by $e$.
</details>

**Q12.** Power lines are at positions 2 and 8. Where should the house go to minimize $(x-2)^2 + (x-8)^2$, and what is the minimum cost? What if a third line is added at position 5?

<details>
<summary>Answer</summary>

Midpoint: $x = (2+8)/2 = 5$, cost $9 + 9 = 18$. With lines at 2, 8, 5 the optimum is the average $(2+8+5)/3 = 5$ again, cost $9 + 9 + 0 = 18$. In general the squared-loss optimum is the average of the positions.
</details>

**Q13.** In the coin game (7 heads, 3 tails), compute $P(\text{win})$ for $p = 0.7$ and $p = 0.5$. Then use the log trick to show $p = 0.7$ is optimal among all coins.

<details>
<summary>Answer</summary>

$p = 0.7$: $0.7^7 \cdot 0.3^3 \approx 0.00222$. $p = 0.5$: $0.5^{10} \approx 0.00098$. For general $p$, maximize $G(p) = 7\log p + 3\log(1-p)$ (same maximizer as $g(p) = p^7(1-p)^3$). $G'(p) = 7/p - 3/(1-p) = 0$ gives $7(1-p) = 3p$, so $p = 0.7$. The endpoints $p = 0, 1$ give probability 0, so $p = 0.7$ is the global optimum.
</details>

**Q14.** Why does ML minimize log loss instead of maximizing a product of probabilities directly? Give both reasons from the lecture, with the $0.5^{1000}$ example.

<details>
<summary>Answer</summary>

(1) Derivatives: a product of many terms needs repeated product rule and gets messy; log turns it into a sum, differentiated term by term (each term contributing something like $1/p$). (2) Numerics: products of many numbers in $(0,1)$ underflow — $0.5^{1000} \approx 9.3\times10^{-302}$ is already near the representable limit, and longer products collapse to 0. The log, $1000\log 0.5 \approx -693.1$, is a comfortable number. We minimize the negative log because $\log p < 0$ for $0<p<1$, making log loss a positive quantity to minimize.
</details>
