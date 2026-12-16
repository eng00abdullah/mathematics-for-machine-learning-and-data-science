# Cheat Sheet - Week 01: Introduction to Probability and Probability Distributions

## الأساسيات

$$P(\text{event}) = \frac{\text{favorable outcomes}}{\text{total outcomes}} \quad \text{(outcomes متساوية الاحتمال)}$$

- Sample space: كل الـ outcomes. Event: الـ outcomes اللي تهمك. Experiment: عملية نتيجتها مش مؤكدة.
- Complement: $P(A') = 1 - P(A)$. استخدمه لما "not A" أسهل (birthday problem).
- Union ("or"): $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Disjoint: الحد الأخير صفر، اجمع بس.
- Intersection ("and")، independent: $P(A \cap B) = P(A)P(B)$.
- Intersection عموماً: $P(A \cap B) = P(A)P(B \mid A)$، فـ $P(B \mid A) = P(A \cap B)/P(A)$.
- Independent معناها $P(B \mid A) = P(B)$: معرفة A مش بتغير حاجة.

## Bayes theorem

$$P(A \mid B) = \frac{P(A)\,P(B \mid A)}{P(A)\,P(B \mid A) + P(A')\,P(B \mid A')}$$

Prior $P(A)$ -> evidence $B$ -> posterior $P(A \mid B)$. نسخة العدّ: اقتصر على الـ outcomes المطابقة لـ B، وخد كسر اللي هم A كمان.

مراسي: مرض نادر (1/10,000، test 99%): posterior $\approx 0.0098$. Spam "lottery": $0.2 \to 14/24 \approx 0.583$. Naive Bayes بيزود كلمات بضرب conditionals كل كلمة (افتراض independence): "lottery"+"winning" $\to 0.913$.

## Birthday problem

$$P(\text{no match in } n) = \prod_{i=0}^{n-1} \frac{365-i}{365}, \qquad P(\text{match}) = 1 - \text{ده}$$

$n = 23$: match 0.507. $n = 30$: 0.706. $n = 50$: 0.970.

## Random variables و PMF/PDF/CDF

| | discrete | continuous |
|---|---|---|
| القيم | قايمة (countable) | interval |
| بيوصفها | PMF $p(x) = P(X=x)$ | PDF $f_X(x)$ (density، مش probability) |
| المجموع | $\sum_x p(x) = 1$ | المساحة تحت المنحنى $= 1$ |
| $P(X = x)$ | $p(x)$، ممكن $> 0$ | دايماً $0$ |
| احتمال interval | مجموع $p(x)$ | مساحة $= \int_a^b f_X$ |

CDF للاتنين: $F_X(x) = P(X \le x)$، من 0 لـ 1، عمرها ما بتقل. $P(a < X \le b) = F_X(b) - F_X(a)$. CDF الـ discrete بتقفز بـ $p(x)$؛ CDF الـ continuous ناعمة.

## Distributions الأسبوع ده

| distribution | parameters | PMF / PDF | ملحوظات |
|---|---|---|---|
| Bernoulli$(p)$ | $p$ | $P(X{=}1)=p$، $P(X{=}0)=1-p$ | محاولة واحدة |
| Binomial$(n,p)$ | $n$، $p$ | $\binom{n}{x} p^x (1-p)^{n-x}$ | نجاحات في $n$ محاولة indep.؛ mean $np$ |
| Uniform$(a,b)$ | $a$، $b$ | $f(x) = 1/(b-a)$ على $[a,b]$ | CDF $F(x) = (x-a)/(b-a)$ |
| Normal $\mathcal{N}(\mu,\sigma^2)$ | $\mu$، $\sigma^2$ | $\frac{1}{\sigma\sqrt{2\pi}} e^{-(x-\mu)^2/(2\sigma^2)}$ | standardize $z = (x-\mu)/\sigma$ |
| Chi-squared $\chi^2_k$ | $k$ | (مجموع $k$ مربعات std. normals) | mean $k$، مائل يمين |

$\binom{n}{k} = \frac{n!}{k!(n-k)!}$، $\binom{n}{0} = 1$، $\binom{n}{k} = \binom{n}{n-k}$.

مساحات normal: جوه $1\sigma$ 68.27%، $2\sigma$ 95.45%، $3\sigma$ 99.73%. $P(Z > 1.96) \approx 0.025$. الـ normal CDF معندهاش closed form ابتدائية — استخدم software/جداول.

## Sampling

رصّ احتمالات discrete على $[0,1]$، نزّل $u \sim \text{Uniform}(0,1)$، طلّع الـ interval المصاب. Continuous: $x = F_X^{-1}(u)$ (طريقة inverse CDF).

## NumPy / SciPy

```python
from math import comb
comb(5, 2)                      # 10
from scipy import stats
stats.binom.pmf(3, 5, 1/6)      # P(three 1s in 5 rolls) ~ 0.0322
stats.norm.cdf(1.96)            # ~ 0.975
stats.norm.ppf(0.975)           # ~ 1.96, inverse CDF
stats.chi2.cdf(1, df=1)         # ~ 0.6827
rng = np.random.default_rng(42) # fixed seed = قابل للتكرار
rng.binomial(10, 0.5, size=500) # 500 تكرار لـ 10 رميات
```
