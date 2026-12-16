# 04 - What is Probability - Dice Example

Same idea as last video, with a fair six-sided die. Six equally likely outcomes, one of them favorable:

$$P(6) = \frac{1}{6} \approx 0.167$$

Two dice: for each of the 6 results of the first die there are 6 results of the second, so the sample space has $6 \times 6 = 36$ pairs $(1,1), (1,2), \dots, (6,6)$. Only one pair is $(6,6)$:

$$P(6,6) = \frac{1}{36} \approx 0.0278$$

The 36-pair grid is worth remembering — half the examples this week (sums, differences, conditioning on the first die) are just counting cells in that grid. For example, the sums are not equally likely: sum 7 has 6 pairs, sum 2 and sum 12 have 1 each. That triangular shape is the right panel of the chart below.

![](../Charts/chart-probability-basics.png)

The lecture ends by pointing at an interactive tool: flip/roll repeatedly and watch the observed frequency approach the theoretical probability as the number of trials grows. That gap between frequency and probability is exactly what sampling (lecture 29) and statistics later in the course are about.
