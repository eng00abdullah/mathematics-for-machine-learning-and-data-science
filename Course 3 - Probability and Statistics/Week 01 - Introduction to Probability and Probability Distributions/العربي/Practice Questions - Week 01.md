# Practice Questions - Week 01

جرّب كل واحدة قبل ما تفتح الإجابة.

**Q1.** $P(A) = 0.45$، $P(B) = 0.35$، $P(A \cap B) = 0.2$. هات $P(A \cup B)$ و $P(\text{neither A nor B})$. الجمع العادي $0.45 + 0.35$ هيبقى صح؟

<details>
<summary>Answer</summary>

$P(A \cup B) = 0.45 + 0.35 - 0.2 = 0.6$. الـ neither هو الـ complement: $1 - 0.6 = 0.4$. الجمع العادي بيعدّ الـ overlap $0.2$ مرتين؛ بيشتغل للـ disjoint events بس.
</details>

**Q2.** في مجموعة 30 شخص، $P(\text{no shared birthday}) \approx 0.294$. إيه $P(\text{at least one shared birthday})$، وليه عالي كده و 30 أقل بكتير من 365؟

<details>
<summary>Answer</summary>

Complement: $1 - 0.294 = 0.706$. أي زوج بيتحسب، مش أزواجك انت بس: 30 شخص بيعملوا $\binom{30}{2} = 435$ زوج، كل واحد فرصة match. عند 23 شخص بس احتمال الـ match بيعدي 0.5 (0.507).
</details>

**Q3.** زهرتين. هات $P(\text{sum} = 8)$ و $P(\text{sum} = 8 \mid \text{first die} = 3)$.

<details>
<summary>Answer</summary>

أزواج مجموع 8: $(2,6),(3,5),(4,4),(5,3),(6,2)$، فـ $5/36 \approx 0.139$. بشرط الزهرة الأولى 3، بيتبقى الصف $(3,1)\dots(3,6)$ بس وخلية واحدة، $(3,5)$، مجموعها 8: $1/6 \approx 0.167$. الـ conditioning صغّر الـ sample space من 36 لـ 6.
</details>

