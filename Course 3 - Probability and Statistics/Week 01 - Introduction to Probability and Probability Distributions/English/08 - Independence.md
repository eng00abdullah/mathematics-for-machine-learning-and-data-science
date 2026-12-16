# 08 - Independence

Two events are **independent** when one happening does not change the probability of the other. Coin tosses are independent; chess moves are not (move 11 depends on move 10). Assuming independence is what makes many ML calculations tractable.

School example: 100 kids, 40% play soccer, split *randomly* into room 1 (30 kids) and room 2 (70 kids). Random split means room and soccer are independent, so room 1 should also be about 40% soccer: $0.4 \times 30 = 12$ kids expected. As probabilities, $P(S) = 0.4$ and $P(R_1) = 0.3$, and

$$P(A \cap B) = P(A)\,P(B) \qquad \text{(independent only)}$$

$$P(\text{soccer and room 1}) = 0.4 \times 0.3 = 0.12$$

That is the **product rule**: "and" for independent events means multiply. It extends to many events:

- 5 heads in a row: $(1/2)^5 = 1/32 = 0.03125$.
- $(6,6)$ with two dice: $(1/6)(1/6) = 1/36$ — same answer as counting, much less work.
- 10 sixes with 10 dice: $(1/6)^{10} \approx 1.7 \times 10^{-8}$. Tiny, but not zero.

The chart below shows the $0.4 \times 0.3$ rectangle (area = probability) and how streak probabilities decay.

![](../Charts/chart-independence-product.png)

Warning to keep: the product rule in this simple form needs independence. Lecture 10 gives the general version that works always.
