# Practice Questions - Week 04

جرب كل واحدة قبل ما تفتح الإجابة.

**Q1.** عينة $n = 100$ بتدي $\bar{x} = 50$، و $\sigma = 10$ معروفة. ابني 95% confidence interval لـ $\mu$.

<details>
<summary>الإجابة</summary>

SE $= 10/\sqrt{100} = 1$. MOE $= 1.96 \times 1 = 1.96$. CI $= 50 \pm 1.96 = (48.04,\ 51.96)$.
</details>

**Q2.** نفس بيانات Q1، بس confidence 99%. إيه بيتغير وبقد إيه؟

<details>
<summary>الإجابة</summary>

الـ critical value بس: $z_{0.995} = 2.576$ بدل 1.960. MOE $= 2.576$، CI $= (47.42,\ 52.58)$. Confidence أعلى، interval أوسع — نفس $\bar{x}$، نفس SE.
</details>

**Q3.** مع $\sigma = 10$، $n$ لازم تبقى قد إيه عشان 95% margin of error يبقى 2 بالكتير؟

<details>
<summary>الإجابة</summary>

$n \ge (1.96 \times 10 / 2)^2 = (9.8)^2 = 96.04$، فـ $n = 97$ (قرب لفوق).
</details>

**Q4.** في استطلاع، 40 من 200 شخص قالوا أيوه. ابني 95% confidence interval للـ population proportion.

<details>
<summary>الإجابة</summary>

$\hat{p} = 0.20$. SE $= \sqrt{0.2 \times 0.8 / 200} \approx 0.0283$. MOE $= 1.96 \times 0.0283 \approx 0.055$. CI $\approx (0.145,\ 0.255)$.
</details>

**Q5.** تقرير بيقول: "الـ 95% confidence interval هو (48, 52)، ففيه احتمال 95% إن الـ mean الحقيقي بين 48 و52." إيه الغلط، وتتقال إزاي صح؟

<details>
<summary>الإجابة</summary>

$\mu$ ثابت مش random، فهو إما جوه (48, 52) أو لأ — مفيش احتمال مربوط بيه. النسخة الصح: intervals مبنية بالطريقة دي بتحتوي $\mu$ في 95% من الوقت؛ احنا واثقين 95% إن ده بيحتويه.
</details>

**Q6.** عينة $n = 16$ بتدي $\bar{x} = 50$ و $s = 12$، و $\sigma$ مش معروفة. ابني 95% confidence interval. ليه أوسع مما z-interval كان هيبقى؟

<details>
<summary>الإجابة</summary>

استخدم t بـ df $= 15$: $t_{0.975,15} = 2.131$. SE $= 12/\sqrt{16} = 3$. MOE $= 2.131 \times 3 \approx 6.39$. CI $\approx (43.61,\ 56.39)$. أوسع لأن $2.131 > 1.960$: تقدير $\sigma$ بـ $s$ بيزود uncertainty، والـ t tails الأتخن بتحسب تمنه.
</details>

**Q7.** دوا جديد بيتقال إنه بينزل ضغط الدم. العلاج القياسي الحالي بيدي متوسط نزول $\mu_0$. قول $H_0$ و $H_1$ لو عايز تثبت إن الدوا الجديد أحسن، وقول الـ test أنهي tail.

<details>
<summary>الإجابة</summary>

خلي $\mu$ متوسط نزول الدوا الجديد. $H_0: \mu = \mu_0$ (مفيش تحسن، الـ default الآمن)، $H_1: \mu > \mu_0$ (نزول أكبر). Right-tailed، لأن $H_1$ فوق $H_0$. الادعاء اللي عايز تثبته بيروح في $H_1$.
</details>

**Q8.** للـ spam filter ($H_0$ = ham)، زميل بيقول أخطاء Type I هي الرخيصة لأن "spam في الـ inbox مزعج بس". صحح له.

<details>
<summary>الإجابة</summary>

معكوسة. Type I = رفض $H_0$ وهي صح = إيميل كويس راح الـ spam box، ممكن يضيع للأبد. Spam في الـ inbox ده Type II (عدم رفض $H_0$ والإيميل spam فعلاً). عشان كده $\alpha$، معدل Type I، بيبقى صغير.
</details>

