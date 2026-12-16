# PCA - Mathematical Formulation

الوصفة الكاملة، لبيانات فيها $n$ observations و (في مثال المحاضرة) 5 features، والتقليل من 5 أبعاد لبُعدين. بتشتغل بنفس الطريقة مع أي أرقام.

1. ابنِ الـ data matrix اللي اسمها $X$: $n$ صف (observations) و 5 أعمدة (features اسمهم $x_1, \dots, x_5$).
2. اعملها centring: اطرح mean كل عمود، فيطلع $X - \mu$.
3. الـ covariance matrix: $C = \frac{1}{n-1}(X-\mu)^T (X-\mu)$، وهي symmetric matrix مقاس $5 \times 5$.
4. لاقي الـ eigenvalues والـ eigenvectors بتاعة $C$ ورتبهم بالـ eigenvalue، الأكبر الأول.
5. ابنِ الـ projection matrix اللي اسمها $V$ من أكبر eigenvectorين، كل واحد مقسوم على الـ norm بتاعه فطوله يبقى واحد. $V$ مقاسها $5 \times 2$.
6. اعمل projection: $X_{PCA} = (X - \mu) V$، وهي dataset مقاس $n \times 2$. نفس الصفوف، عمودين بدل 5.

> ملحوظة: المحاضرة بتقول "رتبهم من الأصغر للأكبر" وبعدين خلي "الزوجين الأول والتاني". ده هيخلي الاتجاهين اللي variance بتاعهم أصغر، وهو عكس الـ PCA بالظبط. رتب من الأكبر للأصغر وخلي أكبر أزواج، زي خطوة 4 اللي فوق. وبتكرر برضه "مضروبة في الـ norm بتاعها" والمقصود مقسومة على الـ norm بتاعها.

عدد الـ components اللي تخليه اختيارك. دليل شائع هو الـ explained variance ratio، وهو $\lambda_i / \sum_j \lambda_j$: خلي components كفاية توصل بيها ل، قول، 90% أو 95% من الـ variance الكلي.

الرسم ده بيوريك الـ explained variance للـ covariance matrix بتاعة المحاضرة $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$، حيث PC1 لوحده بيحافظ على 91.7%.

![](../Charts/chart-explained-variance.png)

نقطة عملية المحاضرة مش بتغطيها: الـ PCA حساس لمقياس الـ features. لو feature متقاس بالآلاف والتاني بالكسور، الكبير هيسيطر على الـ covariance. في الشغل الحقيقي غالبًا بتعمل standardisation للـ features (تطرح الـ mean وتقسم على الـ standard deviation) قبل الـ PCA، إلا لو المقاييس الأصلية ليها معنى.
