# Practice Questions - Week 03

جرب كل واحدة قبل ما تفتح الإجابة.

**Q1.** عايز متوسط درجة الامتحان لكل طلبة جامعتك. سألت 200 طالب عشوائياً. إيه الـ population، إيه الـ sample، وإيه $N$ و $n$ (على قد ما تعرفهم)؟

<details>
<summary>الإجابة</summary>

Population: كل طلبة الجامعة، حجمها $N$ (مش معروف من السؤال، بس هو إجمالي التسجيل). Sample: الـ 200 طالب اللي سألتهم، $n = 200$. تقديرك لمتوسط الـ population هو متوسط درجاتهم $\bar{x}$.
</details>

**Q2.** Sample أطوال $\{152, 158, 161, 165, 170, 154\}$ سم. احسب $\bar{x}$ و $\hat{\sigma}^2$ (قسمة على $n$) و $s^2$ (قسمة على $n-1$). (راجع `week03_code.py`.)

<details>
<summary>الإجابة</summary>

المجموع $= 960$، فـ $\bar{x} = 960/6 = 160$. مربعات الانحرافات: $64+4+1+25+100+36 = 230$. $\hat{\sigma}^2 = 230/6 \approx 38.33$ و $s^2 = 230/5 = 46$. $s^2$ هو التقدير الـ unbiased لـ variance الـ population.
</details>

**Q3.** في sample عشوائية من 50 شخص، 18 عندهم عجلة. قدّر population proportion، واكتب نفس الحاجة كمتوسط sample.

<details>
<summary>الإجابة</summary>

$\hat{p} = 18/50 = 0.36$. بترميز عجلة $=1$ ومفيش عجلة $=0$، متوسط الـ sample لقيم الـ 0/1 الخمسين هو $18/50 = 0.36$ — الـ proportion هي متوسط.
</details>

**Q4.** لعبة القبعة: population $\{1,2,3\}$، samples حجم 2 مع الإرجاع. للـ sample $\{1,3\}$، احسب estimatorين الـ variance. ليه متوسط estimator الـ $/n$ على الـ 9 samples كلهم $1/3$ بس بينما $\sigma^2 = 2/3$؟

<details>
<summary>الإجابة</summary>

$\bar{x} = 2$، مربعات الانحرافات $1+1 = 2$. قسمة على $n$: $2/2 = 1$. قسمة على $n-1$: $2/1 = 2$. Estimator الـ $/n$ biased لتحت لأن $\bar{x}$ مشدود ناحية نقط الـ sample، بيصغّر الانحرافات؛ بمتوسطه على الـ 9 samples بيدي $1/3$، نص الـ $2/3$ الحقيقية. القسمة على $n-1$ بتعوّض بالظبط هنا: المتوسط $2/3$.
</details>

**Q5.** نرد عادل 4 أوجه $\{1,2,3,4\}$ اترمى 10000 مرة. تقريباً running mean قد إيه تتوقع، وأي نظرية بتقول كده؟ هل النظرية بتوعد إن الـ running mean يقرب من القيمة دي في كل رمية؟

<details>
<summary>الإجابة</summary>

حوالي $\mu = 2.5$ (محاولة الكود بتدي 2.486). Law of large numbers: $\bar{X}_n \to \mu$ لما $n \to \infty$. لأ — رميات فردية ممكن تزق المتوسط بعيد مؤقتاً؛ الضمان عن الاستقرار على المدى الطويل، مش اقتراب رتيب.
</details>

**Q6.** لـ 10 رميات عملة عادلة، ادي متوسط و variance عدد الـ heads، والتوزيع الـ normal اللي CLT بيقرّبه بيه. إيه بيتغير لو العملة $p = 0.3$؟

<details>
<summary>الإجابة</summary>

متوسط $np = 5$، variance $np(1-p) = 2.5$، فتقريباً $N(5, 2.5)$. مع $p = 0.3$: متوسط $3$، variance $10 \cdot 0.3 \cdot 0.7 = 2.1$، تقريباً $N(3, 2.1)$.
</details>

**Q7.** أوقات الانتظار Uniform(0,15): $\mu = 7.5$، $\sigma^2 = 18.75$. عملت متوسط 25 انتظار. إيه متوسط و variance (وانحراف معياري) المتوسط ده؟ ليه التوزيع normal تقريباً رغم إن انتظار واحد uniform؟

<details>
<summary>الإجابة</summary>

متوسط $7.5$، variance $18.75/25 = 0.75$، انحراف معياري $\sqrt{0.75} \approx 0.866$. CLT: متوسط $n$ متغيرات i.i.d. بيروح لـ Gaussian كل ما $n$ تكبر، مهما كان التوزيع الأصلي؛ $n = 25$ من توزيع متماثل محدود كفاية جداً.
</details>

**Q8.** عملة اترمت 20 مرة بـ 13 heads. اكتب likelihood $L(p)$ والـ log-likelihood، ولاقي MLE $\hat{p}$.

<details>
<summary>الإجابة</summary>

