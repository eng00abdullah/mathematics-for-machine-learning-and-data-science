# Practice Questions - Week 04

جرّب كل سؤال قبل ما تفتح الإجابة.

**Q1.** transformation بتبعت الـ plane كله على خط. الـ rank بتاعها كام، وهل هي singular؟

<details>
<summary>الإجابة</summary>

الـ rank يساوي 1، لأن الـ image خط والـ dimension بتاعه 1. وهي singular: الـ image مش الـ plane كله، والـ determinant بتاعها صفر.
</details>

**Q2.** لـ $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$، مساحة صورة منطقة مساحتها الأصلية 4 تبقى كام؟

<details>
<summary>الإجابة</summary>

$\det A = 5$، فكل المساحات بتتضرب في 5. الصورة مساحتها $4 \cdot 5 = 20$.
</details>

**Q3.** $\det \begin{pmatrix} 1 & 3 \\ 2 & 1 \end{pmatrix}$ يساوي كام، والإشارة معناها إيه؟

<details>
<summary>الإجابة</summary>

$1 \cdot 1 - 3 \cdot 2 = -5$. المساحات بتتكبر بمعامل 5، والإشارة السالبة معناها الـ orientation اتقلبت (الـ column vector التاني clockwise من الأول). الـ matrix لسه non-singular لأن الـ determinant مش صفر.
</details>

**Q4.** لو $\det A = 5$ و $\det B = 3$، لاقي $\det(AB)$ و $\det(A^{-1})$.

<details>
<summary>الإجابة</summary>

$\det(AB) = 5 \cdot 3 = 15$. و $\det(A^{-1}) = 1/5 = 0.2$.
</details>

**Q5.** $A$ non-singular و $B$ singular. هل $AB$ أو $BA$ ممكن تبقى non-singular؟

<details>
<summary>الإجابة</summary>

لأ. $\det(AB) = \det(A)\det(B) = \det(A) \cdot 0 = 0$، ونفس الكلام لـ $BA$. خطوة واحدة وقّعت الـ space مش هتتصلح.
</details>

**Q6.** هل الـ vectors اللي هما $(1,1)$ و $(2,2)$ يعملوا basis للـ plane؟ بيعملوا span لإيه؟ وهل هما basis للي بيعملوا span ليه؟

<details>
<summary>الإجابة</summary>

مش basis للـ plane: هما parallel، فبيعلموا span للخط $y = x$ بس. ومش basis للخط ده برضه، لأن أي واحد فيهم لوحده أصلًا بيعمل span ليه؛ الـ basis لازم تبقى أصغر ما يمكن (linearly independent).
</details>

**Q7.** مع $v_1 = (-1,1)$ و $v_2 = (2,1)$ و $v_3 = (-5,3)$، ورّي إن المجموعة linearly dependent.

<details>
<summary>الإجابة</summary>

حل $v_3 = \alpha v_1 + \beta v_2$: $-\alpha + 2\beta = -5$ و $\alpha + \beta = 3$، فيطلع $\beta = -2/3$ و $\alpha = 11/3$. بما إن $v_3$ تركيبة من الباقيين، المجموعة dependent. ده بيحصل دايمًا مع 3 vectors في الـ plane.
</details>

**Q8.** لـ $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$، اتأكد هل $(1,1)$ و $(-1,2)$ eigenvectors ولا لأ.

<details>
<summary>الإجابة</summary>

$A(1,1) = (3,3) = 3(1,1)$، فأيوه، eigenvalue يساوي 3. و $A(-1,2) = (0,6)$، مش مضاعف لـ $(-1,2)$، فلأ.
</details>

**Q9.** لاقي الـ eigenvalues بتاعة $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$ باستخدام الـ characteristic polynomial.

<details>
<summary>الإجابة</summary>

$\det \begin{pmatrix} 9-\lambda & 4 \\ 4 & 3-\lambda \end{pmatrix} = \lambda^2 - 12\lambda + 11 = (\lambda-11)(\lambda-1)$، فـ $\lambda = 11$ و $\lambda = 1$ (والـ eigenvectors هما $(2,1)$ و $(-1,2)$).
</details>

**Q10.** matrix مقاس $3 \times 3$ الـ eigenvalues بتاعتها 4 و 2 و 2 بس ليها اتجاه eigenvector واحد بس لـ $\lambda = 2$. هل ليها eigenbasis؟ و matrix زي دي اسمها إيه؟

<details>
<summary>الإجابة</summary>

لأ. ليها اتجاهين eigenvectors مستقلين بس في المجمل، مش كفاية يعملوا span للـ 3D space. اسمها defective. (ده مش بيحصل مع الـ symmetric matrices.)
</details>

**Q11.** اعمل projection للنقطة $(1.2, 1.6)$ على الخط $y = x$. ادي إحداثيها على الخط.

<details>
<summary>الإجابة</summary>

الـ unit direction هو $u = (1,1)/\sqrt{2}$. الإحداثي يساوي $(1.2 + 1.6)/\sqrt{2} = 2.8/\sqrt{2} \approx 1.9799$.
</details>

**Q12.** dataset فيها $\text{var}(x) = 3$ و $\text{var}(y) = 1$. زميلك بيقول $\text{cov}(x,y) = 2$. هل ده ممكن؟

<details>
<summary>الإجابة</summary>

لأ. $|\text{cov}(x,y)| \le \sqrt{\text{var}(x)\,\text{var}(y)} = \sqrt{3} \approx 1.73$، فـ covariance يساوي 2 مستحيل مع الـ variances دي.
</details>

**Q13.** covariance matrix الـ eigenvalues بتاعتها 11 و 1. لو عملت PCA وخليت PC1 بس، هتحافظ على قد إيه من الـ variance الكلي؟ وهتعمل projection على أي eigenvector لو $C = \begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$؟

<details>
<summary>الإجابة</summary>

$11/(11+1) = 11/12 \approx 91.7\%$. اعمل projection على الـ eigenvector بتاع $\lambda = 11$، وهو الاتجاه $(2,1)$ (متظبط لطول واحد).
</details>

**Q14.** للـ weather Markov matrix اللي هي $P = \begin{pmatrix} 0.80 & 0.45 & 0.30 \\ 0.15 & 0.35 & 0.40 \\ 0.05 & 0.20 & 0.30 \end{pmatrix}$، النهاردة غائم. احتمالات بكرة إيه، والـ equilibrium على المدى الطويل إيه؟

<details>
<summary>الإجابة</summary>

بكرة هو العمود التاني: مشمس 0.45، غائم 0.35، ممطر 0.20. والـ equilibrium هو الـ eigenvector اللي الـ eigenvalue بتاعه 1: $(2/3,\ 2/9,\ 1/9) \approx (0.667,\ 0.222,\ 0.111)$.
</details>
