# 12 - Quantiles and Box-Plots

Numerical summaries done; now visualization. The tool for this and the next video is the **quantile**.

Take 12 samples of the newspaper ad budget from the advertising dataset (the 12 raw values are only shown on screen; the lecture reads out the summary numbers). Sort them. The median splits them 6 and 6, and as the average of the two middle values it is 27.8. The median is also called the **50% quantile** or second quartile.

The point that leaves a quarter of the data to its left is 18.35: the **25% quantile**, first quartile, $Q_1$. In general:

> The $k\%$ quantile $q_{k/100}$ is the value that leaves $k\%$ of the data to its left and $(100-k)\%$ to its right.

The three standard ones:

| Quantile | Name | Notation |
|---|---|---|
| 25% | first quartile | $Q_1 = q_{0.25}$ |
| 50% | median, second quartile | $Q_2 = q_{0.50}$ |
| 75% | third quartile | $Q_3 = q_{0.75}$ |

For a distribution with a PDF, the definition becomes an area statement: $q_{0.2}$, the 20% quantile, is the value with 20% of the area under the curve to its left, i.e. $P(X \le q_{0.2}) = 0.2$. Quantiles are the inverse question of the CDF: the CDF asks "what probability is below $x$?", the quantile asks "which $x$ has probability $p$ below it?".

A reference worth remembering: the quartiles of the standard normal are about $-0.6745$, $0$, $0.6745$ (from the code). So for normal data, the middle half sits within roughly $\pm 0.67\sigma$ of the mean.

Quantiles are robust in the same way the median is: they depend on positions in the sorted data, not on how extreme the extremes are. That is why the box plot in the next video, built entirely from quantiles, is such a good first look at a dataset.
