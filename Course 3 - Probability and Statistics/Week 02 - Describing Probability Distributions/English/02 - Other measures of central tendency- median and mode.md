# 02 - Other measures of central tendency: median and mode

The mean is one measure of center, but not always a good one. This video adds the **median** and the **mode**.

## When the mean lies: Michael Jordan

In the 1980s the average starting salary of a geography graduate from the University of North Carolina was reportedly about \$250,000, against about \$22,000 for the rest of the US. The reason: Michael Jordan graduated from that program. One enormous salary dragged the average up for everybody, so the mean no longer described a typical student.

The fix is the median: sort everyone by salary and take the middle value (average of the two middle values if the count is even). Jordan then counts as just one person at the end of the list, and the median stays near what a typical graduate earns. Moral: when an outlier makes the average deceiving, look at the median.

## Mode

The **mode** is the most frequent value: the tallest bar in a discrete distribution, the highest point of the density in a continuous one. It need not be unique:

- A distribution with several equal peaks is **multimodal**.
- In a uniform distribution every value is a mode.

## The three together

| Distribution | Mean | Median | Mode |
|---|---|---|---|
| Binomial(5, 0.5), five fair coins | 2.5 | 2.5 | 2 and 3 |
| Binomial(5, 0.3) | 1.5 | 1 | 1 |
| Normal | center | center | center |

For Binomial(5, 0.3) the probabilities of 0 to 5 heads are 0.16807, 0.36015, 0.30870, 0.13230, 0.02835, 0.00243 (from `week02_code.py`). The tallest bar is at 1, half the probability is reached by 1, but the mean is pulled right to 1.5 by the tail. For a normal distribution the curve is symmetric and peaked at the center, so all three coincide.

The chart below shows the usual ordering on a right-skewed curve, and the Binomial(5, 0.3) bars with their three centers.

![](../Charts/chart-mean-median-mode.png)

Rule of thumb for a right-skewed distribution: mode < median < mean. The mean is pulled furthest toward the tail, the mode not at all.

> Small note on the Binomial(5, 0.5) median: the lecture says 2.5, treating it like a dataset with an even count. For a discrete distribution the median is not unique here — any point between 2 and 3 splits the probability in half, and some software (SciPy included) reports 2. Same idea, different convention.
