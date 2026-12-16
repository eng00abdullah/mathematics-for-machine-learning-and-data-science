# 20 - Marginal and Conditional Distribution

Given a joint distribution, there are two standard ways to get back to one variable: **marginalize** (ignore the other variable) or **condition** (fix the other variable). This video does marginals; the next does conditionals.

## Marginal distribution

The marginal distribution of height is just the distribution of height, ignoring age. From the joint table you get it by summing over all ages — adding each column:

$$p_Y(y) = \sum_x p_{XY}(x, y)$$

For the children: heights 45 to 50 have marginal probabilities $0.1, 0.2, 0.2, 0, 0.3, 0.2$. For example $p_Y(50) = 0.1 + 0.1 = 0.2$ (one 9-year-old and one 10-year-old). Summing rows instead gives the marginal of age: $0.3, 0.2, 0.4, 0.1$ for ages 7, 8, 9, 10.

The name comes from writing these sums in the margins of the table. The chart from video 17 shows exactly this: heatmap in the middle, marginal bars on the top and right.

![](../Charts/chart-joint-marginals.png)

## Dice checks

Independent dice: summing the flat $1/36$ table over either variable gives $6 \cdot \frac{1}{36} = \frac16$ everywhere — the uniform PMF you started with. Marginalizing undoes the joint construction.

First die and sum: summing over the first die gives the sum's PMF, $1/36, 2/36, \ldots, 6/36, \ldots, 1/36$. For example $P(Y = 10) = 3/36 = 1/12$, from the pairs $(4,6), (5,5), (6,4)$.

For continuous variables the sum becomes an integral over the other variable: $f_X(x) = \int f_{XY}(x, y)\, dy$. In the phone-call example, the waiting-time marginal is what you get by collapsing the 2D density onto the time axis, and likewise for rating. Marginalizing reduces dimension: two variables in, one distribution out.

> Transcript slip: the age marginal is read out as "3/10, 2/10, 4/10 which is 3/10 plus 1/10" — the four values are $0.3, 0.2, 0.4, 0.1$ for ages 7, 8, 9, 10.
