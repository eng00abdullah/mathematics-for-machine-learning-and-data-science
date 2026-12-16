# 06 - Standard Deviation

Variance has one annoying feature: its units are squared. If $X$ is a height in meters, $\mathrm{Var}(X)$ is in meters squared, which does not mean much. The fix is to take the square root:

$$\sigma = \sqrt{\mathrm{Var}(X)}$$

This is the **standard deviation**, back in the original units. For the die, $\sigma = \sqrt{35/12} \approx 1.708$; for $Y = 2X - 5$, $\sigma_Y = 2\sigma_X \approx 3.416$ (scaling by $a$ scales the standard deviation by $|a|$, since the variance scales by $a^2$).

## Sigma in the normal distribution

The normal (Gaussian) distribution from week 1 has parameters $\mu$ (center, the mean) and $\sigma$ (spread, the standard deviation). Visually, $\sigma$ is where the bell changes concavity — the inflection points at $\mu \pm \sigma$.

The area rules worth memorizing (the 68-95-99.7 rule):

| Interval | Area inside |
|---|---|
| $\mu \pm \sigma$ | 68.27% |
| $\mu \pm 2\sigma$ | 95.45% |
| $\mu \pm 3\sigma$ | 99.73% |

The chart in the previous note (right panel) shows these bands. More precisely, each strip between $1\sigma$ and $2\sigma$ holds about 13.59% of the area, each strip between $2\sigma$ and $3\sigma$ about 2.14%, and each tail beyond $3\sigma$ about 0.135% — all verified in `week02_code.py`. That is why "within 2 standard deviations" is such a common phrase: for roughly normal data it captures about 95% of values, and anything beyond $3\sigma$ is rare.

> Small correction: the lecture reads the strips as 13.5%, 2.35% and 0.15%. Those are rough roundings (they add up to slightly more than 100%); the exact values are 13.59%, 2.14% and 0.135% per side.
