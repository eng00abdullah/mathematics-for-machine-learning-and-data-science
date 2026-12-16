# 25 - Correlation Coefficient

Age-height covariance is 17, age-naps covariance is $-7.45$. Is the first relationship stronger? You cannot tell from covariance alone, because its size depends on the units and scales. The fix is to standardize: divide by both standard deviations.

$$\rho = \frac{\mathrm{Cov}(X, Y)}{\sigma_X \sigma_Y} = \frac{\mathrm{Cov}(X, Y)}{\sqrt{\mathrm{Var}(X)}\sqrt{\mathrm{Var}(Y)}}$$

This **correlation coefficient** always lies between $-1$ and $1$:

- $\rho = 1$: perfect positive linear relation ($Y$ is an increasing linear function of $X$).
- $\rho = -1$: perfect negative linear relation.
- $\rho = 0$: no linear relation.

## The lecture's numbers

| Pair | Covariance | Correlation |
|---|---|---|
| Age vs height | $17$ | $17/\sqrt{9.17 \cdot 39.56} \approx 0.893$ |
| Age vs naps | $-7.45$ | $-7.45/\sqrt{9.17 \cdot 7.57} \approx -0.894$ |
| Age vs grades | $0.1$ | $\approx 0.011$ |
| Wait time vs rating | $-7.878$ | $-7.878/\sqrt{8.526 \cdot 10.163} \approx -0.846$ |

So height and naps are equally strongly related to age, in opposite directions — the covariance sizes 17 vs 7.45 were mostly a units artifact (inches are bigger numbers than naps). Grades are essentially uncorrelated with age, and waiting time is strongly negatively correlated with rating.

The chart below shows what different correlation values look like as scatter plots (synthetic data): sign gives the direction, $|\rho|$ gives how tightly the points hug a line.

![](../Charts/chart-covariance-correlation.png)

> Two corrections. First, the lecture says correlation 0 means "completely independent" — that is too strong. Zero correlation only rules out a *linear* relation. Example from the code: $X$ uniform on $\{-2,-1,0,1,2\}$ and $Y = X^2$ have covariance exactly 0, yet $Y$ is completely determined by $X$. Independence implies zero correlation, not the other way around (the exception is jointly Gaussian variables, where the two do coincide). Second, the grades calculation is spoken as "0.1 divided by the two variances" — it is divided by the product of the standard deviations, $\sqrt{9.17}\sqrt{9.78}$, giving about 0.011.

Correlation is also unchanged by rescaling or shifting either variable (as long as the scale factor is positive), which is the whole point of standardizing. It measures linear association only, and it does not by itself say anything about causation.
