# Determinants of Inverses

لأي invertible matrix:

$$\det(A^{-1}) = \frac{1}{\det(A)}$$

أمثلة المحاضرة: الـ matrix المعتادة $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ والـ $\det A = 5$، والـ inverse بتاعها $A^{-1} = \begin{pmatrix} 0.4 & -0.2 \\ -0.2 & 0.6 \end{pmatrix}$ والـ determinant بتاعه $0.2 = \frac{1}{5}$. ومثال تاني في المحاضرة الـ determinant بتاعه 8، والـ inverse بتاعه determinant يساوي $0.125 = \frac{1}{8}$. والـ singular matrix اللي فاتت determinant بتاعها صفر ومفيش ليها inverse أصلًا، وده ماشي مع القاعدة: الصفر ملوش مقلوب.

## الإثبات في سطرين

استخدم قاعدة الضرب مع $B = A^{-1}$:

$$\det(A)\,\det(A^{-1}) = \det(AA^{-1}) = \det(I) = 1$$

فبالتالي $\det(A^{-1}) = 1/\det(A)$. والـ determinant بتاع الـ identity يساوي 1 لأن الـ identity مش بتغير المساحات خالص (في $2 \times 2$: $1 \cdot 1 - 0 \cdot 0 = 1$، وهو 1 في أي حجم).

هندسيًا برضه منطقي: لو $A$ بتكبّر المساحات 5 مرات، فإلغاء تأثيرها بـ $A^{-1}$ لازم يصغّر المساحات بمعامل $\frac{1}{5}$.
