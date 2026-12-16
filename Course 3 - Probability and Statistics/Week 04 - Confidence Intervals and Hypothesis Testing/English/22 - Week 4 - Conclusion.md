# 22 - Week 4 - Conclusion

End of the probability and statistics course, and of the whole specialization.

This week: a sample mean is an estimate with uncertainty, so report an interval — $\bar{x} \pm z_{1-\alpha/2}\,\sigma/\sqrt{n}$ when $\sigma$ is known, swapping in $s$ and a t critical value when it is not, and $\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$ for proportions. Confidence is a property of the recipe, not a probability about $\mu$. Then hypothesis testing: state $H_0$ and $H_1$, pick $\alpha$, and decide by p-value or critical value, keeping Type I and Type II errors and power in view, and never reading "do not reject" as "proved". One-sample, two-sample and paired t-tests cover the common comparisons, and A/B testing is where they earn their keep in ML work.

`week04_code.py` in this folder reproduces every number: the Statistopia interval and sample-size calculation, a coverage simulation, proportion interval, the height z- and t-tests, power, Welch two-sample and paired tests, and both A/B examples, using NumPy and SciPy.
