# 14 - Bayes Theorem - Spam example

Bayes theorem as a spam filter. Dataset: 100 emails, 20 spam, 80 ham (not spam). Feature: the word "lottery" appears in 14 of the 20 spam emails and 10 of the 80 ham emails. An email contains "lottery" — what is $P(\text{spam} \mid \text{lottery})$?

Counting way: ignore emails without the word. 24 emails contain "lottery", 14 of them spam:

$$P(\text{spam} \mid \text{lottery}) = \frac{14}{24} = \frac{7}{12} \approx 0.583$$

Formula way: $P(\text{spam}) = 0.2$, $P(\text{ham}) = 0.8$, $P(\text{lottery} \mid \text{spam}) = 14/20 = 0.7$, $P(\text{lottery} \mid \text{ham}) = 10/80 = 0.125$.

$$P(\text{spam} \mid \text{lottery}) = \frac{0.2 \times 0.7}{0.2 \times 0.7 + 0.8 \times 0.125} = \frac{0.14}{0.24} \approx 0.583$$

Same number, as it must be. The mental model the lecture pushes: Bayes theorem = delete everything that does not match the condition, then compute the fraction inside what is left.

The chart below tracks this probability as evidence is added: prior 0.2, after "lottery" 0.583, after a second word (lecture 16) 0.913.

![](../Charts/chart-bayes-spam-naive.png)

Note the ingredients are all estimated from data: the prior from the overall spam rate, the conditionals from word frequencies inside each class. That is exactly how a real Naive Bayes spam filter is trained.
