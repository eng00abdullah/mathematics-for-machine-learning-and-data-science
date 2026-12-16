# 14 - Critical Values

The p-value method decides after seeing the data. The **critical value** method fixes the bar beforehand: the most extreme value that still just barely rejects, i.e. the observed statistic whose p-value is exactly $\alpha$. It is written $k_\alpha$ to emphasise that it depends on the chosen $\alpha$.

Any observed statistic more extreme than $k_\alpha$ automatically has $p \le \alpha$. So the decision rule is a simple comparison, and it can be written down before collecting any data — you only need the design: $n$, $\sigma$, $\alpha$, and the shape of the test.

## Height example

Right-tailed test, $H_0: \mu = 66.7$, $\sigma = 3$, $n = 10$, so $\bar{X} \sim N(66.7,\ 3^2/10)$ under $H_0$.

- At $\alpha = 0.05$: $k_{0.05}$ leaves 5% of the curve to its right — the 0.95 quantile — which is $68.26$. Rule: reject $H_0$ if $\bar{x} > 68.26$. Observed $\bar{x} = 68.442 > 68.26$, so reject. Same conclusion as the p-value method, as it must be.
- At $\alpha = 0.01$: the bar rises to $k_{0.01} = 68.91$. Now $68.442 < 68.91$, so do not reject. Demanding stronger evidence (smaller $\alpha$) means the same data no longer clears the bar.

The chart below shows both bars against the distribution of $\bar{X}$ under $H_0$, with the observed value marked: it clears the $\alpha = 0.05$ bar but not the $\alpha = 0.01$ one.

![](../Charts/chart-critical-values.png)

## Critical values for each shape

- **Right-tailed**: $k_\alpha$ = the $(1-\alpha)$ quantile under $H_0$; reject if observed statistic $> k_\alpha$.
- **Left-tailed**: $k_\alpha$ = the $\alpha$ quantile; reject if observed statistic $< k_\alpha$.
- **Two-tailed**: two critical values, the $\alpha/2$ and $1-\alpha/2$ quantiles, splitting $\alpha$ between the tails; reject if the observed statistic falls outside them.

The two methods always agree — they are the same test read from opposite ends. The critical-value view has one extra advantage: because the decision rule is fixed in advance and does not depend on the observed data, you can compute Type II error probabilities with it. That is the next video.
