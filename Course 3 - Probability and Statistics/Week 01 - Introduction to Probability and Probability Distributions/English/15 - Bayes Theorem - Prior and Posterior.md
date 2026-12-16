# 15 - Bayes Theorem - Prior and Posterior

Vocabulary for what we have been doing:

- **Prior** $P(A)$: probability before seeing the evidence. Spam: 0.2. Sick: 0.0001. Sum of two dice is 10: $3/36$. Both coins heads: $1/4$.
- **Evidence / event** $E$: the new information. The email contains "lottery"; the test is positive; the first die is 6; the first coin is heads.
- **Posterior** $P(A \mid E)$: updated probability after conditioning on the evidence. Spam given "lottery": 0.583. Sick given positive: 0.0098. Sum 10 given first die 6: $1/6$. HH given first coin H: $1/2$.

$$ \text{prior } P(A) \;\xrightarrow{\text{evidence } E}\; \text{posterior } P(A \mid E) $$

The posterior is a better estimate than the prior because it uses more information — you are computing the fraction inside the smaller group that matches the evidence, instead of inside everybody.

The chart below shows the spam example moving from prior to posterior as words are added as evidence.

![](../Charts/chart-bayes-spam-naive.png)

One caution the examples make clear: a posterior can move a lot in relative terms and still be small (0.01% to 0.98% for the disease), or move from 0.2 to 0.583 and still not be a certainty. "More likely than before" is not "likely".
