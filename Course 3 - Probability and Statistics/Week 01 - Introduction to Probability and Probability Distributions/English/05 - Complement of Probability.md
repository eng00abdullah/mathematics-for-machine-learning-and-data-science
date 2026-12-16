# 05 - Complement of Probability

The **complement** of an event $A$, written $A'$, is "A does not happen". If $A$ happens 75% of the time, $A'$ happens 25% of the time. In general:

$$P(A') = 1 - P(A)$$

Examples from before, done the fast way:

- Soccer: $P(\text{not soccer}) = 1 - 0.3 = 0.7$ (also $7/10$ by counting).
- Three coins: $P(\text{not } HHH) = 1 - 1/8 = 7/8 = 0.875$.
- One die: $P(\text{not } 6) = 1 - 1/6 = 5/6 \approx 0.833$.

In the Venn diagram, $A$ is the circle and $A'$ is everything in the rectangle outside the circle. The two always add to 1 because every outcome is either in $A$ or not — no overlap, nothing left out.

The chart below shows the complement bars, plus the disjoint/joint union pictures from the next two videos.

![](../Charts/chart-complement-sum-rules.png)

Why care: sometimes "not A" is much easier to compute than A itself. The birthday problem (lecture 09) is solved exactly this way — compute the probability of *no* shared birthday, then subtract from 1.

> [!note] Transcript slip
> The transcript says "the probability that none of the coins land in heads" for $P(\text{not } HHH)$. That is a different event. "Not HHH" means *not all three* are heads — HTT, HHT, TTT etc. all count, which is why it is $7/8$, not $1/8$.
