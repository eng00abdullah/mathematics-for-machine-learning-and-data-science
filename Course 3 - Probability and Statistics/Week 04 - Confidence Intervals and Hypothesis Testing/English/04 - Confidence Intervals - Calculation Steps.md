# 04 - Confidence Intervals - Calculation Steps

The recipe from the last video, as a checklist:

1. Compute the sample mean $\bar{x}$.
2. Choose the confidence level $1 - \alpha$ (95% unless there is a reason otherwise).
3. Find the critical value $z_{1-\alpha/2}$ for that level (1.96 for 95%).
4. Compute the standard error, $\sigma/\sqrt{n}$ — the standard deviation of the sampling distribution of $\bar{X}$.
5. Margin of error $=$ critical value $\times$ standard error.
6. Interval $= \bar{x} \pm$ margin of error.

In one line:

$$\bar{x} \pm z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}}$$

## Assumptions

Two conditions make this valid:

- The sample is **random** (and the observations independent). No formula fixes a biased sample.
- Either $n$ is large enough for the central limit theorem to make $\bar{X}$ approximately normal, or the population itself is approximately normal. The lecture uses "bigger than 30" as the rule of thumb for "large enough", even though its own illustrations use smaller samples for clarity.

> Note: $n > 30$ is a rule of thumb, not a law. How large is large enough depends on how skewed the population is; for a very skewed distribution even 30 may not be enough, and for a near-normal one much less is fine.

This version also still assumes $\sigma$ is known. That assumption gets dropped in video 08.

Next video: a full numerical example.
