# 18 - Bayesian Statistics - Full Worked Example

Full continuous version. Unknown $\theta = P(\text{heads})$, data = 10 flips: 8 heads then 2 tails. Each flip is Bernoulli($\theta$), independent, so

$$P(\text{data} \mid \theta) = \theta^8 (1-\theta)^2$$

Start with no beliefs: uniform prior, $P(\theta) = 1$ on $[0,1]$. Bayes:

$$P(\theta \mid \text{data}) = \frac{\theta^8 (1-\theta)^2 \cdot 1}{P(\text{data})} \;\propto\; \theta^8 (1-\theta)^2$$

This posterior is a **Beta distribution**, Beta(9,3) — the normalizing constant is $8!\,2!/11!$, but for finding the peak we can ignore it, since constants do not move the maximum. The belief went from a flat line to a curve that says $\theta < 0.5$ is very unlikely and peaks at the MAP estimate

$$\hat{\theta}_{\text{MAP}} = \arg\max_\theta \; \theta^8(1-\theta)^2 = 0.8$$

Same as MLE, as expected with a flat prior.

## Update again: posterior becomes prior

Flip 10 more times: 6 heads, 4 tails. Use Beta(9,3) as the new prior, multiply by the new likelihood $\theta^6(1-\theta)^4$:

$$P(\theta \mid \text{all data}) \;\propto\; \theta^{14} (1-\theta)^6 \qquad \text{Beta}(15,7), \quad \hat{\theta}_{\text{MAP}} = 0.7$$

Two things to notice:

1. The prior now mattered. Looking only at the second batch, a frequentist says $\hat{\theta} = 0.6$; the Bayesian, carrying the first batch in the prior, says 0.7.
2. But over all 20 flips there were 14 heads, so a frequentist with all the data also says $14/20 = 0.7$. Updating in chunks or all at once gives the same posterior.

The three belief curves:

![](../Charts/chart-prior-posterior-updating.png)

## Takeaways

- Bayesian updating = prior times likelihood, renormalized; yesterday's posterior is today's prior.
- Flat prior: MAP = MLE.
- As data accumulates, MLE and MAP converge — data waters down the prior.
- Bayesian methods shine with little data or strong prior knowledge; with lots of data, frequentist is fine.
- Danger: a wrong prior with little data gives wrong conclusions, confidently.
