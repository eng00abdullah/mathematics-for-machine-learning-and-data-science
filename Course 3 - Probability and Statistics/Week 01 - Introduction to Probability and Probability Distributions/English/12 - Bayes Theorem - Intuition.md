# 12 - Bayes Theorem - Intuition

A rare disease affects 1 in 10,000 people. A test is 99% accurate both ways: 99% of sick people test positive, and 99% of healthy people test negative (so 1% of healthy people get a false positive). You test positive. What is $P(\text{sick} \mid \text{positive})$?

Do not panic, count people. Take 1,000,000 people:

- Sick: 100. Of them, 99 test positive, 1 tests negative.
- Healthy: 999,900. Of them, 1% = 9,999 test positive (false positives), the rest test negative.

Now condition on testing positive — throw away everyone who tested negative. The positive group has $99 + 9{,}999 = 10{,}098$ people, and only 99 of them are actually sick:

$$P(\text{sick} \mid \text{positive}) = \frac{99}{99 + 9{,}999} = \frac{99}{10{,}098} \approx 0.0098$$

Under 1%, despite a "99% accurate" test. The reason: the disease is so rare that 1% of the huge healthy group (9,999 people) swamps 99% of the tiny sick group (99 people). Most positive results are false positives.

The chart below shows that imbalance, and how the probability moves from the prior (0.01%) to the posterior (about 0.98%) — up roughly 100x, but still small.

![](../Charts/chart-bayes-disease.png)

This counting argument *is* Bayes theorem; next video writes it as a formula. The habit to keep: when a condition is rare, always ask how big the false-positive group is compared with the true-positive group.
