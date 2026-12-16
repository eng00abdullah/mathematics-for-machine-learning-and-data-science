# 16 - Bayes Theorem - The Naive Bayes Model

One word is a weak spam filter; real ones use many words. Problem: $P(\text{spam} \mid w_1, \dots, w_{100})$ by counting needs emails containing all 100 words — probably none exist in your data, so you get $0/0$.

The fix is the **naive assumption**: pretend the words appear independently of each other (given the class). It is false — "good" makes "morning" more likely — but it makes the math work and the results are often good. That is why it is called **Naive Bayes**:

$$P(w_1, w_2 \mid \text{spam}) \approx P(w_1 \mid \text{spam})\,P(w_2 \mid \text{spam})$$

Example: add the word "winning", in 15 of 20 spam and 8 of 80 ham emails, so $P(\text{winning} \mid \text{spam}) = 0.75$ and $P(\text{winning} \mid \text{ham}) = 0.1$. Email contains both "lottery" and "winning":

$$P(\text{spam} \mid \text{both}) = \frac{0.2 \times 0.7 \times 0.75}{0.2 \times 0.7 \times 0.75 + 0.8 \times 0.125 \times 0.1} \approx 0.913$$

Two spammy words push the probability from the 0.2 prior to 91.3%. With $n$ words the same pattern holds: prior times a product of per-word conditionals, for spam and for ham, then normalize.

The chart below shows the progression prior -> one word -> two words.

![](../Charts/chart-bayes-spam-naive.png)

> [!note] Transcript slip
> At one point the transcript describes the two-word counting version as dividing by "the total number of spam emails". The denominator should be the total number of emails (spam + ham) containing both words — same structure as the 14/24 calculation in lecture 14.

Practical note: with many words these products get extremely tiny, so real implementations add logarithms instead of multiplying probabilities — same trick as the log-loss lecture in the calculus course.
