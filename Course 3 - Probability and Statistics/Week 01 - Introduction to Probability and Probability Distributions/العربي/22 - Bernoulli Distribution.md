# 22 - Bernoulli Distribution

الـ **Bernoulli distribution** هي محاولة واحدة بنتيجتين: نجاح ($X = 1$) باحتمال $p$، فشل ($X = 0$) باحتمال $1-p$.

$$P(X = 1) = p, \qquad P(X = 0) = 1 - p, \qquad X \sim \text{Bernoulli}(p)$$

أمثلة من المحاضرة:

- Fair coin، النجاح = heads: $p = 0.5$.
- رمية زهرة، النجاح = رمي 1: $p = 1/6 \approx 0.167$، الفشل $5/6 \approx 0.833$.
- مريض سليم/مريض: $p$ = احتمال المرض. "نجاح" معناها بس "النتيجة اللي بنعدّها" — مش لازم تبقى خبر حلو.

Parameter واحد، $p$. هي لبنة بناء الـ binomial: $\text{Binomial}(n, p)$ هي مجموع $n$ محاولة $\text{Bernoulli}(p)$ independent، و $\text{Binomial}(1, p)$ هي Bernoulli نفسها.

الجزء اليمين من الـ chart اللي تحت بيعرض PMF العمودين للـ coin والزهرة.

![](../Charts/chart-binomial-bernoulli.png)
