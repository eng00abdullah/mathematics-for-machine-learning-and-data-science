# Practice Questions - Week 02

جرب كل واحد قبل ما تفتح الإجابة.

**Q1.** $X$ بياخد قيم 0، 1، 2 بـ probabilities 0.2، 0.5، 0.3. هات الـ mean والـ median والـ mode.

<details>
<summary>Answer</summary>

Mean $= 0(0.2) + 1(0.5) + 2(0.3) = 1.1$. الـ probability التراكمية بتوصل 0.7 عند 1، فالـ median هو 1. الـ mode هو 1 (probability 0.5، الأكبر). Mean أعلى بشوية من median: right skew خفيف.
</details>

**Q2.** لعبة بتدفع \$20 بـ probability 1/4 و \$0 غير كده. إيه السعر العادل؟ لو دفعت \$6 في اللعبة، إيه صافي مكسبك المتوقع في اللعبة؟

<details>
<summary>Answer</summary>

$E[X] = 20 \cdot \frac14 + 0 \cdot \frac34 = 5$، فالسعر العادل \$5. دفع \$6 بيدي صافي متوقع $5 - 6 = -1$ دولار في اللعبة.
</details>

**Q3.** لزهر عادل، احسب $E[X^2]$ و $(E[X])^2$. ليه مختلفين، والفرق اسمه إيه؟

<details>
<summary>Answer</summary>

$E[X^2] = (1+4+9+16+25+36)/6 = 91/6 \approx 15.17$. $(E[X])^2 = 3.5^2 = 12.25$. التربيع الأول بيضخم النتائج الكبيرة قبل المتوسط. الفرق $91/6 - 49/4 = 35/12 \approx 2.92$ هو الـ variance.
</details>

**Q4.** رمية زهر $X$، و $Y = 3X - 2$. هات $E[Y]$ و $\mathrm{Var}(Y)$ و $\sigma_Y$.

<details>
<summary>Answer</summary>

$E[Y] = 3E[X] - 2 = 3(3.5) - 2 = 8.5$. $\mathrm{Var}(Y) = 9\mathrm{Var}(X) = 9 \cdot \frac{35}{12} = 26.25$. $\sigma_Y = \sqrt{26.25} \approx 5.12$، وهو برضه $3\sigma_X = 3(1.708)$.
</details>

**Q5.** (أ) عدد الـ heads المتوقع في 10 رميات عملة عادلة، من غير ما تكتب binomial PMF. (ب) 50 شخص بياخدوا بطاقات أسامي عشوائية من كيس فيه الـ 50 اسم كلهم. العدد المتوقع للي ياخدوا اسمهم؟

<details>
<summary>Answer</summary>

(أ) كل رمية indicator الـ expectation بتاعه $1/2$؛ الـ expectations بتتجمع، فـ $10 \cdot \frac12 = 5$. (ب) كل شخص بيطابق بـ probability $1/50$؛ $50 \cdot \frac{1}{50} = 1$، زي 3 أشخاص أو 8 مليار.
</details>

**Q6.** لعبة A: اكسب أو اخسر \$3 بـ probability 1/2 لكل واحدة. لعبة B: اخسر \$2 أو اكسب \$4 بـ probability 1/2 لكل واحدة. قارن الـ means والـ variances.

<details>
<summary>Answer</summary>

$E[A] = 0$، $\mathrm{Var}(A) = \frac12(9) + \frac12(9) = 9$. $E[B] = 1$، الانحرافات $-3$ و $+3$، فـ $\mathrm{Var}(B) = 9$ برضه. B هي A مزاحة بـ 1؛ الإزاحة مش بتغير الـ variance.
</details>

**Q7.** درجات امتحان normal تقريباً بـ $\mu = 100$، $\sigma = 15$. كام في المية من الدرجات بين 85 و 115؟ بين 70 و 130؟ إيه z-score الـ 145؟

<details>
<summary>Answer</summary>

85 لـ 115 هي $\mu \pm \sigma$: حوالي 68.27%. 70 لـ 130 هي $\mu \pm 2\sigma$: حوالي 95.45%. $z = (145 - 100)/15 = 3$، تلاتة standard deviations فوق الـ mean — حوالي 0.135% بس من الدرجات أعلى.
</details>

**Q8.** $X \sim N(20, 3^2)$ و $Y \sim N(8, 4^2)$ independent. هات distribution الـ $X + Y$. ليه الـ standard deviation مش $3 + 4 = 7$؟

<details>
<summary>Answer</summary>

