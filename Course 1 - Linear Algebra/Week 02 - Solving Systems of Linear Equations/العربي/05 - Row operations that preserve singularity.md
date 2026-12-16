# Row operations بتحافظ على الـ singularity

العمليات اللي كنت بتعملها على المعادلات بتبقى row operations على المصفوفة. هما تلاتة، والخاصية المهمة إنهم بيحافظوا على الـ singularity: المصفوفة الـ singular بتفضل singular، والـ non-singular بتفضل non-singular. عشان كده اختزال الصفوف آمن — المصفوفة المختزلة بتقول الحقيقة عن الأصلية.

اشتغل على $\begin{bmatrix} 5 & 1 \\ 4 & 3 \end{bmatrix}$، الـ determinant بتاعها $5 \cdot 3 - 1 \cdot 4 = 11 \ne 0$، فهي non-singular.

## 1. تبديل صفين

$$\begin{bmatrix} 4 & 3 \\ 5 & 1 \end{bmatrix}, \qquad \det = 4 \cdot 1 - 3 \cdot 5 = -11.$$

تبديل الصفوف بيعكس إشارة الـ determinant. الصفر بيفضل صفر، وغير الصفر بيفضل غير صفر.

## 2. ضرب صف في ثابت غير صفر

اضرب الصف الأول في 10:

$$\begin{bmatrix} 50 & 10 \\ 4 & 3 \end{bmatrix}, \qquad \det = 50 \cdot 3 - 10 \cdot 4 = 110 = 10 \times 11.$$

الـ determinant بيضرب في نفس الثابت، لأن كل حاصل ضرب قطري فيه عنصر واحد بالظبط من الصف ده. الثابت لازم يبقى غير صفر — الضرب في صفر هيدمر المعلومة وممكن يحوّل مصفوفة non-singular لـ singular.

## 3. جمع مضاعف صف على صف تاني

اجمع الصف الأول على التاني وحط الناتج في الصف الأول ($5+4=9$ و $1+3=4$):

$$\begin{bmatrix} 9 & 4 \\ 4 & 3 \end{bmatrix}, \qquad \det = 9 \cdot 3 - 4 \cdot 4 = 11.$$

الـ determinant مش بيتغير خالص. (البرهان في مصادر الكورس؛ في حالة $2 \times 2$ ممكن تفكها بنفسك وتشوف الحدود الزيادة بتتلغي.)

الصورة اللي تحت بتجمع الأربع قيم للـ determinant: $11$ و $-11$ و $110$ و $11$. القيمة بتتغير، بس عمرها ما بتعدي بين الصفر وغير الصفر.

![](../Charts/chart-row-operations-determinant.png)

ملخص التأثير على الـ determinant: تبديل $\Rightarrow$ الإشارة بتتعكس؛ ضرب صف في $k \ne 0$ $\Rightarrow$ الـ determinant بيضرب في $k$؛ جمع مضاعف صف على صف تاني $\Rightarrow$ الـ determinant ثابت. في التلات حالات، الـ singular بيفضل singular والـ non-singular بيفضل non-singular.
