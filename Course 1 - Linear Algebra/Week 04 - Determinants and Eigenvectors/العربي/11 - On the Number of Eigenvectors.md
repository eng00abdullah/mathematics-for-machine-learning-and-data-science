# On the Number of Eigenvectors

الـ matrix مقاس $3 \times 3$ مش دايمًا ليها تلات اتجاهات eigenvectors. ده بيعتمد على الـ eigenvalues المتكررة وعلى هل كل eigenvalue متكررة لسه بتدي اتجاهات مستقلة كفاية ولا لأ.

## eigenvalue متكررة، ولسه تمام

$$A = \begin{pmatrix} 2 & 0 & 0 \\ -1 & 4 & -0.5 \\ 0 & 0 & 2 \end{pmatrix}$$

الـ characteristic polynomial هو $(2-\lambda)^2 (4-\lambda)$، فالـ eigenvalues هي 4 و 2 و 2. حل $Av = \lambda v$:

- $\lambda = 4$: الاتجاه $(0,1,0)$.
- $\lambda = 2$: الشرط الوحيد هو $x_1 = 2x_2 - 0.5x_3$، و $x_2, x_3$ أحرار. اختيار $(x_2, x_3) = (1,0)$ بيدي $(2,1,0)$، و $(1,2)$ بيدي $(1,1,2)$. اتجاهين مختلفين فعلًا.

ففيه تلات اتجاهات eigenvectors في المجمل والـ eigenbasis موجودة، رغم الـ eigenvalue المتكررة.

## غيّر قيمة واحدة والدنيا تبوظ

غيّر القيمة اللي تحت على الشمال من 0 لـ 4:

$$A = \begin{pmatrix} 2 & 0 & 0 \\ -1 & 4 & -0.5 \\ 4 & 0 & 2 \end{pmatrix}$$

نفس الـ characteristic polynomial، نفس الـ eigenvalues 4 و 2 و 2. بس دلوقتي $\lambda = 2$ بتفرض $x_1 = 0$ و $x_3 = 4x_2$، فكل eigenvector مضاعف لـ $(0,1,4)$: اتجاه واحد بس. ومع $(0,1,0)$ بتاعة $\lambda = 4$ دول اتجاهين بس، مش كفاية يعملوا span للـ 3D space، فمفيش eigenbasis. الـ matrix دي اسمها defective.

> ملحوظة: المحاضرة بتعبّر عن ده بإن "الـ eigenvalue 2 اللي ملهاش eigenvector مرتبط بيها". الأدق إن $\lambda = 2$ ليها eigenvectors فعلًا، بس اتجاه واحد بس، بينما هي ظاهرة مرتين في الـ characteristic polynomial. اللي ناقص هو اتجاه مستقل تاني.

## ملخص الاحتمالات

- $2 \times 2$: eigenvalues مختلفة دايمًا بتدي اتجاهين. eigenvalues متساوية بتدي اتجاه أو اتجاهين.
- $3 \times 3$: تلات eigenvalues مختلفة دايمًا بتدي 3 اتجاهات. eigenvalue واحدة متكررة مرتين بتدي اتجاهين أو 3. eigenvalue واحدة متكررة تلات مرات بتدي من اتجاه لـ 3 اتجاهات.

في `week04_code.py` ده بيتأكد بعدّ الـ dimension بتاع كل eigenspace، وهو $n - \text{rank}(A - \lambda I)$: في الـ matrix الأولى $\lambda = 2$ الـ dimension بتاعها 2، وفي التانية 1 بس.

الخبر الحلو للـ PCA: الـ covariance matrices symmetric، والـ symmetric matrices دايمًا ليها مجموعة كاملة من الـ orthogonal eigenvectors، فالمشكلة دي عمرها ما بتحصل هناك.
