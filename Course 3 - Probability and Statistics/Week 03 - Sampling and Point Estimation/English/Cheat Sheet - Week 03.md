# Cheat Sheet - Week 03: Sampling and Point Estimation

## Population vs sample

Population = whole group, size $N$. Sample = observed subset, size $n$. Good sample: random, **i.i.d.** (independent + identically distributed), representative. Every ML dataset is a sample.

## Sample statistics (estimators)

$$\bar{x} = \frac{1}{n}\sum x_i \;\text{ estimates }\; \mu, \qquad \hat{p} = \frac{k}{n} \;\text{ estimates }\; P, \qquad s^2 = \frac{1}{n-1}\sum (x_i - \bar{x})^2 \;\text{ estimates }\; \sigma^2$$

- $\hat{\sigma}^2$ with $1/n$ is biased low (using $\bar{x}$ instead of $\mu$); $s^2$ with $1/(n-1)$ is unbiased. Hat = estimate.
- A proportion is a mean of 0/1 values.

## Law of large numbers

$\bar{X}_n \to \mu$ as $n \to \infty$ for i.i.d. samples. Bigger $n$, closer $\bar{x}$ sits to $\mu$ (not closer at every single step).

## Central limit theorem

$$\bar{X}_n \;\approx\; N\!\left(\mu, \frac{\sigma^2}{n}\right), \qquad \frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} \to N(0,1), \qquad \frac{\sum X_i - n\mu}{\sqrt{n}\,\sigma} \to N(0,1)$$

Mean of the average $= \mu$, variance of the average $= \sigma^2/n$ (standard error $\sigma/\sqrt{n}$). Works for any original distribution; rule of thumb $n \approx 30$, more if very skewed. Coin sums: mean $np$, variance $np(1-p)$.

## MLE

$$\hat{\theta}_{\text{MLE}} = \arg\max_\theta P(\text{data} \mid \theta) = \arg\max_\theta \sum_i \log P(x_i \mid \theta)$$

Log turns products into sums; same maximizer.

| model | MLE |
|---|---|
| Bernoulli, $k$ heads in $n$ | $\hat{p} = k/n$ |
| Gaussian | $\hat{\mu} = \bar{x}$, $\hat{\sigma}^2 = \frac{1}{n}\sum(x_i-\bar{x})^2$ (note $1/n$, not $1/(n-1)$) |
| Linear regression, Gaussian noise | least squares: $\min \sum d_i^2$ |

## Regularization (L2)

$$\text{loss} + \lambda \sum_i a_i^2 \qquad \text{(constant term usually not penalized)}$$

$\lambda$ = strength. Small $\lambda$ risks overfitting, large $\lambda$ underfitting.

## Bayesian updating and MAP

$$P(\theta \mid \text{data}) \propto P(\text{data} \mid \theta)\,P(\theta), \qquad \hat{\theta}_{\text{MAP}} = \arg\max_\theta P(\theta \mid \text{data})$$

- Prior = belief before data, posterior = belief after. Posterior becomes the next prior.
- Flat (non-informative) prior: MAP = MLE.
- More data: prior washes out, MAP $\to$ MLE.
- **MAP with Gaussian prior $a_i \sim N(0, \tau^2)$ on coefficients = ridge regression**: minimize SSE $+ \lambda\sum a_i^2$. Weight decay = Gaussian prior.

## NumPy

```python
import numpy as np
from scipy import stats

x = np.array([152., 158., 161., 165., 170., 154.])
x.mean()                 # 160.0, sample mean
x.var(ddof=0)            # 38.333, divide by n (biased / MLE)
x.var(ddof=1)            # 46.0, divide by n-1 (s^2, unbiased)

rng = np.random.default_rng(42)
rolls = rng.integers(1, 5, size=10000)          # 4-sided die
np.cumsum(rolls)[-1] / 10000                    # 2.4858 -> mu = 2.5 (LLN)
rng.uniform(0, 15, size=(20000, 30)).mean(1).var()  # ~0.616, theory 18.75/30

0.8**8 * 0.2**2          # 0.00671, max Bernoulli likelihood (8H/2T)
stats.beta.pdf(0.8, 9, 3)   # posterior density at MAP after 8H/2T
```

## Numbers to remember from the lectures

- Statistopia: $\mu = 160$; sample means 160.97 ($n=6$ random), 156 ($n=6$ shortest), 158 ($n=2$).
- Bicycles: $P = 4/10 = 40\%$, $\hat{p} = 2/6 \approx 33.3\%$.
- Variance datasets: $1.7 \to 2.125$ and $50.8 \to 63.5$ when switching $n \to n-1$. Hat game $\{1,2,3\}$: $\sigma^2 = 2/3$; average $/n$ estimate $1/3$, average $/(n-1)$ estimate $2/3$.
- Die $\{1,2,3,4\}$: $\mu = 2.5$, running mean 2.56 after 9 rolls in the lecture run.
- Coins: variance $np(1-p)$: 0.25, 0.5, 0.75, 1, 2.5 for $n = 1,2,3,4,10$.
- Waits Uniform(0,15): $\mu = 7.5$, $\sigma^2 = 18.75$, Var of mean $= 18.75/n$.
- Bernoulli MLE: likelihoods 0.00519 ($p=0.7$), 0.00098 ($p=0.5$), 0.00003 ($p=0.3$); best $\hat{p} = 0.8$, likelihood 0.00671.
- Gaussian MLE on $\{1,-1\}$: $\hat{\mu} = 0$, $\hat{\sigma} = 1$, likelihood 0.0585 (vs 0.0215 for $\mu = \pm 1$).
- Regularization: losses 10 / 2 / 0.1, penalties 16 / 20 / 262, totals 26 / 22 / 262.1 — quadratic wins.
- Bayes coin: prior 75% fair $\to$ 65.2% after one head. MAPs after 8H/2T: 0.501 (strong prior), 0.607 (mild), 0.8 (flat). Beta(9,3) mode 0.8, then Beta(15,7) mode 0.7.
