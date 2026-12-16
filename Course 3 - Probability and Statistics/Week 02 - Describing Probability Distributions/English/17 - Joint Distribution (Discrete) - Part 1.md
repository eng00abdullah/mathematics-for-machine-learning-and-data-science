# 17 - Joint Distribution (Discrete) - Part 1

So far, one variable at a time. Now two: the age and height of 10 children. Ages: 3 children of 7, 2 of 8, 4 of 9, 1 of 10, so $P(\text{age}=9) = 0.4$. Heights (rounded to inches): $P(\text{height}=47) = 0.2$, and no child is 48 inches.

The new question combines them: what is the probability a child is 9 years old **and** 49 inches tall? Three of the ten children are, so the answer is $3/10$. With $X$ = age and $Y$ = height this is written

$$P(X = 9,\ Y = 49) = 0.3$$

a **joint probability**. The collection of these for every combination of values is the **joint distribution**; for discrete variables it is a table, the joint PMF $p_{XY}(x, y) = P(X=x, Y=y)$.

The counts from the lecture, divided by 10:

| Age \ Height | 45 | 46 | 47 | 48 | 49 | 50 |
|---|---|---|---|---|---|---|
| 7 | 0.1 | 0.2 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0.2 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0.3 | 0.1 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0.1 |

All entries sum to 1, as they must. Reading off answers: $P(X=8, Y=48) = 0$ (no such child), $P(X=7, Y=46) = 0.2$. The pattern in the table already shows the relationship: older children are taller, so the mass runs diagonally.

The chart below is this table as a heatmap, with the row and column sums (the marginals, video 20) drawn on the sides.

![](../Charts/chart-joint-marginals.png)

> Transcript slips: the notation is read out garbled ("p[x, y] 949", "call age, h"); it is $P(X=9, Y=49)$ with $X$ = age, $Y$ = height.
