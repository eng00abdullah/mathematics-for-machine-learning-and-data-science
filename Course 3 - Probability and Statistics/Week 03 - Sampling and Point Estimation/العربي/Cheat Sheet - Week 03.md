# Cheat Sheet - Week 03: Sampling and Point Estimation

## Population مقابل sample

Population = المجموعة كلها، حجمها $N$. Sample = الجزء المشاهد، حجمه $n$. Sample كويسة: عشوائية، **i.i.d.** (independent + identically distributed)، representative. كل ML dataset هي sample.

## إحصائيات الـ sample (estimators)

$$\bar{x} = \frac{1}{n}\sum x_i \;\text{ بيقدّر }\; \mu, \qquad \hat{p} = \frac{k}{n} \;\text{ بيقدّر }\; P, \qquad s^2 = \frac{1}{n-1}\sum (x_i - \bar{x})^2 \;\text{ بيقدّر }\; \sigma^2$$

- $\hat{\sigma}^2$ بـ $1/n$ biased لتحت (استخدام $\bar{x}$ بدل $\mu$)؛ $s^2$ بـ $1/(n-1)$ unbiased. Hat = تقدير.
- الـ proportion هي متوسط قيم 0/1.

## Law of large numbers

$\bar{X}_n \to \mu$ لما $n \to \infty$ لـ samples i.i.d. $n$ أكبر، $\bar{x}$ يقعد أقرب لـ $\mu$ (مش أقرب في كل خطوة لوحدها).

## Central limit theorem

$$\bar{X}_n \;\approx\; N\!\left(\mu, \frac{\sigma^2}{n}\right), \qquad \frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} \to N(0,1), \qquad \frac{\sum X_i - n\mu}{\sqrt{n}\,\sigma} \to N(0,1)$$

متوسط المتوسط $= \mu$، variance المتوسط $= \sigma^2/n$ (standard error $\sigma/\sqrt{n}$). بيشتغل لأي توزيع أصلي؛ قاعدة تقريبية $n \approx 30$، أكتر لو skewed جداً. مجاميع العملات: متوسط $np$، variance $np(1-p)$.

## MLE

$$\hat{\theta}_{\text{MLE}} = \arg\max_\theta P(\text{data} \mid \theta) = \arg\max_\theta \sum_i \log P(x_i \mid \theta)$$

الـ log بيحوّل الضرب لجمع؛ نفس اللي بيكبّر.

| model | MLE |
|---|---|
| Bernoulli، $k$ heads في $n$ | $\hat{p} = k/n$ |
| Gaussian | $\hat{\mu} = \bar{x}$، $\hat{\sigma}^2 = \frac{1}{n}\sum(x_i-\bar{x})^2$ (لاحظ $1/n$، مش $1/(n-1)$) |
| Linear regression، Gaussian noise | least squares: $\min \sum d_i^2$ |

## Regularization (L2)

$$\text{loss} + \lambda \sum_i a_i^2 \qquad \text{(الحد الثابت عادة مش بيتعاقب)}$$

$\lambda$ = القوة. $\lambda$ صغيرة خطر overfitting، كبيرة خطر underfitting.

## التحديث الـ Bayesian و MAP

$$P(\theta \mid \text{data}) \propto P(\text{data} \mid \theta)\,P(\theta), \qquad \hat{\theta}_{\text{MAP}} = \arg\max_\theta P(\theta \mid \text{data})$$

- Prior = اعتقاد قبل البيانات، posterior = اعتقاد بعدها. Posterior بيبقى الـ prior الجاي.
- Prior مسطح (non-informative): MAP = MLE.
- بيانات أكتر: الـ prior بيتلاشى، MAP $\to$ MLE.
- **MAP بـ Gaussian prior $a_i \sim N(0, \tau^2)$ على الـ coefficients = ridge regression**: صغّر SSE $+ \lambda\sum a_i^2$. Weight decay = Gaussian prior.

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

## أرقام تفتكرها من المحاضرات

- Statistopia: $\mu = 160$؛ متوسطات samples 160.97 ($n=6$ عشوائي)، 156 ($n=6$ الأقصر)، 158 ($n=2$).
- العجل: $P = 4/10 = 40\%$، $\hat{p} = 2/6 \approx 33.3\%$.
- Datasets الـ variance: $1.7 \to 2.125$ و $50.8 \to 63.5$ عند التبديل $n \to n-1$. لعبة القبعة $\{1,2,3\}$: $\sigma^2 = 2/3$؛ متوسط تقدير $/n$ هو $1/3$، متوسط تقدير $/(n-1)$ هو $2/3$.
- النرد $\{1,2,3,4\}$: $\mu = 2.5$، running mean 2.56 بعد 9 رميات في محاولة المحاضرة.
- العملات: variance $np(1-p)$: 0.25 و 0.5 و 0.75 و 1 و 2.5 لـ $n = 1,2,3,4,10$.
- الانتظار Uniform(0,15): $\mu = 7.5$، $\sigma^2 = 18.75$، Var المتوسط $= 18.75/n$.
- Bernoulli MLE: likelihoods 0.00519 ($p=0.7$) و 0.00098 ($p=0.5$) و 0.00003 ($p=0.3$)؛ الأحسن $\hat{p} = 0.8$، likelihood 0.00671.
- Gaussian MLE على $\{1,-1\}$: $\hat{\mu} = 0$، $\hat{\sigma} = 1$، likelihood 0.0585 (مقابل 0.0215 لـ $\mu = \pm 1$).
- Regularization: losses 10 / 2 / 0.1، عقوبات 16 / 20 / 262، مجاميع 26 / 22 / 262.1 — الـ quadratic بيكسب.
- عملة Bayes: prior 75% عادلة $\to$ 65.2% بعد head واحدة. MAPs بعد 8H/2T: 0.501 (prior قوي)، 0.607 (معتدل)، 0.8 (مسطح). Beta(9,3) mode 0.8، وبعدين Beta(15,7) mode 0.7.
