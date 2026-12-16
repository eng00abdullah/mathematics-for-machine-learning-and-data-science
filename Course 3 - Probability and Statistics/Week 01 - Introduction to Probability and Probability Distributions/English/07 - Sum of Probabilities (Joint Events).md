# 07 - Sum of Probabilities (Joint Events)

If events can happen together, plain addition double-counts the overlap. Rain 80% and wind 70% cannot give "rain or wind" = 150%.

School again, but now kids can play both sports: 6 play soccer, 5 play basketball, 3 play both, out of 10. Counting kids who play at least one sport: $6 + 5 - 3 = 8$, because the 3 who play both were counted twice. With probabilities, $P(S) = 0.6$, $P(B) = 0.5$, $P(S \cap B) = 0.3$ (the **intersection**, "and"):

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

$$P(S \cup B) = 0.6 + 0.5 - 0.3 = 0.8$$

This is the **inclusion-exclusion principle**. Note you cannot solve it from $P(S)$ and $P(B)$ alone — you also need the overlap $P(S \cap B)$. The disjoint rule from last video is just the special case $P(A \cap B) = 0$.

Dice example: sum 7 or $|\text{difference}| = 1$. Sum 7: 6 pairs. Difference 1: 10 pairs. Both at once: $(4,3)$ and $(3,4)$, 2 pairs. So

$$P = \frac{6}{36} + \frac{10}{36} - \frac{2}{36} = \frac{14}{36} = \frac{7}{18} \approx 0.389$$

The right panel of the chart below shows the joint school split: soccer only 0.3, both 0.3, basketball only 0.2, neither 0.2.

![](../Charts/chart-complement-sum-rules.png)
