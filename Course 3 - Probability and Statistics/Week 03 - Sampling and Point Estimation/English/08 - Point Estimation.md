# 08 - Point Estimation

Short roadmap video for the second half of the week. **Estimation** is using a sample to say something about the population, and it comes in flavors. This week is about **point estimation**: produce one single number as your best guess for a parameter — $\bar{x}$ for $\mu$, $\hat{p}$ for $P$, $s^2$ for $\sigma^2$ were already examples.

Two methods coming up:

1. **Maximum likelihood estimation (MLE)** — the most common point estimator, and the workhorse for training ML models. Pick the parameter value that makes the observed data most probable.
2. **Maximum a posteriori estimation (MAP)** — the Bayesian version: same idea, but you also multiply in a prior belief about the parameter (Bayes' theorem).

And the punchline the lesson builds toward: MAP can be read as **MLE with regularization**, and regularization is the standard ML defense against overfitting. So the statistics and the ML practice turn out to be the same thing viewed from two sides.
