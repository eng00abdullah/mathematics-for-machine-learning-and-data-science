# 20 - Week 3 - Conclusion

Week 3 in one pass:

- **Population vs sample**: you almost never see the whole population; your dataset is a sample, so it must be random, i.i.d., and representative.
- **Sample statistics**: $\bar{x}$ estimates $\mu$, $\hat{p}$ estimates $P$, and $s^2$ with $n-1$ in the denominator estimates $\sigma^2$ without bias.
- **Law of large numbers**: $\bar{x} \to \mu$ as $n$ grows.
- **Central limit theorem**: averages become Gaussian with mean $\mu$ and variance $\sigma^2/n$, whatever the original distribution — the fact Week 4 builds confidence intervals on.
- **MLE**: pick the parameter making the data most probable. Bernoulli gives $\hat{p} = k/n$, Gaussian gives $\hat{\mu} = \bar{x}$ and $\hat{\sigma}^2$ with $1/n$, linear regression gives least squares.
- **MAP**: MLE plus a prior. Flat prior reproduces MLE; informative priors pull the estimate, and the pull fades as data accumulates.
- **Regularization = MAP** with a Gaussian prior on coefficients: squared loss plus L2 penalty.

`week03_code.py` in this folder verifies all of it numerically: the $n-1$ bias fix by enumeration, LLN and CLT simulations, Bernoulli and Gaussian MLE, MLE = least squares, the Bayesian coin updates, and MAP = ridge.
