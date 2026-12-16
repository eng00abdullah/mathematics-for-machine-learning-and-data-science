# 15 - Bayes Theorem - Prior and Posterior

مصطلحات للي كنا بنعمله:

- **Prior** $P(A)$: الاحتمال قبل ما تشوف الدليل. Spam: 0.2. مريض: 0.0001. مجموع زهرتين 10: $3/36$. الاتنين coins heads: $1/4$.
- **Evidence / event** $E$: المعلومة الجديدة. الـ email فيه "lottery"؛ الـ test positive؛ الزهرة الأولى 6؛ الـ coin الأول heads.
- **Posterior** $P(A \mid E)$: الاحتمال المحدّث بعد الـ conditioning على الدليل. Spam بشرط "lottery": 0.583. مريض بشرط positive: 0.0098. مجموع 10 بشرط الزهرة الأولى 6: $1/6$. HH بشرط الـ coin الأول H: $1/2$.

$$ \text{prior } P(A) \;\xrightarrow{\text{evidence } E}\; \text{posterior } P(A \mid E) $$

الـ posterior تقدير أحسن من الـ prior لأنه بيستخدم معلومة أكتر — انت بتحسب الكسر جوه المجموعة الأصغر المطابقة للدليل، بدل جوه الكل.

الـ chart اللي تحت بيعرض مثال الـ spam وهو بيتحرك من prior لـ posterior مع إضافة الكلمات كأدلة.

![](../Charts/chart-bayes-spam-naive.png)

تنبيه الأمثلة موضحاه: الـ posterior ممكن يتحرك كتير نسبياً ويفضل صغير (0.01% لـ 0.98% في المرض)، أو يتحرك من 0.2 لـ 0.583 ويفضل مش يقين. "أرجح من قبل كده" مش معناها "راجح".
