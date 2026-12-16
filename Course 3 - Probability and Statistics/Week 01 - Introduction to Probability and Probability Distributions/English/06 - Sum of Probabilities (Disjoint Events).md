# 06 - Sum of Probabilities (Disjoint Events)

Question: what is $P(A \text{ or } B)$? The symbol for "or" is the **union**, $A \cup B$. If the events are **disjoint** (mutually exclusive — they cannot happen together), you just add:

$$P(A \cup B) = P(A) + P(B) \qquad \text{(disjoint only)}$$

School example: kids may play only one sport. $P(\text{soccer}) = 0.3$, $P(\text{basketball}) = 0.4$, so

$$P(\text{soccer or basketball}) = 0.3 + 0.4 = 0.7$$

With 10 kids that is 3 + 4 = 7 kids, $7/10$. In the Venn diagram the two circles do not overlap, so the union is just both areas added.

Dice examples (counting the 36-pair grid):

- One die, even or 5: $3/6 + 1/6 = 4/6 = 2/3$. Even $\{2,4,6\}$ and $\{5\}$ are disjoint.
- Two dice, sum 7 or sum 10: sum 7 has 6 pairs, sum 10 has 3 pairs $(6,4),(5,5),(4,6)$, so $6/36 + 3/36 = 9/36 = 1/4$.
- Two dice, $|\text{difference}| = 2$ or $|\text{difference}| = 1$: 8 pairs and 10 pairs, so $8/36 + 10/36 = 18/36 = 1/2$.

The middle panel of the chart below is the disjoint school example; the right panel previews what changes when events overlap.

![](../Charts/chart-complement-sum-rules.png)

The catch is in the title: this only works when there is no overlap. Next video removes that assumption.
