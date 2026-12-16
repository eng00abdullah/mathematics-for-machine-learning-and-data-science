# 23 - Probability Distributions (Continuous)

Discrete values form a list; continuous values fill an interval. Call-center wait time: 1 minute, 1.01, 2.43, $\pi$ minutes — uncountably many possibilities. That breaks the PMF approach: if every exact value had positive probability, infinitely many of them would sum to more than 1. So for a continuous variable,

$$P(X = \text{exactly } 1 \text{ minute}) = 0$$

and probabilities only make sense for intervals: $P(1 \le X \le 2)$, etc.

How the density curve arises: bin the waits into 1-minute windows $[0,1), [1,2), \dots, [4,5)$ — a discrete distribution over bins, bar heights summing to 1. Refine to 30-second bins, then 15-second bins: more bars, each smaller. In the limit the bars merge into a curve, and "sum of heights = 1" becomes "**area under the curve = 1**".

The left panel of the chart below shows that refinement (illustrative curve shape in the spirit of the lecture — its exact bar heights are screen-only, so do not quote them as lecture numbers).

![](../Charts/chart-continuous-pdf.png)

So: discrete = probabilities on points, summed; continuous = probability as area over intervals. Next video names the curve.
