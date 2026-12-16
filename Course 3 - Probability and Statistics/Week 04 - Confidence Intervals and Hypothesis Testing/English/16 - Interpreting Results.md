# 16 - Interpreting Results

The full procedure, then the two misreadings to avoid.

## The four steps

1. **State the hypotheses.** $H_0$ is the baseline (heights: $\mu = 66.7$); $H_1$ is what you hope to establish ($\mu > 66.7$).
2. **Design the test.** Choose the test statistic ($\bar{X}$) and the significance level $\alpha$ (usually 0.05) — the maximum Type I error probability you accept.
3. **Compute the observed statistic** from the sample ($\bar{x} = 68.442$).
4. **Decide.** If the p-value is below $\alpha$, reject $H_0$ and accept $H_1$; otherwise, do not reject $H_0$.

Remember the tension from the last videos: $\alpha$ should be small, but at fixed $n$, forcing $\alpha$ too small inflates the Type II probability $\beta$. Choosing $\alpha$ is choosing which error you fear more.

## Misreading 1: "p-value = probability H0 is true"

No. The p-value is computed *assuming* $H_0$ is true: it is the probability of a result at least as extreme as the one observed, under that assumption. A small p-value says $H_0$ is a poor model for the data — the data would be surprising if $H_0$ held. It does not assign a probability to $H_0$ itself. (Same fixed-parameter point as confidence intervals in video 07: $\mu$ is not random, so "probability that $H_0$ is true" is not a quantity this framework defines.)

> Precision note: the lecture phrases the p-value as "the probability of seeing the observed data by chance". Slightly loose — it is the probability of seeing data *at least as extreme* as observed, in the direction of $H_1$, assuming $H_0$. The "at least as extreme" part matters; the probability of the exact observed value is essentially zero for continuous data.

## Misreading 2: "not rejecting H0 means H0 is true"

Also no. Failing to reject means the evidence was not strong enough — nothing more. Back to the spam filter: no trigger phrases does not prove an email is ham; it just fails to prove it is spam. Absence of evidence is not evidence of absence, especially with a small sample and low power: the height test at $\mu = 68$ had power only about 0.39, so "do not reject" there would be wrong most of the time.

The honest conclusions are only ever: "reject $H_0$ in favour of $H_1$" or "not enough evidence to reject $H_0$".

Next video: the t-distribution again, now inside hypothesis testing.
