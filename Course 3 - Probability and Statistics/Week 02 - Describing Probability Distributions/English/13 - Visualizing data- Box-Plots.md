# 13 - Visualizing data: Box-Plots

A **box plot** (box-and-whiskers plot) displays five numbers: minimum, $Q_1$, median, $Q_3$, maximum. Using the 12 newspaper budgets from the last video:

- $Q_1 = (18.3 + 18.4)/2 = 18.35$
- Median $Q_2 = (25.9 + 29.7)/2 = 27.8$
- $Q_3 = (51.2 + 54.7)/2 = 52.95$
- Minimum 8.7, maximum 75

The **interquartile range** is $\mathrm{IQR} = Q_3 - Q_1 = 52.95 - 18.35 = 34.6$, the span of the middle 50% of the data.

Construction: the box runs from $Q_1$ to $Q_3$ with a line at the median. Whiskers extend to $Q_1 - 1.5\,\mathrm{IQR}$ and $Q_3 + 1.5\,\mathrm{IQR}$, but never past the actual minimum and maximum. Here the fences are $18.35 - 51.9 = -33.55$ and $52.95 + 51.9 = 104.85$, both beyond the data, so the whiskers end at 8.7 and 75 and there are no outliers. Points beyond the fences, when they exist, are plotted individually and called **outliers**.

The chart below draws this box plot with each part labelled.

![](../Charts/chart-box-plot.png)

Reading it: the median (27.8) is much closer to $Q_1$ than to $Q_3$ — $Q_2 - Q_1 = 9.45$ against $Q_3 - Q_2 = 25.15$ — so the data is right-skewed, with a long upper half. Box length and whisker length show the dispersion at a glance.

With the full newspaper dataset (minimum 0.3, maximum 114), the upper whisker ends at 93.626 and two points fall outside it as outliers; the full-data quartiles themselves are screen-only.

> Transcript slip: the upper whisker end 93.626 is described as "1.5 times the IQR" — it is $Q_3 + 1.5\,\mathrm{IQR}$, the upper fence.