$L(p) = p^{13}(1-p)^7$، $\ell(p) = 13\log p + 7\log(1-p)$. $\ell'(p) = 13/p - 7/(1-p) = 0$ بيدي $\hat{p} = 13/20 = 0.65$ — عموماً $\hat{p} = k/n$.
</details>

**Q9.** ملاحظات $\{2, 4, 6\}$ مفترضة Gaussian. ادي MLEs $\hat{\mu}$ و $\hat{\sigma}^2$، وكمان $s^2$. ليه رقمي الـ variance مختلفين؟

<details>
<summary>الإجابة</summary>

$\hat{\mu} = \bar{x} = 4$. مربعات الانحرافات $4+0+4 = 8$. MLE $\hat{\sigma}^2 = 8/3 \approx 2.67$ (قسمة على $n$)؛ $s^2 = 8/2 = 4$ (قسمة على $n-1$). MLE بيكبّر likelihood وبيقع على نسخة $1/n$ الـ biased؛ $s^2$ بيصلح الـ bias. الاتنين estimators شرعيين — اعرف إنت بتستخدم أي واحد.
</details>

**Q10.** اشرح في جملتين أو تلاتة ليه تكبير Gaussian likelihood لخط هو نفسه least squares.

<details>
<summary>الإجابة</summary>

كل نقطة بتتولد بـ Gaussian عمودي متمركز على الخط، فـ likelihood بتاعتها بتتناسب مع $e^{-d_i^2/2}$ حيث $d_i$ هي الـ residual. الـ independence بيخلي likelihood الكلية تتناسب مع $e^{-\frac12\sum d_i^2}$؛ تكبيرها معناه تصغير $\sum d_i^2$، مجموع مربعات الـ residuals — least squares.
</details>

**Q11.** Modelين: A عنده loss 5 و coefficients $(3, -1)$؛ B عنده loss 1 و coefficients $(4, 4, 4)$. مع L2 regularization و $\lambda = 1$، مين بيكسب؟ ولو $\lambda = 0.1$؟

<details>
<summary>الإجابة</summary>

العقوبات: A: $9+1 = 10$؛ B: $16+16+16 = 48$. $\lambda = 1$: A مجموعه $15$، B مجموعه $49$ — A بيكسب. $\lambda = 0.1$: A مجموعه $5 + 1 = 6$، B مجموعه $1 + 4.8 = 5.8$ — B بيكسب. $\lambda$ بيتحكم في مقايضة fit مقابل بساطة.
</details>

**Q12.** عملة غامضة عادلة ($\theta = 0.5$) باحتمال مسبق 0.75 أو منحازة ($\theta = 0.8$) بـ prior 0.25. رميت مرة وجبت **tails**. احسب $P(\text{fair} \mid \text{tails})$.

<details>
<summary>الإجابة</summary>

$P(\text{tails}) = 0.5 \cdot 0.75 + 0.2 \cdot 0.25 = 0.375 + 0.05 = 0.425$. $P(\text{fair}\mid\text{tails}) = 0.375/0.425 \approx 0.882$. Tails دليل *لصالح* العملة العادلة (المنحازة نادراً بتدي tails)، فالاعتقاد في العادلة بيطلع من 75% لحوالي 88%.
</details>

**Q13.** بـ uniform prior على $\theta$، رميت 8 heads و 2 tails، وبعدين 6 heads و 4 tails. ادي الـ posterior بعد كل دفعة و MAP estimate كل مرة. Frequentist هيقول إيه بعد الدفعة التانية لوحدها، وبعد الـ 20 رمية كلهم؟

<details>
<summary>الإجابة</summary>

بعد دفعة 1: posterior $\propto \theta^8(1-\theta)^2$، Beta(9,3)، MAP $= 0.8$. دفعة 2 بتضرب في $\theta^6(1-\theta)^4$: posterior $\propto \theta^{14}(1-\theta)^6$، Beta(15,7)، MAP $= 0.7$. Frequentist على دفعة 2 لوحدها: $6/10 = 0.6$. على الـ 20 رمية: $14/20 = 0.7$، بيطابق الـ Bayesian — التحديث على دفعات يساوي مرة واحدة.
</details>

**Q14.** صاحبك بيضيف weight decay $\lambda\sum a_i^2$ لـ loss neural network وبيقول إنه "مجرد حيلة توقف overfitting". ادي القراءة الـ Bayesian: أي prior، وأي estimator؟

<details>
<summary>الإجابة</summary>

ده MAP estimation بـ Gaussian prior $a_i \sim N(0, \tau^2)$ على الأوزان: $\log P(\text{model})$ بيساهم بـ $-\sum a_i^2/(2\tau^2)$، وبيبقى عقوبة L2 بعد قلب الإشارات، بـ $\lambda$ متحددة بنسبة variance الـ prior للـ noise. "الحيلة" هي اعتقاد مسبق إن الأوزان غالباً صغيرة. $\lambda = 0$ هيبقى MLE صافي (prior مسطح).
</details>
