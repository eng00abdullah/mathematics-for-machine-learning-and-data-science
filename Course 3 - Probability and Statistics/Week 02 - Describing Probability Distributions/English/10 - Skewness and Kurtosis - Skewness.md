# 10 - Skewness and Kurtosis - Skewness

Two scenarios that are mirror images of each other:

- **Lottery:** win \$99 with probability 1%, lose \$1 with probability 99%.
- **Car insurance (you are the company):** gain \$1 with probability 99%, lose \$99 with probability 1%.

Expected values: $0.01(99) + 0.99(-1) = 0$ and $0.99(1) + 0.01(-99) = 0$. Same.
Variances: since both are centered, $\mathrm{Var} = E[X^2] = 0.99(1) + 0.01(99^2) = 99$ for both. Same.

Mean and variance cannot tell these apart, yet they feel completely different: one is a small steady loss with a rare big win, the other a small steady gain with a rare big loss. The difference is which side the far-away values are on.

## The third moment detects it

$$E[X_{\text{lottery}}^3] = 0.99(-1)^3 + 0.01(99)^3 = -0.99 + 9702.99 = 9702$$

$$E[X_{\text{insurance}}^3] = 0.99(1)^3 + 0.01(-99)^3 = -9702$$

Cubing keeps the sign, so far values on the right give a large positive third moment and far values on the left give a large negative one. To make it unit-free, standardize first. **Skewness** is the third moment of the standardized variable:

$$\text{skewness} = E\left[\left(\frac{X - \mu}{\sigma}\right)^3\right]$$

For both games $\sigma = \sqrt{99} \approx 9.95$, so the skewness is $9702 / 99^{3/2} \approx +9.85$ for the lottery and $-9.85$ for the insurance — extremely skewed either way (from the code).

## Reading the sign

- Skewness $> 0$: **positively skewed**, long tail to the right (incomes, waiting times, house prices).
- Skewness $= 0$: symmetric, like the normal distribution.
- Skewness $< 0$: **negatively skewed**, long tail to the left (exam scores with a ceiling, ages at retirement).

The chart below shows the three shapes. Note the naming trap: a distribution is called right-skewed because of where the *tail* points, even though most of the mass sits on the left.

![](../Charts/chart-skewness.png)

This connects back to video 02: positive skew is exactly the situation where mean > median > mode, because the right tail drags the mean right while the mode stays at the peak.

> Transcript slip: the two games are reflections of each other across the *vertical* axis (left-right flip), not the horizontal axis.
