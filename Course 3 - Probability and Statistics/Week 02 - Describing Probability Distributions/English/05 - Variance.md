# 05 - Variance

Two games, both fair: win or lose \$1 on a coin flip, or win or lose \$100. Both have expected value 0, but they are clearly not the same game. The difference is the **spread**, and the measure of spread is the **variance**.

## Building the definition

Start with the deviation of each outcome from the mean, $x - E[X]$. Averaging the deviations does not work: for the $\pm1$ game they are $+1$ and $-1$, average 0. In fact the average deviation is always 0, because the mean is exactly the point where positive and negative deviations cancel.

Fix the sign problem by squaring (absolute value would also work, but it makes the math messy, so squaring is the standard choice). The variance is the average squared deviation:

$$\mathrm{Var}(X) = E\big[(X - E[X])^2\big]$$

Four steps: find the mean, take deviations from it, square them, average (weighted by probabilities, as always). For the two games:

- $\pm1$ game: $\mathrm{Var} = \frac12(1) + \frac12(1) = 1$
- $\pm100$ game: $\mathrm{Var} = \frac12(10000) + \frac12(10000) = 10000$

## Shifting does not change variance

Compare win/lose \$2 (mean 0) with lose \$1 / win \$3 (mean 1). The second game is just the first shifted by 1, the spread is identical, and both have variance 4:

$$\tfrac12(-2)^2 + \tfrac12(2)^2 = 4, \qquad \tfrac12(-1-1)^2 + \tfrac12(3-1)^2 = 4$$

The chart below shows these two games, and on the right the normal curve with its sigma bands, which the next video uses.

![](../Charts/chart-variance-spread.png)

## The shortcut formula

Expanding the square and using linearity of expectation:

$$\mathrm{Var}(X) = E[X^2] - \big(E[X]\big)^2$$

"Mean of the square minus square of the mean." The derivation: $E[(X-\mu)^2] = E[X^2 - 2\mu X + \mu^2] = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - \mu^2$, using that $\mu = E[X]$ is just a constant, so it comes out of expectations freely.

For a fair die: $E[X^2] = 91/6 \approx 15.167$ and $(E[X])^2 = 12.25$, so

$$\mathrm{Var}(X) = \frac{91}{6} - \frac{49}{4} = \frac{35}{12} \approx 2.917$$

## Scaling: Var(aX + b) = a^2 Var(X)

Take the die game $Y = 2X - 5$ from video 03. Every deviation doubles (the largest goes from 2.5 to 5), so squared deviations grow by $2^2 = 4$:

$$\mathrm{Var}(aX + b) = a^2\,\mathrm{Var}(X)$$

Here $\mathrm{Var}(Y) = 4 \cdot \frac{35}{12} = \frac{35}{3} \approx 11.667$. The shift $b$ does nothing to the spread, and the sign of $a$ does not matter either, only its size.
