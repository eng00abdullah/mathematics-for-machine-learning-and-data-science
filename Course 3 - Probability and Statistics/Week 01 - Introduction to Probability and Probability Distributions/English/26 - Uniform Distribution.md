# 26 - Uniform Distribution

Simplest continuous distribution: every value in an interval $[a, b]$ equally likely. Bus every 10 minutes, unknown schedule — your wait is spread evenly over $[0, 10]$. Call center answering any time in $[0, 15]$ minutes with equal probability: 200 recorded waits scatter evenly, histogram roughly flat.

Constant PDF on $[a,b]$, zero outside. The constant is forced by area $= 1$: height $\times (b-a) = 1$, so

$$f_X(x) = \frac{1}{b-a} \quad \text{for } a \le x \le b, \qquad X \sim \text{Uniform}(a, b)$$

For $[0, 15]$: height $= 1/15 \approx 0.0667$, and e.g. $P(T \le 5) = 5/15 = 1/3$. Wider interval, lower height — the area must stay 1.

CDF: $F_X(x) = 0$ for $x < a$, $F_X(x) = 1$ for $x > b$, and in between it is the fraction of the interval covered:

$$F_X(x) = \frac{x - a}{b - a} \qquad (a \le x \le b)$$

Special case $\text{Uniform}(0,1)$: PDF height 1, CDF is just $F_X(x) = x$ — flat, diagonal, flat. That one matters beyond this lecture: it is what computer random-number generators produce, and lecture 29 builds all other sampling on top of it.

The chart below shows uniform PDFs of different widths and the Uniform(0,1) CDF ramp.

![](../Charts/chart-uniform.png)

> [!note] Transcript slips
> The transcript says "a continuous variable is set to follow a continuous distribution if all possible values have the same frequency" — it means the *uniform* distribution. It also rounds $1/15$ to 0.06; the value is $0.0667$.
