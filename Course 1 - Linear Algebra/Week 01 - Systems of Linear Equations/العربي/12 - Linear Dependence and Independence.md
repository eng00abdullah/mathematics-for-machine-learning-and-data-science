# 12 - Linear Dependence and Independence

إزاي تعرف الـ matrix singular ولا لأ من غير ما تحل الـ system؟ دور على علاقات بين الـ rows. ده هو **linear dependence**.

## حالة $2 \times 2$

في الـ system الـ singular $a + b = 0$ و $2a + 2b = 0$، المعادلة التانية ضعف الأولى — نفس المعلومة. وفي الـ matrix

$$\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$$

الـ row التاني مضاعف للأول: اضرب كل عنصر في row 1 في 2 تاخد row 2. Row 2 ممكن يتجاب من row 1، فهو معتمد عليه. (وبالمثل، row 1 نص row 2.) الـ rows **linearly dependent**، والـ matrix singular.

وفي الـ matrix الـ non-singular

$$\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

مفيش ثابت يحول row للتاني. كل معادلة بتقول حاجة مختلفة. الـ rows **linearly independent**، والـ matrix non-singular.

الـ chart اللي تحت بيرسم الـ rows كأسهم: الـ rows الـ dependent واقعة على نفس الخط اللي بيعدي من الـ origin، والـ independent بتشاور في اتجاهات مختلفة فعلاً.

![](../Charts/chart-linear-dependence.png)

نفس التعريفات تنطبق على الـ columns، والاتنين بيحددوا الـ singularity.

## Matrices أكبر: combinations مش مضاعفات بس

مع rows أكتر، row ممكن يعتمد على كذا row تانيين مرة واحدة. **Linear combination** للـ rows يعني تضرب كل row في رقم وتجمعهم.

**مثال 1.** System $a = 1$ و $b = 2$ و $a + b = 3$ (لاحظ $c$ مش ظاهرة أصلاً). المعادلة التالتة مجموع أول معادلتين: $(a + 0b + 0c) + (0a + b + 0c) = a + b + 0c$. ونفس الكلام للـ matrix:

$$\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & 0 \end{pmatrix}
\qquad \text{row 3} = \text{row 1} + \text{row 2}$$

Rows linearly dependent ← singular.

**مثال 2.** الـ matrix اللي rows بتاعتها $(1,1,1)$ و $(2,2,2)$ و $(3,3,3)$. علاقات كتير: row 1 + row 2 = row 3، و row 2 = 2 × row 1، و row 3 = 3 × row 1. Dependent جداً ← singular.

**مثال 3 (أخفى).** الـ matrix اللي rows بتاعتها $(1,1,1)$ و $(1,1,2)$ و $(1,1,3)$. مفيش row مضاعف للتاني، بس row 2 هو متوسط row 1 و row 3:

$$\frac{\text{row 1} + \text{row 3}}{2} = \frac{(2, 2, 4)}{2} = (1, 1, 2) = \text{row 2}$$

فالـ rows لسه linearly dependent ← singular. الـ dependence عن الـ combinations، مش المضاعفات بس — ده الفخ اللي تخلي بالك منه.

**المقابل.** Matrix الفاكهة اللي rows بتاعتها $(1,1,1)$ و $(1,2,1)$ و $(1,1,2)$ مفيهاش أي علاقات: مفيش row عبارة عن linear combination للاتنين التانيين. Rows independent ← non-singular. التحقق من "مفيش علاقة" بالعين صعب؛ طرق لكده جاية قريب (الـ determinant الفيديو الجاي، و row operations بعدين).

## إجابات الـ quiz

الـ transcript بيقول العلاقات اللي اتلاقت، مش الـ matrices نفسها:

1. $3 \times \text{row 1} + 2 \times \text{row 2} = \text{row 3}$ ← dependent، singular.
2. $\text{row 1} - \text{row 2} = \text{row 3}$ ← dependent، singular.
3. مفيش علاقات (مثلاً الـ 1 اللي في أقصى الشمال في row 1 مش ممكن يتبني من row 2 و 3) ← independent، non-singular.
4. $2 \times \text{row 1} = \text{row 3}$ ← dependent، singular.

قاعدة عامة لـ square matrix: rows linearly dependent $\iff$ singular؛ و rows linearly independent $\iff$ non-singular. في الكود، `np.linalg.matrix_rank` بيعد الـ rows الـ independent — لو الـ rank أقل من عدد الـ rows، يبقوا dependent. `week01_code.py` بيعمل الاختبار ده على كل matrix في النوت دي.
