# 07 - Difference Between Confidence and Probability

Two statements that sound the same and are not:

- "This confidence interval contains the true parameter 95% of the time." — acceptable shorthand for the recipe's success rate.
- "There is a 95% probability that the parameter falls inside this interval." — wrong.

## Why the second one is wrong

$\mu$ is **fixed but unknown**. It has no probability distribution — it is not random, it is just a number you do not know. For the one interval you computed, $\mu$ is either inside it or outside it. Nothing is left to chance, so attaching a probability to it makes no sense.

The randomness lives in the sample. $\bar{x}$ has a sampling distribution, so the interval $\bar{x} \pm \text{MOE}$ is random *before* you draw the sample. "95% confident" is a statement about repeating the whole procedure: draw many samples, build an interval from each, and about 95% of those intervals contain $\mu$. The confidence level is the success rate of the construction method, not a probability about your one interval.

This is exactly the lost key from video 01: the key ($\mu$) never moves; your parking spot ($\bar{x}$) is the random part.

> Watch out: this is the single most common misreading of confidence intervals, and it shows up in papers and news reports constantly. If you want a genuine probability statement about $\mu$ itself, that is Bayesian credible intervals — a different construction with a prior on $\mu$, not covered here.

Next video: what changes when $\sigma$ is unknown, which is almost always.
