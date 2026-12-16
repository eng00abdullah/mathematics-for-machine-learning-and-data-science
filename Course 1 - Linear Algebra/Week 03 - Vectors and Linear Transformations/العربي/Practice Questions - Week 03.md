# Practice Questions - Week 03

جرّب كل سؤال قبل ما تفتح الإجابة.

**1.** لو $v = (4, 3)$، هات L1 norm و L2 norm والزاوية مع المحور الأفقي.

<details><summary>الإجابة</summary>

L1 يساوي $|4| + |3| = 7$. L2 يساوي $\sqrt{4^2 + 3^2} = 5$. $\theta = \arctan(3/4) \approx 36.87^\circ$.

</details>

**2.** احسب $(4, 1) + (1, 3)$ و $(4, 1) - (1, 3)$. إيه الصورة الهندسية للمجموع؟

<details><summary>الإجابة</summary>

المجموع $(5, 4)$ والفرق $(3, -2)$. المجموع هو قطر الـ parallelogram اللي بيتكون من الـ vectorين.

</details>

**3.** المسافة بين $(1, 5)$ و $(6, 2)$ كام في L1 وكام في L2؟

<details><summary>الإجابة</summary>

الفرق $(-5, 3)$. L1 يساوي $5 + 3 = 8$. L2 يساوي $\sqrt{25 + 9} = \sqrt{34} \approx 5.83$.

</details>

**4.** $3 \cdot (1, 2)$ و $-2 \cdot (1, 2)$ شكلهم الهندسي إيه؟

<details><summary>الإجابة</summary>

$(3, 6)$: نفس الاتجاه ومشدود بمعامل 3. $(-2, -4)$: مشدود بمعامل 2 ومقلوب حوالين نقطة الأصل.

</details>

**5.** احسب dot product الـ $(2, 4, 1)$ و $(3, 5, 2)$.

<details><summary>الإجابة</summary>

$2\cdot3 + 4\cdot5 + 1\cdot2 = 6 + 20 + 2 = 28$.

</details>

**6.** أثبت إن $(-1, 3)$ و $(6, 2)$ orthogonal. $(6,2) \cdot (2,4)$ بكام وإشارتها بتقولك إيه؟

<details><summary>الإجابة</summary>

$(-1)(6) + (3)(2) = 0$، فهما متعامدين. $(6,2)\cdot(2,4) = 20 > 0$، فالزاوية بينهم حادة (هي $45^\circ$) وهم في نفس الناحية.

</details>

**7.** لو $\|u\| = 5$ و $\|v\| = 2$ والزاوية بينهم $60^\circ$، $u \cdot v$ بكام؟

<details><summary>الإجابة</summary>

$u \cdot v = \|u\|\|v\|\cos\theta = 5 \cdot 2 \cdot 0.5 = 5$.

</details>

**8.** اكتب الـ system اللي هو $a + b + c = 10$ و $a + 2b + c = 15$ و $a + b + 2c = 12$ كـ matrix في vector، وادي الحل.

<details><summary>الإجابة</summary>

$\begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}\begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 10 \\ 15 \\ 12 \end{bmatrix}$، والحل $(a,b,c) = (3,5,2)$.

</details>

**9.** Matrix أبعادها $4 \times 3$ بتضرب في vector. طول الـ vector لازم يبقى كام، وطول النتيجة كام؟

<details><summary>الإجابة</summary>

طول الـ vector لازم يبقى 3 (columns الـ matrix)، وطول النتيجة 4 (rows الـ matrix).

</details>

**10.** لو $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$، النقط $(1,0)$ و $(0,1)$ و $(1,1)$ و $(-2,3)$ رايحة فين؟

<details><summary>الإجابة</summary>

$(3,1)$ و $(1,2)$ و $(4,3)$ و $(-3,4)$. أول اتنين هم columns الـ $A$.

</details>

**11.** Transformation بتبعت $(1,0) \to (3,-1)$ و $(0,1) \to (2,3)$. الـ matrix بتاعتها إيه، و $(1,1)$ رايحة فين؟

<details><summary>الإجابة</summary>

الـ columns هي الصور: $A = \begin{bmatrix} 3 & 2 \\ -1 & 3 \end{bmatrix}$. و $(1,1) \to (3,-1) + (2,3) = (5,2)$.

</details>

**12.** لو $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ و $B = \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$، احسب $BA$ و $AB$. أنهي واحدة معناها "طبّق $A$ الأول وبعدين $B$"؟

<details><summary>الإجابة</summary>

$BA = \begin{bmatrix} 5 & 0 \\ 2 & 4 \end{bmatrix}$ و $AB = \begin{bmatrix} 6 & -1 \\ 2 & 3 \end{bmatrix}$. $BA$ معناها $A$ الأول، عشان $(BA)x = B(Ax)$. وهم مختلفين، فالترتيب بيفرق.

</details>

**13.** هات $A^{-1}$ لو $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ واتأكد منها. هل $S = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ ليها inverse؟

<details><summary>الإجابة</summary>

$A^{-1} = \frac{1}{5}\begin{bmatrix} 2 & -1 \\ -1 & 3 \end{bmatrix}$، و $AA^{-1} = I$. $\det(S) = 4 - 4 = 0$، فـ $S$ singular وملهاش inverse.

</details>

**14.** Spam classifier بيستخدم weights $(1,1)$ لكلمتي lottery و win، مع bias $b = -1.5$. صنّف الإيميلين $(2,1)$ و $(0,1)$، واشرح ليه نفس الإعداد بيحسب AND.

<details><summary>الإجابة</summary>

الـ scores مع الـ bias: $2 + 1 - 1.5 = 1.5 > 0$، فهو spam. و $0 + 1 - 1.5 = -0.5 < 0$، فمش spam. بالنسبة لمدخلات AND اللي هي $(0,0), (0,1), (1,0), (1,1)$ الـ scores هي $-1.5, -0.5, -0.5, 0.5$، فبس $(1,1)$ موجبة، وده AND بالظبط.

</details>
