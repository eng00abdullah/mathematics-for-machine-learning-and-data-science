# 25 - Cumulative Distribution Function

Computing areas every time is annoying. The **cumulative distribution function (CDF)** pre-accumulates them:

$$F_X(x) = P(X \le x)$$

Capital $F$ — lowercase $f$ is reserved for the PDF. $F_X(x)$ is the area under the PDF from $-\infty$ up to $x$, read off as a height instead of computed as an area. Interval probabilities become subtraction: $P(a < X \le b) = F_X(b) - F_X(a)$.

Properties, always:

- $0 \le F_X(x) \le 1$ (it is a probability).
- $F_X(x) \to 0$ at the far left, $F_X(x) \to 1$ at the far right.
- Never decreases — accumulating non-negative probability can only grow or stay flat.

Discrete vs continuous CDFs look different. Discrete: flat stretches with **jumps** at the possible values, jump height $= P(X = x)$. Continuous: a smooth S-curve, no jumps, because single points carry no mass.

The chart below puts PDF, continuous CDF, and a discrete CDF (heads in 5 tosses) side by side. For the standard normal, $F(1) \approx 0.841$: about 84% of the probability sits at or below $x = 1$.

![](../Charts/chart-cdf.png)

PDF and CDF carry the same information in different packaging; use whichever is more convenient. The CDF also turns out to be the key to sampling (lecture 29).
