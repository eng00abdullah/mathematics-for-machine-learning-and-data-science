# 09 - Birthday problem

With 30 people in a room, is it more likely that two share a birthday, or that all 30 birthdays are different? (365 days, ignore Feb 29.) Intuition says "all different". Intuition is wrong: a shared birthday has probability about 70%.

Trick: compute the complement, $P(\text{no shared birthday})$, person by person. Person 1 can be any day: $365/365$. Person 2 must avoid 1 day: $364/365$. Person 3 must avoid 2 days: $363/365$. Keep multiplying:

$$P(\text{no match among } n) = \frac{365}{365}\cdot\frac{364}{365}\cdot\frac{363}{365}\cdots\frac{365-n+1}{365}$$

$$P(\text{at least one match}) = 1 - P(\text{no match})$$

Verified values (`week01_code.py`):

| $n$ | $P(\text{no match})$ | $P(\text{at least one match})$ |
|---|---|---|
| 9 | 0.905 | 0.095 |
| 20 | 0.589 | 0.411 |
| 23 | 0.493 | 0.507 |
| 30 | 0.294 | 0.706 |
| 50 | 0.030 | 0.970 |

So at **23 people** a match is already more likely than not, and at 366 people it is guaranteed. A simulation of 20,000 groups of 23 (seed 7) gives match frequency 0.5071, matching the exact 0.5073.

The chart below plots both probabilities against group size.

![](../Charts/chart-birthday-problem.png)

Why it feels wrong: you are not asking "does someone share *my* birthday" (that would need ~253 people for 50%). Any pair counts, and 23 people make $\binom{23}{2} = 253$ pairs.

> [!note] Transcript slip
> The transcript garbles the 3-person formula as "$(365 \cdot 364 \cdot 363/365)^3$". It should be $\frac{365 \cdot 364 \cdot 363}{365^3}$ — each factor has its own denominator of 365.
