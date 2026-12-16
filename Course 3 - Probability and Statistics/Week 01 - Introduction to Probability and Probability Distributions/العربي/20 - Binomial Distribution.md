# 20 - Binomial Distribution

الـ **binomial distribution** بيعدّ النجاحات في $n$ محاولة independent، كل واحدة بتنجح باحتمال $p$: heads في $n$ رمية coin، ones في $n$ رمية زهر، مرضى في مجموعة.

اشتقاق لـ 5 رميات fair، $P(\text{exactly 2 heads})$: sequence محددة زي HHTTT احتمالها $(1/2)^5 = 1/32$. بس فيه $\binom{5}{2} = 10$ sequences فيها 2 heads و 3 tails، فـ $P = 10/32 = 0.3125$.

العدد $\binom{n}{k}$ ("n choose k"، الـ **binomial coefficient**) هو

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

— ترتيبات $n$ عنصر، مقسومة على $k!$ تبديلة للـ heads و $(n-k)!$ تبديلة للـ tails اللي مش بتعمل sequence جديدة. لاحظ $\binom{n}{k} = \binom{n}{n-k}$ ($k$ heads = $n-k$ tails)، وعشان كده PMF الـ fair coin متماثلة.

الـ PMF العامة، لـ $x = 0, 1, \dots, n$:

$$P(X = x) = \binom{n}{x} p^x (1-p)^{n-x}, \qquad X \sim \text{Binomial}(n, p)$$

اقراها: (عدد الـ sequences) × (احتمال sequence واحدة منهم). الـ $\sim$ معناها "is distributed as"؛ $n$ و $p$ هم الـ **parameters**.

الزهرة كـ biased coin: النجاح = رمي 1، $p = 1/6$. تلاتة ones في 5 رميات: $\binom{5}{3}(1/6)^3(5/6)^2 \approx 0.0322$. الـ ones في 10 رميات هي $\text{Binomial}(10, 1/6)$، mean $np \approx 1.67$.

الـ chart اللي تحت بيعرض binomial PMFs fair قصاد biased، ونسخة الزهرة، و Bernoulli (المحاضرات الجاية) للمقارنة.

![](../Charts/chart-binomial-bernoulli.png)
