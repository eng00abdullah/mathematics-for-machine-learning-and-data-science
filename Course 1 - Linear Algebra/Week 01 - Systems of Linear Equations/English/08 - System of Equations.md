# 08 - System of Equations

Now the sentences carry numbers. "The price of an apple and a banana is \$10" becomes, with $a$ = apple price and $b$ = banana price:

$$a + b = 10$$

(The prices are made up with nice whole numbers, so don't worry about the \$10 apple and banana.)

The setting for all the examples: a strange store where items have no price tags, and you only learn the total at the register. From totals of different combinations, deduce the individual prices. Three outcomes are possible: you figure the prices out, there is not enough information, or the information contains a mistake.

## A complete system: unique solution

- Day 1: an apple and a banana cost \$10.
- Day 2: an apple and two bananas cost \$12.

$$
\begin{cases}
a + b = 10 \\
a + 2b = 12
\end{cases}
$$

Day 2 has one extra banana and costs \$2 more, so the banana costs \$2. Then from day 1, the apple costs $10 - 2 = 8$. Solution: $a = 8$, $b = 2$, and it is the only one. Each equation brought a different piece of information, so the system is complete and **non-singular**.

## Three equations, three unknowns

- Day 1: apple + banana + cherry = \$10
- Day 2: apple + 2 bananas + cherry = \$15
- Day 3: apple + banana + 2 cherries = \$12

$$
\begin{cases}
a + b + c = 10 \\
a + 2b + c = 15 \\
a + b + 2c = 12
\end{cases}
$$

Day 2 vs day 1: one extra banana, \$5 extra, so $b = 5$. Day 3 vs day 1: one extra cherry, \$2 extra, so $c = 2$. Then day 1 gives $a = 10 - 5 - 2 = 3$. Solution: $a = 3$, $b = 5$, $c = 2$.

## A redundant system: infinitely many solutions

- Day 1: $a + b = 10$
- Day 2: $2a + 2b = 20$

The second equation is the first one in disguise: double "apple + banana = 10" and you get "2 apples + 2 bananas = 20". Same information twice, like "the dog is black" said twice. There is not enough information to pin down the prices, and the system has **infinitely many solutions** — any two numbers adding to 10 work: $(8, 2)$, $(5, 5)$, $(8.3, 1.7)$, even $(0, 10)$. The system is redundant and **singular**.

## A contradictory system: no solution

- Day 1: $a + b = 10$
- Day 2: $2a + 2b = 24$

If $a + b = 10$ then $2a + 2b$ must be 20, not 24. Assuming no bulk fees or discounts, one of the totals is a register mistake. The equations contradict each other, like "the dog is black" vs "the dog is white". **No solution.** The system is contradictory and **singular**.

## Recap

| System | Equations | Solutions | Type |
|---|---|---|---|
| 1 | $a + b = 10$, $a + 2b = 12$ | one: $(8, 2)$ | complete, non-singular |
| 2 | $a + b = 10$, $2a + 2b = 20$ | infinitely many | redundant, singular |
| 3 | $a + b = 10$, $2a + 2b = 24$ | none | contradictory, singular |

Same terminology as systems of sentences, exactly as promised.

## Three more systems (3 unknowns)

The lecture then does three $3 \times 3$ systems. The transcript gives the reasoning rather than reading out every equation; the systems below are reconstructed from that reasoning.

**System 2 — infinitely many solutions.** Equations: $a + b + c = 10$, $a + b + 2c = 15$, $a + b + 3c = 20$. From the first two, the extra cherry costs the extra \$5, so $c = 5$. But going from equation 2 to 3 again adds a cherry and \$5 — nothing new. With $c = 5$, the first equation becomes $a + b = 5$, and any triple with $c = 5$ and $a + b = 5$ works.

**System 3 — no solution.** Equations: $a + b + c = 10$, $a + b + 2c = 15$, $a + b + 3c = 18$. The first two give $c = 5$; the last two give $c = 3$ (extra cherry, extra \$3). Contradiction, so no solution.

**System 4 — infinitely many solutions.** Equations: $a + b + c = 10$, $2a + 2b + 2c = 20$, $3a + 3b + 3c = 30$. The second equation is twice the first, the third is three times the first. Only one equation really matters, and any three numbers adding to 10 work, e.g. $(0, 0, 10)$, $(7, 1, 2)$, $(1, 9, 0)$.

## What "linear" means

A linear equation looks like $a + b = 10$, $2a + 3b = 15$, or $3.4a - 48.99b + 2c = 122.5$. The rules:

- variables may only be multiplied by numbers (scalars),
- terms are added or subtracted,
- one constant term by itself is allowed,
- as many variables as you want.

So the general shape is

$$c_1 x_1 + c_2 x_2 + \dots + c_n x_n = d$$

Non-linear equations break these rules: squares ($a^2$, $b^2$), trig functions ($\sin$, $\cos$, $\tan$), powers ($b^5$, $2^a$), products of variables ($ab^2$), divisions ($b/a$, $3/b$), logarithms, and so on.

Linear algebra is the study of linear equations. They are much simpler than non-linear ones, which is exactly why so much can be done with them.
