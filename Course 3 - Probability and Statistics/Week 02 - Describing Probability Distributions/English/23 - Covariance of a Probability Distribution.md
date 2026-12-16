# 23 - Covariance of a Probability Distribution

Same idea as the dataset version, but for a probability distribution: the average of products becomes an expectation.

$$\mathrm{Cov}(X, Y) = E\big[(X - E[X])(Y - E[Y])\big] = E[XY] - E[X]E[Y]$$

The second form is the shortcut, exactly parallel to $\mathrm{Var}(X) = E[X^2] - E[X]^2$. In fact $\mathrm{Cov}(X, X) = \mathrm{Var}(X)$: variance is covariance of a variable with itself.

## Three games covariance can tell apart

Players $X$ and $Y$ each win or lose \$1.

- **Game 1:** both win or both lose, $1/2$ each. Products are always $+1$, so $\mathrm{Cov} = 1$.
- **Game 2:** one wins, the other loses. Products are always $-1$, so $\mathrm{Cov} = -1$.
- **Game 3:** all four combinations with probability $1/4$ (independent). Products $1, -1, -1, 1$ average to $\mathrm{Cov} = 0$.

Each player alone has the same distribution in all three games (mean 0, variance 1). Only the joint behavior differs, and covariance is the number that sees it.

**Game 4** has unequal probabilities: both win \$1 with probability $1/2$, nothing happens with probability $1/6$, both lose \$1 with probability $1/3$. Then $E[X] = E[Y] = 1/6$, and since $X = Y$ always,

$$\mathrm{Var}(X) = \mathrm{Cov}(X, Y) = E[X^2] - E[X]^2 = \frac56 - \frac{1}{36} = \frac{29}{36} \approx 0.806$$

With unequal probabilities you weight each product by its probability — that is all the expectation notation is doing.

## Phone calls again

Waiting time $X$ and rating $Y$ from video 19: $E[XY] = 18.014$, so

$$\mathrm{Cov}(X, Y) = 18.014 - (4.903)(5.280) \approx -7.878$$

Negative, as the corner pattern suggested: longer wait, lower rating. (Plugging in the rounded inputs gives $-7.874$; same rounding note as before.)

> Transcript slips: in game 2 the second product is read as "$-1$ times $-1$ equals $-1$" — it is $(-1)(+1) = -1$. The $\mathrm{Cov}(X,X)$ formula is also garbled; it is $E[X^2] - E[X]^2 = \mathrm{Var}(X)$.
