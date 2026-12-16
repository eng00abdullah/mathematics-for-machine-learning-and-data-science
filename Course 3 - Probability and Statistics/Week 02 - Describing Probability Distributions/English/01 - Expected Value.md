# 01 - Expected Value

Week 1 was about probability distributions themselves. This week is about describing them with a few numbers: mean, median and mode for the center, variance for the spread, then skewness and kurtosis for the shape, and finally joint distributions for two variables at once.

## The mean as a balance point

Take 10 kids: 3 of age 0, 2 of age 1, 4 of age 2, 1 of age 3. Replace each kid with a ball on a beam and find where the beam balances. It balances at 1.3, and that is exactly the ordinary average:

$$\frac{3\cdot0 + 2\cdot1 + 4\cdot2 + 1\cdot3}{10} = \frac{13}{10} = 1.3$$

Now rewrite it by pushing the 10 into each term:

$$0\cdot\frac{3}{10} + 1\cdot\frac{2}{10} + 2\cdot\frac{4}{10} + 3\cdot\frac{1}{10} = 1.3$$

The fractions are probabilities: $P(\text{age}=0) = 3/10$, and so on. So the mean is a **weighted average** of the values, weighted by their probabilities. In probability this same number is called the **expected value**, written $E[X]$ for a random variable $X$. Mean and expected value are the same concept; here the expected age is 1.3 years.

The chart below shows the kids as balls on the beam, with the fulcrum at the mean.

![](../Charts/chart-expected-value-balance.png)

## Expected value as a fair price

Flip a fair coin: heads you win \$10, tails you win nothing. What is the most you should pay to play? In the long run you win \$10 half the time and \$0 half the time:

$$E[X] = 10\cdot\tfrac12 + 0\cdot\tfrac12 = 5$$

So \$5 is the fair price: pay \$6 and you lose on average, pay \$4 and you gain on average. The balance point of that distribution is also at 5, halfway between 0 and 10 since both outcomes are equally likely.

Three coins, \$1 per head: the number of heads is 0, 1, 2, 3 with probabilities $1/8, 3/8, 3/8, 1/8$, so

$$E[X] = 0\cdot\tfrac18 + 1\cdot\tfrac38 + 2\cdot\tfrac38 + 3\cdot\tfrac18 = 1.5$$

which also matches the shortcut: half of 3 flips are heads on average.

## The definition

For a discrete random variable with probability mass function $p(x)$:

$$E[X] = \sum_x x\, p(x)$$

sum over all possible values, each weighted by its probability. If all values are equally likely, the expected value sits in the middle; give one value more probability and the balance point shifts toward it (the lecture's example moves from 3 to 2.3 — the exact distribution there is only shown on screen). Probabilities must still add to 1, so raising one means lowering others.

## Continuous variables

The same balance idea works with a density curve instead of bars: the mean is where the shape balances. For a continuous variable the sum becomes an integral,

$$E[X] = \int x\, f(x)\, dx$$

with the PDF $f$ playing the role of the weights. The course does not require integral calculus; the picture is what matters: infinitely thin bars, still a weighted average.

Bus waiting time example: if the wait is uniform between 0 and 60 minutes, it balances in the middle at 30. In general a uniform distribution on $[a, b]$ has

$$E[X] = \frac{a+b}{2}$$

so Uniform(0, 1) has mean 0.5. (The lecture's sample of daily waits averaged 27.833; the individual daily values are screen-only.)

One warning that the next video picks up: the mean is **not** generally the point that splits the data in half. That point is the median. With a long tail, most of the mass can sit on one side of the mean, because far-away mass pulls the balance point like a mouse far from the fulcrum balancing an elephant close to it — torque is force times distance.
