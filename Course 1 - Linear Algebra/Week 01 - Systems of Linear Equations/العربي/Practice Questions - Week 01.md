# Practice Questions - Week 01

جرب كل سؤال قبل ما تفتح الإجابة.

**Q1.** صنف كل system of sentences (complete / redundant / contradictory، و singular ولا non-singular): (a) "الكلب أسود." "القطة برتقالية." (b) "الكلب أسود." "الكلب أسود." (c) "الكلب أسود." "الكلب أبيض."

<details>
<summary>الإجابة</summary>

(a) Complete و non-singular — جملتين، معلومتين. (b) Redundant و singular — نفس المعلومة مرتين. (c) Contradictory و singular — كلب واحد، لون واحد.
</details>

**Q2.** حل: $a + b = 7$ و $a + 3b = 13$.

<details>
<summary>الإجابة</summary>

بالطرح: $2b = 6$، فـ $b = 3$ و $a = 4$. حل وحيد، non-singular.
</details>

**Q3.** كام حل؟ (a) $a + b = 7$ و $3a + 3b = 21$. (b) $a + b = 7$ و $3a + 3b = 25$.

<details>
<summary>الإجابة</summary>

(a) لا نهائية — المعادلة التانية 3 أضعاف الأولى (redundant و singular)؛ أي زوج فيه $a + b = 7$ ينفع. (b) مفيش — $a + b = 7$ بتفرض $3a + 3b = 21 \ne 25$ (contradictory و singular).
</details>

**Q4.** أنهي من دول معادلات linear؟ (a) $2a - 5b = 1$ (b) $a^2 + b = 3$ (c) $ab = 4$ (d) $3.4a - 48.99b + 2c = 122.5$ (e) $\sin(a) + b = 0$

<details>
<summary>الإجابة</summary>

Linear: (a) و (d). Non-linear: (b) مربع، (c) ضرب متغيرات، (e) دالة trig.
</details>

**Q5.** للخط $2a + 4b = 8$، هات الـ slope والـ $b$-intercept، ونقطتين عليه.

<details>
<summary>الإجابة</summary>

$b = -\tfrac{1}{2}a + 2$، فالـ slope يساوي $-\tfrac{1}{2}$ والـ intercept يساوي $2$. نقط: $(0, 2)$ و $(4, 0)$ (أي زوج بيحقق المعادلة ينفع).
</details>

**Q6.** حل $3a + 2b = 8$ و $2a - b = 3$ وقول هل الـ system singular. اوصف الصورة.

<details>
<summary>الإجابة</summary>

$a = 2$ و $b = 1$. حل وحيد، فـ non-singular؛ الخطين بيتقاطعوا في نقطة واحدة $(2, 1)$. الـ determinant يساوي $3 \cdot (-1) - 2 \cdot 2 = -7 \ne 0$.
</details>

**Q7.** System معادلاته $a + b = 10$ و $2a + 2b = 24$. صفر الثوابت وصنف الناتج. ده بيقولك إيه، ومش بيقولك إيه؟

<details>
<summary>الإجابة</summary>

بعد التصفير: $a + b = 0$ و $2a + 2b = 0$ — نفس الخط مرتين، singular. ده بيقولك إن الـ system الأصلي singular (الثوابت مش بتأثر على singularity). ومش بيقولك عدد حلول الأصلي: ده بتقرره الثوابت، وهنا الأصلي contradictory ومفيش حل، بينما المصفر ليه حلول لا نهائية.
</details>

**Q8.** اكتب coefficient matrix للمعادلات $a + c - p = 6$ و $a - c + 2p = 4$ و $4a - 2c + p = 10$ (المتغيرات بترتيب $a$ و $c$ و $p$).

<details>
<summary>الإجابة</summary>

$\begin{pmatrix} 1 & 1 & -1 \\ 1 & -1 & 2 \\ 4 & -2 & 1 \end{pmatrix}$ — الـ rows معادلات، والـ columns coefficients الـ $a$ و $c$ و $p$. لاحظ الـ $-1$ بتاعة $-p$ في أول row؛ المتغيرات الغايبة coefficient بتاعها 0، والمتغيرات بإشارة سالبة بتحتفظ بيها.
</details>

**Q9.** هل rows الـ $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & 0 \end{pmatrix}$ linearly dependent؟ وهل الـ matrix singular؟

<details>
<summary>الإجابة</summary>

أيوه وأيوه: row 3 = row 1 + row 2، فالـ rows dependent والـ matrix singular (determinant صفر، rank يساوي 2).
</details>

**Q10.** مفيش row في $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 2 \\ 1 & 1 & 3 \end{pmatrix}$ مضاعف للتاني. Singular ولا لأ؟ ليه؟

<details>
<summary>الإجابة</summary>

Singular. الـ dependence عن الـ combinations، مش المضاعفات بس: row 2 متوسط row 1 و row 3، $\frac{(1,1,1) + (1,1,3)}{2} = (1,1,2)$. Determinant صفر، rank يساوي 2.
</details>

**Q11.** احسب الـ determinants وصنف: (a) $\begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$ (b) $\begin{pmatrix} 5 & 1 \\ -1 & 3 \end{pmatrix}$

<details>
<summary>الإجابة</summary>

(a) $4 \cdot 1 - 2 \cdot 2 = 0$ — singular (row 1 ضعف row 2). (b) $5 \cdot 3 - 1 \cdot (-1) = 16$ — non-singular.
</details>

**Q12.** احسب $\det\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ بقاعدة Sarrus.

<details>
<summary>الإجابة</summary>

النازلة يمين: $1 \cdot 2 \cdot 2 + 1 \cdot 1 \cdot 1 + 1 \cdot 1 \cdot 1 = 4 + 1 + 1 = 6$. النازلة شمال: $1 \cdot 2 \cdot 1 + 1 \cdot 1 \cdot 1 + 1 \cdot 1 \cdot 2 = 2 + 1 + 2 = 5$. الـ determinant يساوي $6 - 5 = 1 \ne 0$، non-singular.
</details>

**Q13.** Triangular matrix عناصر قطرها $2, -1, 4$. الـ determinant بتاعها كام، وهل هي singular؟ ولو آخر عنصر كان $0$ بدل $4$؟

<details>
<summary>الإجابة</summary>

الـ determinant يساوي $2 \cdot (-1) \cdot 4 = -8 \ne 0$، non-singular. مع $0$ على القطر الـ determinant بيبقى $0$ والـ matrix singular.
</details>

**Q14.** في regression توربينة الرياح $y = w_1 x_1 + w_2 x_2 + b$ المتظبطة على صفوف بيانات كتير: أنهي كميات بتتغير من صف لصف، وأنهي ثابتة، وإيه المجاهيل؟ وبعدين حل system الدرجات $a + c - p = 6$ و $a - c + 2p = 4$ و $4a - 2c + p = 10$.

<details>
<summary>الإجابة</summary>

الـ features $x_1, x_2$ والـ target $y$ بيتغيروا كل صف؛ والـ weights $w_1, w_2$ والـ bias $b$ ثابتين في كل صف، وهم المجاهيل. الدرجات: $a = 4$ و $c = 4$ و $p = 2$ (اتحقق: $4 + 4 - 2 = 6$ و $4 - 4 + 4 = 4$ و $16 - 8 + 2 = 10$). Determinant الـ coefficient matrix يساوي $8 \ne 0$، فالحل الوحيد ده هو الوحيد فعلاً.
</details>
