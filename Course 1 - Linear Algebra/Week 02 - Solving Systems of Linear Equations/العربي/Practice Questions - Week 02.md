# أسئلة تدريب - الأسبوع التاني

جرّب كل سؤال قبل ما تفتح الإجابة.

**س1.** حل $3a + b = 11$ و $a - b = 1$ بالـ elimination.

<details><summary>الإجابة</summary>
اجمع المعادلتين: $4a = 12$، فـ $a = 3$. بعدين $3 - b = 1$ بيدي $b = 2$. نتأكد: $9 + 2 = 11$.
</details>

**س2.** في النظام $5a + b = 17$ و $4a - 3b = 6$، بعد قسمة كل معادلة على معامل $a$ والطرح، إيه المعادلة اللي بتطلع لـ $b$ لوحدها؟

<details><summary>الإجابة</summary>
$a + 0.2b = 3.4$ و $a - 0.75b = 1.5$؛ الطرح بيدي $-0.95b = -1.9$، فـ $b = 2$ (وبعدين $a = 3$).
</details>

**س3.** حل $2a + 5b = 46$ و $8a + b = 32$.

<details><summary>الإجابة</summary>
$a = 3$ و $b = 8$. نتأكد: $6 + 40 = 46$ و $24 + 8 = 32$.
</details>

**س4.** إيه اللي بيحصل لما تشغّل الـ elimination على $a + b = 10$ و $2a + 2b = 20$؟ اوصف كل الحلول.

<details><summary>الإجابة</summary>
المعادلتين بيبقوا $a + b = 10$؛ الطرح بيدي $0 = 0$. نظام redundant، حلول لا نهائية: $a = x$ و $b = 10 - x$ لأي $x$. درجة حرية واحدة، والحلول بتكوّن خط.
</details>

**س5.** نفس السؤال لـ $a + b = 10$ و $2a + 2b = 24$.

<details><summary>الإجابة</summary>
القسمة بتدينا $a + b = 10$ و $a + b = 12$؛ الطرح بيدي $0 = 2$، تناقض. مفيش حلول؛ الخطين متوازيين.
</details>

**س6.** هل $5a + b = 11$ و $10a + 2b = 22$ نظام singular؟ وكام حل؟

<details><summary>الإجابة</summary>
أيوه، singular: المعادلة التانية ضعف الأولى. حلول لا نهائية.
</details>

**س7.** Elimination في $3 \times 3$ خلص بـ $-\frac{11}{6}c = -\frac{11}{2}$، والـ back substitution إدى $b = 2$ و $a = 4$. إيه قيمة $c$ وإيه الحل الكامل؟

<details><summary>الإجابة</summary>
$c = 3$. الحل: $a = 4$ و $b = 2$ و $c = 3$.
</details>

**س8.** $\begin{bmatrix}5&1\\4&3\end{bmatrix}$ الـ determinant بتاعها 11. إيه الـ determinant بعد (أ) تبديل الصفوف، (ب) ضرب الصف 1 في 10، (ج) جمع الصف 2 على الصف 1؟ هل المصفوفة singular في أي حالة؟

<details><summary>الإجابة</summary>
(أ) $-11$، (ب) $110$، (ج) $11$. عمرها ما تبقى singular — الـ row operations بتحافظ على الـ singularity، والـ determinant عمره ما بيبقى صفر.
</details>

**س9.** ليه الثابت في "ضرب صف في ثابت" لازم يبقى غير صفر؟

<details><summary>الإجابة</summary>
الضرب في صفر بيمسح معلومة الصف وبيخلي الـ determinant صفر، وده ممكن يحوّل مصفوفة non-singular لـ singular. مع $k \ne 0$ الـ determinant بيضرب في $k$ بس، فالصفر بيفضل صفر وغير الصفر بيفضل غير صفر.
</details>

**س10.** إيه الـ ranks بتاعة $\begin{bmatrix}5&1\\4&-3\end{bmatrix}$ و $\begin{bmatrix}1&1\\2&2\end{bmatrix}$ و $\begin{bmatrix}0&0\\0&0\end{bmatrix}$؟ وإيه أبعاد فضاءات حلولهم؟

<details><summary>الإجابة</summary>
الـ ranks 2 و 1 و 0. أبعاد فضاء الحلول 0 (نقطة) و 1 (خط) و 2 (المستوى). الـ rank + البُعد = 2 = عدد المتغيرات.
</details>

**س11.** مصفوفة $3 \times 3$ الـ rank بتاعها 2. فضاء حلولها شكله إيه، و rank 2 بيقول إيه عن معادلاتها؟

<details><summary>الإجابة</summary>
بُعد فضاء الحلول $3 - 2 = 1$: خط. معادلتين بيجيبوا معلومة جديدة؛ التالتة تركيبة خطية من الباقيين (redundant). المصفوفة singular.
</details>

**س12.** هات الـ row echelon form والـ rank بتاع $\begin{bmatrix}5&1\\10&2\end{bmatrix}$.

<details><summary>الإجابة</summary>
اقسم الصفوف على أول عناصرها: $\begin{bmatrix}1&0.2\\1&0.2\end{bmatrix}$؛ اطرح الصف 1 من الصف 2: $\begin{bmatrix}1&0.2\\0&0\end{bmatrix}$. pivot واحد، فـ rank 1، و singular.
</details>

**س13.** أنهي من دول في reduced row echelon form: (أ) $\begin{bmatrix}1&0.2\\0&1\end{bmatrix}$، (ب) $\begin{bmatrix}1&0\\0&1\end{bmatrix}$، (ج) $\begin{bmatrix}1&0.2\\0&0\end{bmatrix}$؟

<details><summary>الإجابة</summary>
(ب) و (ج). في (أ) الـ $0.2$ قاعدة فوق pivot، فده REF بس مش RREF. في (ج) مفيش حاجة غير صفر فوق الـ pivot الوحيد، فده RREF (rank 1).
</details>

**س14.** الـ Gaussian elimination على $[A \mid b]$ خلص بالصف $[0\ 0\ 0 \mid 4]$. تقدر تستنتج إيه؟ ولو الصف كان $[0\ 0\ 0 \mid 0]$؟

<details><summary>الإجابة</summary>
المصفوفة singular. مع ثابت 4 الصف بيقول $0 = 4$: مفيش حلول. مع ثابت 0 الصف بيقول $0 = 0$: حلول لا نهائية (متغير حر).
</details>
