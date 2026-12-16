# 11 - Conditional Probability - Part 2

Dependence is what happens when the split is *not* random. Same school, two rooms of 50, but room 1 shows the World Cup and room 2 shows an unrelated movie. Now soccer kids choose room 1, so "plays soccer" and "in room 1" are dependent — knowing the room tells you something about soccer.

Worked example with numbers: 100 kids, $P(\text{soccer}) = 0.4$. Among soccer kids, 80% wear running shoes: $P(\text{shoes} \mid \text{soccer}) = 0.8$. Among non-soccer kids, 50%: $P(\text{shoes} \mid \text{not soccer}) = 0.5$. Using $P(A \cap B) = P(A)P(B \mid A)$ on each branch of the tree:

| | shoes | no shoes |
|---|---|---|
| soccer (0.4) | $0.4 \times 0.8 = 0.32$ | $0.4 \times 0.2 = 0.08$ |
| not soccer (0.6) | $0.6 \times 0.5 = 0.30$ | $0.6 \times 0.5 = 0.30$ |

So 32 of 100 kids play soccer and wear shoes. The four branch probabilities sum to 1, as they must — they partition the whole sample space. This tree picture (split, then split again, multiply along branches) is the same one Bayes theorem uses next.

The right panel of the chart below shows the four branch probabilities.

![](../Charts/chart-conditional-probability.png)

Test for independence, restated: A and B are independent exactly when $P(B \mid A) = P(B)$. Here $P(\text{shoes} \mid \text{soccer}) = 0.8 \neq 0.5 = P(\text{shoes} \mid \text{not soccer})$, so dependent.

> [!note] Transcript slips
> The tree narration briefly says non-soccer kids wear shoes with probability 20% before correcting to 50% — 50/50 is the version consistent with the numbers. The closing recap about splitting lines crossing is also garbled/reversed in the transcript; use the $P(B \mid A) = P(B)$ test instead of the picture description.

The lecture ends by pointing to an ungraded lab: simulate the birthday problem in Python and compare simulation against the analytic answer.
