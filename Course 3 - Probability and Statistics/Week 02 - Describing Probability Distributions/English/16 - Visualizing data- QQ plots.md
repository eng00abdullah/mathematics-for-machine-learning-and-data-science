# 16 - Visualizing data: QQ plots

Many models assume Gaussian data — linear and logistic regression in their classical form, Gaussian naive Bayes, various tests. A histogram can suggest normality, but a **QQ plot** (quantile-quantile plot) checks it much more sharply.

Construction:

1. Standardize the data (subtract the mean, divide by the standard deviation).
2. Sort it and take its quantiles.
3. Plot those sample quantiles (y-axis) against the same quantiles of the standard normal distribution (x-axis).

If the data really is normal, the points fall on a straight diagonal line. Systematic bending away from the line shows exactly how the data departs from normality — heavier tails, skew, and so on.

The lecture's two examples from the advertising data: the newspaper budget QQ plot bends away from the line at both ends with points crowded on the left, confirming the right skew we saw in its box plot. The sales column, whose histogram already looked bell-shaped, has its QQ points close to the line, supporting a Gaussian model.

The chart below reproduces the contrast on synthetic data: a normal sample hugging the line, and an exponential (strongly right-skewed) sample curving away — flat on the left because exponential data has a hard floor at 0, shooting up on the right because of its long tail.

![](../Charts/chart-qq-plots.png)

Reading guide: an S-shape means tails heavier or lighter than normal; a consistent curve (like the right panel) means skew. Small wiggles in the middle are normal sampling noise, especially with little data; judge the overall pattern, and weight the tails, since that is where normality assumptions usually break.
