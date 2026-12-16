# 17 - Bayesian Statistics - Updating Priors

The machinery is just Bayes' theorem, which you already know:

$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}$$

Read it as updating: **posterior** $P(A\mid B)$ = **likelihood** $P(B\mid A)$ times **prior** $P(A)$, divided by the **evidence** $P(B)$ (probability of seeing $B$ at all, computed by summing over both ways it can happen: $P(B) = P(B\mid A)P(A) + P(B\mid \neg A)P(\neg A)$).

## Fair coin or biased coin?

A mystery coin is either fair ($\theta = 0.5$) or biased ($\theta = 0.8$). Prior belief: 75% fair, 25% biased. Flip it once: heads. Update:

$$P(\text{head}) = 0.5 \cdot 0.75 + 0.8 \cdot 0.25 = 0.575$$

$$P(\text{fair} \mid \text{head}) = \frac{0.5 \cdot 0.75}{0.575} \approx 0.652, \qquad P(\text{biased} \mid \text{head}) = \frac{0.8 \cdot 0.25}{0.575} \approx 0.348$$

One head moved belief from 75% fair down to about 65% fair. The two posteriors still sum to 1, as they must. Note the direction and the size: evidence for bias, but one flip is weak evidence, so the move is modest. That proportionality is the Bayesian style.

## General form

Replace events with random variables: $Y$ for the unknown (here the coin type), $X$ for the evidence (here the flip). For discrete variables, with PMFs:

$$P(Y = y \mid X = x) = \frac{P(X = x \mid Y = y)\,P(Y = y)}{P(X = x)}$$

Four combinations exist — discrete/continuous for each of $X$ and $Y$ — and the rule is mechanical: use the PMF for a discrete variable, the PDF for a continuous one. In ML the unknown is usually a parameter, written $\theta$ instead of $Y$:

$$P(\theta \mid \text{data}) \propto P(\text{data} \mid \theta)\,P(\theta)$$

The $\propto$ (proportional to) is because $P(\text{data})$ is a constant once the data is fixed — it only rescales the curve so it integrates to 1, and rescaling never moves the maximum. Next video uses exactly this.
