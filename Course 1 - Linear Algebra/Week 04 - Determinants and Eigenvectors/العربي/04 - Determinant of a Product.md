# Determinant of a Product

القاعدة بسيطة على الآخر:

$$\det(AB) = \det(A)\,\det(B)$$

مثال المحاضرة: $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ والـ $\det A = 5$، و $B = \begin{pmatrix} 1 & 1 \\ -2 & 1 \end{pmatrix}$ والـ $\det B = 1 \cdot 1 - 1 \cdot (-2) = 3$. وحاصل ضربهم:

$$AB = \begin{pmatrix} 1 & 4 \\ -3 & 3 \end{pmatrix}, \qquad \det(AB) = 1 \cdot 3 - 4 \cdot (-3) = 15 = 5 \cdot 3$$

## ليه ده منطقي هندسيًا

الـ determinant هو عامل تكبير المساحة. $A$ بتضرب كل مساحة في 5 و $B$ بتضرب كل مساحة في 3، فعملهم ورا بعض بيضرب المساحات في $5 \cdot 3 = 15$. الـ unit square اللي مساحته 1 بيبقى في الآخر parallelogram مساحته 15، وده بالظبط $\det(AB)$.

ده أسهل بكتير في الحفظ من فك الضرب جبريًا، وبيشتغل مع square matrices بأي حجم.

## عامل singular بيبوّظ الضرب كله

سؤال المحاضرة: طب ضرب singular في non-singular، بأي ترتيب؟ بما إن الـ singular الـ determinant بتاعها صفر:

$$\det(AB) = \det(A) \cdot 0 = 0$$

فالناتج دايمًا singular. هندسيًا، واحدة من الخطوات وقّعت الـ plane على خط (المساحة اتضربت في صفر)، ومفيش خطوة بعدها تقدر ترجع اللي وقع. زي الأرقام بالظبط: أي حاجة في صفر بصفر.
