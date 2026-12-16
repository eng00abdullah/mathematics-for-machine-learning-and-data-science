# Cheat Sheet - Week 01: Introduction to Probability and Probability Distributions

## Basics

$$P(\text{event}) = \frac{\text{favorable outcomes}}{\text{total outcomes}} \quad \text{(equally likely outcomes)}$$

- Sample space: all outcomes. Event: the outcomes you care about. Experiment: process with uncertain outcome.
- Complement: $P(A') = 1 - P(A)$. Use it when "not A" is easier (birthday problem).
- Union ("or"): $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Disjoint: last term is 0, just add.
- Intersection ("and"), independent: $P(A \cap B) = P(A)P(B)$.
- Intersection, general: $P(A \cap B) = P(A)P(B \mid A)$, so $P(B \mid A) = P(A \cap B)/P(A)$.
- Independent means $P(B \mid A) = P(B)$: knowing A changes nothing.

## Bayes theorem

$$P(A \mid B) = \frac{P(A)\,P(B \mid A)}{P(A)\,P(B \mid A) + P(A')\,P(B \mid A')}$$

Prior $P(A)$ -> evidence $B$ -> posterior $P(A \mid B)$. Counting version: restrict to outcomes matching B, take the fraction that are also A.

Anchors: rare disease (1/10,000, 99% test): posterior $\approx 0.0098$. Spam "lottery": $0.2 \to 14/24 \approx 0.583$. Naive Bayes adds words by multiplying per-word conditionals (independence assumption): "lottery"+"winning" $\to 0.913$.

## Birthday problem

$$P(\text{no match in } n) = \prod_{i=0}^{n-1} \frac{365-i}{365}, \qquad P(\text{match}) = 1 - \text{that}$$

$n = 23$: match 0.507. $n = 30$: 0.706. $n = 50$: 0.970.

## Random variables and PMF/PDF/CDF

| | discrete | continuous |
|---|---|---|
| values | list (countable) | interval |
| described by | PMF $p(x) = P(X=x)$ | PDF $f_X(x)$ (density, not probability) |
| total | $\sum_x p(x) = 1$ | area under curve $= 1$ |
| $P(X = x)$ | $p(x)$, can be $> 0$ | always $0$ |
| interval prob. | sum of $p(x)$ | area $= \int_a^b f_X$ |

CDF for both: $F_X(x) = P(X \le x)$, from 0 to 1, never decreases. $P(a < X \le b) = F_X(b) - F_X(a)$. Discrete CDF jumps by $p(x)$; continuous CDF is smooth.

## Distributions this week

| distribution | parameters | PMF / PDF | notes |
|---|---|---|---|
| Bernoulli$(p)$ | $p$ | $P(X{=}1)=p$, $P(X{=}0)=1-p$ | one trial |
| Binomial$(n,p)$ | $n$, $p$ | $\binom{n}{x} p^x (1-p)^{n-x}$ | successes in $n$ indep. trials; mean $np$ |
| Uniform$(a,b)$ | $a$, $b$ | $f(x) = 1/(b-a)$ on $[a,b]$ | CDF $F(x) = (x-a)/(b-a)$ |
| Normal $\mathcal{N}(\mu,\sigma^2)$ | $\mu$, $\sigma^2$ | $\frac{1}{\sigma\sqrt{2\pi}} e^{-(x-\mu)^2/(2\sigma^2)}$ | standardize $z = (x-\mu)/\sigma$ |
| Chi-squared $\chi^2_k$ | $k$ | (sum of $k$ squared std. normals) | mean $k$, right-skewed |

$\binom{n}{k} = \frac{n!}{k!(n-k)!}$, $\binom{n}{0} = 1$, $\binom{n}{k} = \binom{n}{n-k}$.

Normal areas: within $1\sigma$ 68.27%, $2\sigma$ 95.45%, $3\sigma$ 99.73%. $P(Z > 1.96) \approx 0.025$. Normal CDF has no elementary closed form — use software/tables.

## Sampling

Stack discrete probabilities on $[0,1]$, drop $u \sim \text{Uniform}(0,1)$, output the interval hit. Continuous: $x = F_X^{-1}(u)$ (inverse CDF method).

## NumPy / SciPy

```python
from math import comb
comb(5, 2)                      # 10
from scipy import stats
stats.binom.pmf(3, 5, 1/6)      # P(three 1s in 5 rolls) ~ 0.0322
stats.norm.cdf(1.96)            # ~ 0.975
stats.norm.ppf(0.975)           # ~ 1.96, inverse CDF
stats.chi2.cdf(1, df=1)         # ~ 0.6827
rng = np.random.default_rng(42) # fixed seed = reproducible
rng.binomial(10, 0.5, size=500) # 500 repeats of 10 tosses
```
