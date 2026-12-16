# 13 - Bayes Theorem - Mathematical Formula

Same disease example, now as algebra. Let $A$ = sick, $B$ = tested positive. We want $P(A \mid B)$, and we know $P(A) = 0.0001$, $P(A') = 0.9999$, $P(B \mid A) = 0.99$, $P(B \mid A') = 0.01$.

Start from the definition $P(A \mid B) = P(A \cap B)/P(B)$, then expand both parts with the product rule. The numerator is $P(A \cap B) = P(A)P(B \mid A)$. The denominator splits into the two disjoint ways to test positive (sick and caught, or healthy and false alarm):

$$P(B) = P(A)P(B \mid A) + P(A')P(B \mid A')$$

Putting it together gives **Bayes theorem**:

$$P(A \mid B) = \frac{P(A)\,P(B \mid A)}{P(A)\,P(B \mid A) + P(A')\,P(B \mid A')}$$

Plug in the numbers:

$$P(\text{sick} \mid \text{positive}) = \frac{0.0001 \times 0.99}{0.0001 \times 0.99 + 0.9999 \times 0.01} \approx 0.0098$$

Same answer as counting 99 out of 10,098 people — the formula is just the counting argument with the population size cancelled out. Read it as: (prior) x (how well B fits A), normalized by all the ways B could happen.

The chart below is the same picture as last video: true vs false positives, prior vs posterior.

![](../Charts/chart-bayes-disease.png)

The lecture ends by pointing to a Monty Hall lab — another conditional probability problem where simulation and analysis can be compared.
