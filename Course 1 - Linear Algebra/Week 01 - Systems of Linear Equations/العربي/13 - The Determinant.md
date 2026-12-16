# 13 - The Determinant

أسرع اختبار للـ singularity: الـ **determinant**. هو صيغة بترجع 0 بالضبط لما الـ matrix تبقى singular، ورقم غير الصفر لما تبقى non-singular.

## $ad - bc$ جت منين

خد matrix $2 \times 2$

$$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$

هي singular لما row يبقى مضاعف للتاني: فيه $k$ بحيث $ak = c$ و $bk = d$. ده معناه $\frac{c}{a} = \frac{d}{b} = k$، وده بيترتب لـ $ad = bc$، يعني

$$\det(A) = ad - bc = 0$$

فعرف الـ determinant إنه $\det(A) = ad - bc$: حاصل ضرب الـ main diagonal ناقص حاصل ضرب الـ anti-diagonal. ببنائه، هو صفر بالضبط للـ matrices الـ singular.

> تصحيح صغير: خطوة $\frac{c}{a} = \frac{d}{b}$ بتفترض بهدوء إن $a$ و $b$ مش صفر. النتيجة لسه صح في كل الحالات — $ad - bc = 0$ هو الاختبار الصح حتى لو فيه عناصر بصفر (مثلاً row كله أصفار بيدي determinant صفر، و row الأصفار أكيد dependent). بس متقسمش على عناصر ممكن تبقى صفر وانت بتعمل ده بإيدك.

أمثلة من القصة اللي ماشية معانا:

$$\det\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} = 1 \cdot 2 - 1 \cdot 1 = 1 \ne 0 \quad \text{(non-singular)}$$

$$\det\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix} = 1 \cdot 2 - 2 \cdot 1 = 0 \quad \text{(singular)}$$

Determinants الـ non-singular مش لازم تبقى 1 — بس غير الصفر.

هندسياً، $|\det|$ هو مساحة الـ parallelogram اللي الـ rows الاتنين بيشدوه. الـ chart اللي تحت بيعرض الـ matrices الاتنين اللي فوق: مساحة 1 للـ non-singular، و parallelogram منهار مساحته 0 للـ singular، اللي rows بتاعته واقعة على نفس الخط.

![](../Charts/chart-determinant-area.png)

## Quiz

$$\det\begin{pmatrix} 5 & 1 \\ -1 & 3 \end{pmatrix} = 5 \cdot 3 - 1 \cdot (-1) = 15 + 1 = 16 \ne 0 \quad \text{(non-singular)}$$

$$\det\begin{pmatrix} 2 & -1 \\ -6 & 3 \end{pmatrix} = 2 \cdot 3 - (-1)(-6) = 6 - 6 = 0 \quad \text{(singular)}$$

خلي بالك من الإشارات: طرح حاصل ضرب سالبين هو مكان الغلطات.

## Determinant الـ $3 \times 3$ (قاعدة Sarrus)

نفس الفكرة بـ diagonals أكتر. اجمع حواصل ضرب الـ diagonals التلاتة اللي نازلة يمين (وبتلف حوالين الـ matrix لما diagonal يخرج بره الحافة)، واطرح حواصل ضرب الـ diagonals التلاتة اللي نازلة شمال.

لـ matrix الفاكهة:

$$\det\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}
= \underbrace{1 \cdot 2 \cdot 2}_{4} + \underbrace{1 \cdot 1 \cdot 1}_{1} + \underbrace{1 \cdot 1 \cdot 1}_{1}
- \underbrace{1 \cdot 2 \cdot 1}_{2} - \underbrace{1 \cdot 1 \cdot 1}_{1} - \underbrace{1 \cdot 1 \cdot 2}_{2}
= 4 + 1 + 1 - 2 - 1 - 2 = 1$$

غير الصفر، فـ non-singular — مطابق لكل اللي نعرفه عن الـ system ده.

> تصحيح مهم: حيلة الـ diagonals اللي بتلف (قاعدة Sarrus) بتشتغل **لـ $3 \times 3$ بس**. مش بتعمم لـ $4 \times 4$ وأكبر، رغم إن المحاضرة بتخليها تبان "نفس الحاجة بـ diagonals أكتر". للـ matrices الأكبر، استخدم row operations (جاية بعدين) أو `np.linalg.det`.

الـ quiz بيعيد استخدام الـ matrices الأربعة من quiz الـ dependence: determinants تساوي $0$ و $0$ و $6$ و $0$ — singular و singular و non-singular و singular، مطابقة بالضبط لإجابات الـ dependence.

## اختصار: triangular matrices

الـ matrix اللي determinant بتاعها 6 كانت upper triangular (كل اللي تحت الـ main diagonal أصفار)، وقطرها $1, 2, 3$. كل حد في Sarrus غير حاصل ضرب الـ main diagonal فيه صفر من تحت القطر، فـ

$$\det = 1 \cdot 2 \cdot 3 = 6$$

عموماً، للـ triangular matrix الـ determinant هو حاصل ضرب عناصر القطر بس. وممكن لسه تبقى singular: لو عنصر قطري صفر، مثلاً قطر $1, 2, 0$، الـ determinant يساوي $1 \cdot 2 \cdot 0 = 0$.

## نهاية الأسبوع

بعد كده فيه NumPy labs اتنين مش متدرجين (أساسيات NumPy والـ arrays، وبعدين تمثيل ورسم systems of equations)، وبعدين الـ graded quiz على الأسبوع كله. `week01_code.py` في الفولدر ده بيغطي نفس الأرضية: حل الأنظمة، والـ determinants، واختبارات singularity والـ dependence.
