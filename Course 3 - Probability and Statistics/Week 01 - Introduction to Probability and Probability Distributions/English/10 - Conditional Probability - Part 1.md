# 10 - Conditional Probability - Part 1

**Conditional probability** is the probability of an event *given* that another event already happened, written with a vertical bar: $P(B \mid A)$ reads "probability of B given A". The condition shrinks the sample space to only the outcomes where A happened.

Coins: $P(HH) = 1/4$. But if I tell you the first coin is heads, only HH and HT remain, so

$$P(HH \mid \text{first is H}) = \frac{1}{2}, \qquad P(HH \mid \text{first is T}) = 0$$

Dice: $P(\text{sum} = 10) = 3/36 = 1/12 \approx 0.083$. Given the first die is 6, you live in one row of the 36-grid with 6 cells, one of which $(6,4)$ sums to 10:

$$P(\text{sum} = 10 \mid \text{first} = 6) = \frac{1}{6} \approx 0.167, \qquad P(\text{sum} = 10 \mid \text{first} = 1) = 0$$

The general **product rule**, which works whether or not events are independent:

$$P(A \cap B) = P(A)\,P(B \mid A)$$

Check: $P(\text{first} = 6 \text{ and sum} = 10) = \frac{6}{36}\cdot\frac{1}{6} = \frac{1}{36}$, which matches counting the single pair $(6,4)$. If A and B are independent, $P(B \mid A) = P(B)$ and this collapses to the simple product rule from lecture 08. Rearranged, it also gives the definition $P(B \mid A) = P(A \cap B)/P(A)$.

The left panel of the chart below shows how conditioning moves these probabilities up or down to zero.

![](../Charts/chart-conditional-probability.png)