Mean $20 + 8 = 28$، variance $9 + 16 = 25$، فـ $X + Y \sim N(28, 25)$ بـ $\sigma = 5$. Variances المتغيرات الـ independent بتتجمع؛ الـ standard deviations لأ، لأن الانحرافين بيكنسلوا بعض جزئياً.
</details>

**Q9.** Distribution ليها ذيل يمين طويل (زي الدخول). إشارة الـ skewness إيه، والـ mean والـ median بيقارنوا إزاي؟ لعبة اليانصيب في فيديو 10 الـ skewness بتاعها حوالي $+9.85$ — الحجم بيقولك إيه زيادة عن الإشارة؟

<details>
<summary>Answer</summary>

Positive skewness، و mean أكبر من median لأن الذيل بيشد الـ mean يمين. Skewness قريب من 10 متطرف: الـ moment التالت الـ standardized مهيمن عليه نتيجة يمين بعيدة نادرة (اكسب \$99 بـ probability 1%)، أبعد بكتير من skew بيانات الدخل النموذجية الخفيف.
</details>

**Q10.** برنامج بيطلع excess kurtosis صفر لـ dataset وواحد و 96.01 للعبة 2 في فيديو 11. إيه الـ raw kurtoses، وكل واحد بيوحي بإيه عن الذيول؟

<details>
<summary>Answer</summary>

Raw = excess + 3: فـ 3 و 99.01. Raw kurtosis 3 بيطابق وزن ذيول normal distribution. 99.01 معناه ذيول تخينة جداً بالنسبة للـ variance — نتائج متطرفة نادرة مهيمنة على الـ moment الرابع، زي $\pm10$ لعبة 2 بـ probability $1/202$ لكل واحدة.
</details>

**Q11.** Dataset فيها $Q_1 = 10$، median $= 14$، $Q_3 = 30$. هات الـ IQR وأسوار الـ outliers. قيمة 75 outlier؟ البيانات skewed، وأنهي اتجاه؟

<details>
<summary>Answer</summary>

$\mathrm{IQR} = 20$. الأسوار: $10 - 1.5(20) = -20$ و $30 + 1.5(20) = 60$. 75 بره السور العلوي، فبتترسم outlier. $Q_3 - \text{median} = 16$ قدام $\text{median} - Q_1 = 4$: النص العلوي منتشر أكتر بكتير، فالبيانات right-skewed.
</details>

**Q12.** رسمت بيانات بتلات طرق. (أ) الـ KDE بـ bandwidth صغير صف أسنان. (ب) الـ violin plot فيه جزأين تخان. (ج) الـ QQ plot منحني بعيد عن الخط، مسطح شمال وحاد يمين. كل واحد بيقولك إيه؟

<details>
<summary>Answer</summary>

(أ) Bandwidth صغير زيادة — كل نقطة حدبة لوحدها؛ كبر $h$. (ب) الـ distribution bimodal، غالباً مجموعتين فرعيتين مخلوطين؛ box plot كان هيخبي ده. (ج) بيانات right-skewed: أرضية شمال وذيل يمين طويل، زي مثال الـ exponential — مش Gaussian.
</details>

**Q13.** من جدول الأطفال: $P(\text{age } 9, \text{height } 49) = 0.3$، $P(\text{age } 9) = 0.4$، $P(\text{height } 50) = 0.2$، $P(\text{age } 9, \text{height } 50) = 0.1$. هات $P(\text{height } 49 \mid \text{age } 9)$ و $P(\text{age } 9 \mid \text{height } 50)$.

<details>
<summary>Answer</summary>

$P(49 \mid 9) = 0.3 / 0.4 = 0.75$. $P(9 \mid 50) = 0.1 / 0.2 = 0.5$. اتجاه الـ conditioning بيفرق: أغلب اللي عمرهم 9 طولهم 49 بوصة، بس نص الأطفال اللي طولهم 50 بوصة بس عمرهم 9 (التاني عمره 10).
</details>

**Q14.** $\mathrm{Cov}(X, Y) = -12$، $\mathrm{Var}(X) = 9$، $\mathrm{Var}(Y) = 25$. هات الـ correlation وفسره. زميل بيقول correlation صفر هيثبت independence — ادي counterexample.

<details>
<summary>Answer</summary>

$\rho = -12 / (\sqrt9 \sqrt{25}) = -12/15 = -0.8$: علاقة خطية سالبة قوية. Counterexample: $X$ uniform على $\{-2,-1,0,1,2\}$، $Y = X^2$. الـ covariance صفر بالظبط، ومع ذلك $Y$ محدد بالكامل بـ $X$. Correlation صفر بيستبعد الارتباط الخطي بس.
</details>
