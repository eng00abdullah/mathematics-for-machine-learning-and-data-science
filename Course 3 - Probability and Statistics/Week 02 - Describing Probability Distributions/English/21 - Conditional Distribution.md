# 21 - Conditional Distribution

Marginalizing ignores the other variable. Conditioning **fixes** it: what is the distribution of height among 9-year-olds only?

Take the age-9 row of the joint table: height 49 with probability 0.3, height 50 with probability 0.1, everything else 0. But that row sums to 0.4, not 1 — it is not yet a distribution. Normalize by dividing by the row sum:

$$P(Y = 49 \mid X = 9) = \frac{0.3}{0.4} = \frac34, \qquad P(Y = 50 \mid X = 9) = \frac{0.1}{0.4} = \frac14$$

The general formula is the conditional probability rule from week 1, applied cell by cell:

$$p_{Y|X}(y \mid x) = \frac{p_{XY}(x, y)}{p_X(x)}$$

joint divided by the marginal of the variable you conditioned on. The denominator is exactly the row sum, which is why normalizing the slice and applying the formula are the same thing.

## Checks

Independent dice: condition on the first die being 4. The row has six cells of $1/36$; dividing by the marginal $p_X(4) = 1/6$ gives $1/6$ for each value of the second die. Knowing the first die tells you nothing — which is what independence means: $p_{Y|X}(y \mid x) = p_Y(y)$ for all $x$.

Continuous version: slice the joint density at, say, waiting time $x = 4$ minutes. The slice is a curve over ratings; normalize it (divide by the marginal density $f_X(4)$) and you get the conditional density

$$f_{Y|X}(y \mid x) = \frac{f_{XY}(x, y)}{f_X(x)}$$

Same formula, densities instead of masses. Conditional distributions are the engine behind prediction: $f_{Y|X}$ is literally "the distribution of the outcome given what we observed", and regression models are estimates of its mean.
