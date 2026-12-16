# Cheat Sheet - Week 04

الـ determinants والـ eigenvectors والـ PCA في صفحة واحدة.

## الـ singularity والـ rank والـ determinant

- الـ image بتاع transformation هو الجزء اللي بتغطيه من الـ space. الـ non-singular معناها الـ image هو الـ space كله.
- الـ rank هو dimension الـ image. plane لـ plane: rank يساوي 2. plane لخط: rank يساوي 1. plane لنقطة: rank يساوي 0.
- الـ determinant هو مساحة صورة الـ unit square بالإشارة (حجم في 3D). $|\det A|$ هو عامل تكبير المساحة؛ والإشارة هي الـ orientation (سالب يعني اتقلبت).
- $\det A = 0$ بالظبط لما $A$ تبقى singular.
- $\det(AB) = \det(A)\det(B)$. عامل واحد singular بيخلي الضرب كله singular.
- $\det(A^{-1}) = 1/\det(A)$، و $\det(I) = 1$.
- في $2 \times 2$: $\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$.

## الـ basis والـ span

- الـ span هو كل الـ linear combinations بتاعة الـ vectors. vector واحد: خط. vectorين مش parallel: الـ plane.
- linearly independent يعني مفيش vector تركيبة من الباقيين. vectors أكتر من الـ dimension دايمًا يعني dependent.
- الـ basis بتعمل span للـ space وهي linearly independent (أصغر spanning set). عدد vectors الـ basis يساوي الـ dimension.

## الـ eigenvalues والـ eigenvectors

- $Av = \lambda v$ مع $v \ne 0$. الاتجاه محفوظ، ومعامل الـ stretch هو $\lambda$. أي مضاعف لـ $v$ بيشتغل برضه.
- لاقي الـ eigenvalues من $\det(A - \lambda I) = 0$ (الـ characteristic polynomial)، وبعدين حل $Av = \lambda v$ لكل واحدة.
- الـ square matrices بس ليها eigenvalues. الـ eigenvalues الحقيقية مش مضمونة عمومًا (الدوران)، بس الـ symmetric matrices دايمًا ليها eigenvalues حقيقية و eigenvectors orthogonal.
- eigenvalue متكررة ممكن تدي اتجاهات مستقلة أقل من عدد تكرارها (defective matrix، مفيش eigenbasis). eigenvalues مختلفة دايمًا بتدي اتجاهات مستقلة.
- الـ eigenbasis: basis من الـ eigenvectors؛ في الـ basis دي $A$ مجرد stretches منفصلة. بتتكتب كـ matrix كل عمود فيها eigenvector.

## الـ projection

- اعمل projection للبيانات $A$ على اتجاهات طولها واحد في أعمدة $V$: $A_p = AV$. اقسم كل اتجاه على الـ norm بتاعه الأول.
- إحداثي نقطة بعد projection على unit direction اسمه $u$ هو الـ dot product مع $u$.

## الـ variance والـ covariance والـ covariance matrix

- الـ mean هو $\mu_x = \frac{1}{n}\sum x_i$. اعمل centring للبيانات بطرح الـ column means.
- الـ variance: $\text{var}(x) = \frac{1}{n-1}\sum (x_i - \mu_x)^2$ (الـ spread، بوحدات مربعة).
- الـ covariance: $\text{cov}(x,y) = \frac{1}{n-1}\sum (x_i - \mu_x)(y_i - \mu_y)$. موجب يعني بيطلعوا مع بعض، سالب يعني عكس بعض، قريب من الصفر يعني مفيش اتجاه خطي.
- $|\text{cov}(x,y)| \le \sqrt{\text{var}(x)\,\text{var}(y)}$.
- الـ covariance matrix: variances على الـ diagonal، covariances براها، وهي symmetric.
  $$C = \frac{1}{n-1}(X-\mu)^T (X-\mu)$$

## الـ PCA

1. اعمل centring للبيانات: $X_c = X - \mu$.
2. الـ covariance matrix: $C = \frac{1}{n-1} X_c^T X_c$.
3. اعمل eigen-decomposition لـ $C$، ورتب الـ eigenvalues من الأكبر للأصغر.
4. خلي أكبر $k$ eigenvectors كأعمدة طولها واحد في $V$.
5. اعمل projection: $X_{PCA} = X_c V$ (نفس الصفوف، $k$ عمود).

- الـ eigenvalue اللي هو $\lambda_i$ يساوي الـ variance على الـ component رقم $i$. الـ explained variance ratio يساوي $\lambda_i / \sum_j \lambda_j$.
- variance البيانات بعد projection على unit vector اسمه $u$ هو $u^T C u$، وبيبقى أكبر ما يمكن عند أكبر eigenvector.
- اعمل standardisation للـ features الأول لو مقاييسها مختلفة كتير.

## الـ discrete dynamical systems

- $x_{k+1} = P x_k$. الـ Markov matrix: خانات غير سالبة، والأعمدة مجموعها 1.
- الـ equilibrium بيحقق $Px = x$: يعني eigenvector والـ eigenvalue بتاعه 1.
- الوصول لـ equilibrium واحد من أي بداية محتاج chain تبقى regular (قوة ما من $P$ كلها موجبة)؛ ساعتها الـ eigenvalues التانية $|\lambda| < 1$ وبتموت.

## أرقام المحاضرة اللي تفتكرها

- $\begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$: det يساوي 5، و det الـ inverse يساوي 0.2.
- $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$: $\lambda = 2$ و $v = (1,0)$؛ $\lambda = 3$ و $v = (1,1)$.
- $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$: $\lambda = 11$ و $v = (2,1)$؛ $\lambda = 1$ و $v = (-1,2)$. كـ covariance matrix، PC1 بيحافظ على $11/12 \approx 91.7\%$ من الـ variance.
- equilibrium سلسلة جو Markov: $(2/3,\ 2/9,\ 1/9)$.
