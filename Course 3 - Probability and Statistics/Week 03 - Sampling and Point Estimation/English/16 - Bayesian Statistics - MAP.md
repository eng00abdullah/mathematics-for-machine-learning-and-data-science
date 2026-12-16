# 16 - Bayesian Statistics - MAP

Three Bayesians, same coin, three priors on $\theta = P(\text{heads})$:

1. **Conservative**: narrow curve peaked at 0.5 — strongly convinced the coin is fair.
2. **Mild**: also peaked at 0.5 but spread out — fair, probably, but bias is possible.
3. **Non-informative**: flat, every value of $\theta$ weighted equally — assumes nothing.

After 1 head, the conservative barely moves, the mild one shifts slightly, the flat one changes a lot (its belief now rises linearly with $\theta$). After 8 heads and 2 tails:

- Conservative: still essentially at 0.5. MAP estimate $\hat{\theta} = 0.501$.
- Mild: curve narrower, peak moved up. MAP estimate $\hat{\theta} = 0.607$.
- Flat: now fairly sure $\theta$ is near 0.8. MAP estimate $\hat{\theta} = 0.8$.

Same data, three different conclusions — because the starting beliefs differed. The belief curve after seeing data is the **posterior** (prior = before, posterior = after). It says more than any single number: it shows how strongly each value of $\theta$ is believed.

## MAP: one number from the posterior

When you do need a single estimate, a common choice is the peak of the posterior — its mode:

$$\hat{\theta}_{\text{MAP}} = \arg\max_\theta \; P(\theta \mid \text{data})$$

MAP = **maximum a posteriori**. Note the flat-prior case: MAP $= 0.8$, exactly the frequentist MLE. That is general: **MAP with a non-informative (flat) prior = MLE**, because a constant prior does not change where the maximum sits. If you bring no beliefs, Bayesian machinery just reproduces the frequentist answer.

Illustrative version of the three Bayesians with Beta priors (strong Beta(50,50), mild Beta(10,10), flat Beta(1,1); dashed = prior, solid = posterior after 8H/2T). The mild one's MAP, 0.607, matches the lecture exactly:

![](../Charts/chart-map-priors.png)

> [!note] Screen-only priors
> The exact prior curves were only shown on screen. The lecture's MAP values are 0.501 / 0.607 / 0.8; the chart uses my own Beta priors to reproduce the same behavior, so its strong-prior MAP (0.528) is illustrative, not the lecture's 0.501. Also, the transcript says the mild posterior "peaks around 0.65" but then gives its MAP as 0.607 — the 0.607 is the consistent number (it is exactly the mode of Beta(18,12)).