**Q4.** Tree الـ soccer/shoes من lecture 11: $P(S) = 0.4$، $P(\text{shoes} \mid S) = 0.8$، $P(\text{shoes} \mid S') = 0.5$. هات $P(\text{shoes})$ و $P(S \mid \text{shoes})$.

<details>
<summary>Answer</summary>

$P(\text{shoes}) = 0.4 \times 0.8 + 0.6 \times 0.5 = 0.32 + 0.30 = 0.62$. وبعدين $P(S \mid \text{shoes}) = P(S \cap \text{shoes})/P(\text{shoes}) = 0.32/0.62 \approx 0.516$. رؤية shoes بترفع soccer من 0.4 لحوالي 0.52 — Bayes theorem في صورة tree.
</details>

**Q5.** مرض بيصيب 1 من كل 1,000 شخص. test دقته 99% في الاتجاهين. طلعت positive. احسب $P(\text{sick} \mid \text{positive})$ وقارن بنسخة المحاضرة 1 من 10,000 (0.0098).

<details>
<summary>Answer</summary>

$\frac{0.001 \times 0.99}{0.001 \times 0.99 + 0.999 \times 0.01} = \frac{0.00099}{0.01098} \approx 0.090$. مرض أشيع 10 مرات، posterior أعلى حوالي 10 مرات — بس لسه 9% بس. الـ base rate بيهيمن.
</details>

**Q6.** Spam prior $P(\text{spam}) = 0.3$. كلمة موجودة في 60% من الـ spam و 10% من الـ ham. email فيه الكلمة: $P(\text{spam} \mid \text{word}) = ?$

<details>
<summary>Answer</summary>

$\frac{0.3 \times 0.6}{0.3 \times 0.6 + 0.7 \times 0.1} = \frac{0.18}{0.25} = 0.72$.
</details>

**Q7.** ست رميات coin fair، $X$ = عدد الـ heads. هات $P(X = 2)$ و $P(X \ge 5)$.

<details>
<summary>Answer</summary>

$P(X=2) = \binom{6}{2}(1/2)^6 = 15/64 \approx 0.234$. $P(X \ge 5) = P(X=5) + P(X=6) = (6 + 1)/64 = 7/64 \approx 0.109$.
</details>

**Q8.** زهرة اترمت 5 مرات. إيه احتمال تلاتة ones بالظبط؟ سمّي الـ distribution والـ parameters.

<details>
<summary>Answer</summary>

النجاح = رمي 1، $p = 1/6$، فـ $X \sim \text{Binomial}(5, 1/6)$ (الزهرة كـ biased coin). $P(X=3) = \binom{5}{3}(1/6)^3(5/6)^2 \approx 0.0322$، مطابق لـ `week01_code.py`.
</details>

**Q9.** أنهي Bernoulli وأنهي Binomial، بالـ parameters؟ (a) المريض ده مريض؟ (b) كام من 50 مريض مرضى، كل واحد باحتمال 0.1 independently؟

<details>
<summary>Answer</summary>

(a) Bernoulli$(0.1)$ لو احتمال المرض 0.1 — محاولة واحدة، $X \in \{0,1\}$. (b) Binomial$(50, 0.1)$ — مجموع 50 محاولة Bernoulli independent، mean $np = 5$.
</details>

**Q10.** وقت انتظار $T \sim \text{Uniform}(0, 10)$ دقيقة. ارتفاع الـ PDF؟ $P(3 \le T \le 7)$؟ $F_T(7)$؟

<details>
<summary>Answer</summary>

الارتفاع $1/(10-0) = 0.1$. $P(3 \le T \le 7) = 4 \times 0.1 = 0.4$ (مساحة). $F_T(7) = (7-0)/10 = 0.7$.
</details>

**Q11.** لمتغير continuous، ليه $P(X = 2) = 0$ حتى لو 2 قيمة نموذجية؟ قيمة PDF تقدر تعدي 1؟ ادي مثال.

<details>
<summary>Answer</summary>

الاحتمال مساحة تحت الـ PDF؛ النقطة الواحدة قطعة مستقيمة عرضها صفر، فمساحتها صفر. أيوه، الـ density تقدر تعدي 1: Uniform$(0, 0.5)$ ارتفاعها $1/0.5 = 2$، ومثلاً $P(0 \le X \le 0.25) = 0.25 \times 2 = 0.5 \le 1$. المساحات بس هي الاحتمالات.
</details>

**Q12.** CDF عندها $F(2) = 0.8$ و $F(5) = 0.95$. هات $P(X \le 2)$، $P(2 < X \le 5)$، $P(X > 5)$. لو $X$ discrete والـ $F$ بتقفز من 0.7 لـ 0.8 عند $x = 2$، إيه $P(X = 2)$؟

<details>
<summary>Answer</summary>

$P(X \le 2) = 0.8$. $P(2 < X \le 5) = F(5) - F(2) = 0.15$. $P(X > 5) = 1 - 0.95 = 0.05$. ارتفاع الـ jump هو كتلة النقطة: $P(X = 2) = 0.8 - 0.7 = 0.1$.
</details>

**Q13.** $X \sim \mathcal{N}(100, 15^2)$. اعمل standardize لـ $x = 130$ وقدّر $P(X \le 130)$. إيه الكسر اللي بين 85 و 115؟

<details>
<summary>Answer</summary>

$z = (130 - 100)/15 = 2$، فـ $P(X \le 130) = P(Z \le 2) \approx 0.977$. من 85 لـ 115 هي $\mu \pm 1\sigma$: حوالي 68.27%.
</details>

**Q14.** ألوان: أخضر 0.3، أزرق 0.5، برتقالي 0.2. سحبت $u = 0.65$ uniformly من $[0,1)$. أنهي لون، وليه؟ في 1,000 سحبة، تتوقع حوالي كام من كل لون؟ نفس الفكرة بتسحب متغير normal إزاي؟

<details>
<summary>Answer</summary>

Intervals مرصوصة: أخضر $[0, 0.3)$، أزرق $[0.3, 0.8)$، برتقالي $[0.8, 1)$. الـ $0.65$ بيقع في الأزرق. counts متوقعة: حوالي 300 أخضر، 500 أزرق، 200 برتقالي (تقريباً، مش بالظبط). للـ normal، استخدم inverse CDF: $x = F^{-1}(u)$ مع $u$ uniform — مناطق CDF الحادة (density عالية) بتتصاب أكتر.
</details>