**Q9.** اختبر $H_0: \mu = 100$ قصاد $H_1: \mu > 100$ مع $\sigma = 15$، $n = 36$، $\bar{x} = 104$، $\alpha = 0.05$. احسب $z$ والـ p-value، وقرر. طب لو الـ test كان two-tailed؟

<details>
<summary>الإجابة</summary>

SE $= 15/\sqrt{36} = 2.5$. $z = (104-100)/2.5 = 1.6$. Right-tailed $p = P(Z > 1.6) \approx 0.0548 > 0.05$: متقدرش ترفض $H_0$ (قريبة، بس مش كفاية). Two-tailed $p \approx 0.1096$: برضه متقدرش ترفض.
</details>

**Q10.** للـ test في Q9، هات الـ critical value عند $\alpha = 0.05$ وأعد صياغة قاعدة القرار. متفقة مع Q9؟

<details>
<summary>الإجابة</summary>

$k_{0.05} = 100 + 1.645 \times 2.5 \approx 104.11$. القاعدة: ارفض $H_0$ لو $\bar{x} > 104.11$. الـ $\bar{x}$ المشاهدة $104 < 104.11$، فمتقدرش ترفض — نفس الاستنتاج، زي ما لازم.
</details>

**Q11.** لـ test Q9/Q10، افترض الـ mean الحقيقي فعلاً $\mu = 105$. هات $\beta$ والـ power.

<details>
<summary>الإجابة</summary>

عدم الرفض معناه $\bar{x} \le 104.11$ لما $\bar{X} \sim N(105, 2.5^2)$. بالـ standardising: $(104.11-105)/2.5 \approx -0.36$، فـ $\beta = P(Z \le -0.36) \approx 0.361$ والـ power $= 1 - \beta \approx 0.639$. حتى مع تأثير حقيقي 5، الـ test ده بيفوته حوالي 36% من الوقت.
</details>

**Q12.** One-sample t-test: ‏$H_0: \mu = 20$، $H_1: \mu > 20$، $n = 9$، $\bar{x} = 23$، $s = 6$، $\alpha = 0.05$. احسب $t$ والـ degrees of freedom، وقرر (right-tailed p-value $\approx 0.086$).

<details>
<summary>الإجابة</summary>

$t = (23-20)/(6/\sqrt{9}) = 3/2 = 1.5$، df $= 8$. $p \approx 0.086 > 0.05$: متقدرش ترفض $H_0$. مفيش أدلة كفاية إن $\mu > 20$ — وده مش إثبات إن $\mu = 20$.
</details>

**Q13.** مجموعتين مستقلين: A عندها $n = 12$، mean يساوي 30، $s = 4$؛ B عندها $n = 12$، mean يساوي 27، $s = 5$. اختبر $H_1: \mu_A > \mu_B$ عند $\alpha = 0.05$. احسب Welch t statistic (df $\approx 21.0$، right-tailed p $\approx 0.060$) وقرر.

<details>
<summary>الإجابة</summary>

SE الفرق $= \sqrt{4^2/12 + 5^2/12} = \sqrt{41/12} \approx 1.848$. $t = (30-27)/1.848 \approx 1.623$. $p \approx 0.060 > 0.05$: متقدرش ترفض $H_0$. فرق 3 نقط بالانتشارات وأحجام العينات دي مش مقنع بالظبط.
</details>

**Q14.** A/B test: ‏A بتحول 30 من 100، B بتحول 45 من 100. اختبر $H_1: p_B > p_A$ عند $\alpha = 0.05$ باستخدام الـ pooled proportion.

<details>
<summary>الإجابة</summary>

$\hat{p}_A = 0.30$، $\hat{p}_B = 0.45$، pooled $\hat{p} = 75/200 = 0.375$. SE $= \sqrt{0.375 \times 0.625 \times (1/100 + 1/100)} \approx 0.0685$. $z = (0.30-0.45)/0.0685 \approx -2.191$ (A ناقص B، فـ left-tailed). $p = P(Z < -2.191) \approx 0.014 < 0.05$: ارفض $H_0$ — المرة دي فيه أدلة حقيقية إن B بتحول أحسن. قارن بمثال المحاضرة، حيث B كان عندها 20 مستخدم بس والـ p كان 0.091.
</details>
