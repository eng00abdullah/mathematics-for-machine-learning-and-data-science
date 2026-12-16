# 11 - Skewness and Kurtosis - Kurtosis

One more pair of games:

- **Game 1:** win or lose \$1, probability $1/2$ each.
- **Game 2:** win or lose \$0.10 with probability $100/202$ each, but win or lose \$10 with probability $1/202$ each.

Both are symmetric around 0, so both have mean 0 and skewness 0. Variances: game 1 has $\mathrm{Var} = 1$. Game 2:

$$E[X^2] = \frac{200}{202}(0.1)^2 + \frac{2}{202}(10)^2 = 0.0099 + 0.9901 = 1$$

Also 1. Same mean, same variance, same skewness — yet game 2 is mostly tiny outcomes with a rare $\pm10$ shock, while game 1 is always exactly $\pm1$. Which is "riskier" depends on what you fear, and variance alone cannot see the difference.

## The fourth moment detects it

$$E[X_1^4] = \tfrac12(1) + \tfrac12(1) = 1$$

$$E[X_2^4] = \frac{200}{202}(0.1)^4 + \frac{2}{202}(10)^4 \approx 0.0001 + 99.0099 = 99.01$$

The fourth power makes the rare $\pm10$ outcomes explode ($10^4 = 10000$) while the common $\pm0.1$ outcomes vanish. Standardized, this is **kurtosis**:

$$\text{kurtosis} = E\left[\left(\frac{X - \mu}{\sigma}\right)^4\right]$$

Here $\sigma = 1$ for both games, so the kurtoses are 1 and 99.01. Kurtosis measures **tail thickness**: thin tails, small kurtosis; thick tails (rare extreme values), large kurtosis — even when the variance is the same, because a thick-tailed distribution can compensate with a narrower middle.

The chart below plots both games on the same scale. Game 2's $\pm10$ bars are barely visible, which is the point: kurtosis is dominated by events you can hardly see.

![](../Charts/chart-kurtosis.png)

## A convention warning

The lecture uses raw kurtosis, for which a normal distribution has kurtosis 3. Much software (SciPy's `stats.kurtosis` by default, pandas) reports **excess kurtosis**, raw minus 3, so the normal comes out as 0. Game 1 excess kurtosis is $-2$, game 2 is $96.01$. Always check which convention a number is using before comparing.

Summary of the four descriptors so far: mean (center, 1st moment), variance/standard deviation (spread, 2nd), skewness (asymmetry, 3rd), kurtosis (tail thickness, 4th).
