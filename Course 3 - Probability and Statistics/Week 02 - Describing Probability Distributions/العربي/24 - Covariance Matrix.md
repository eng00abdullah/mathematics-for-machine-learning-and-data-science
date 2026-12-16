# 24 - Covariance Matrix

مع كذا متغير، اجمع كل الـ variances والـ covariances الزوجية في مصفوفة واحدة. لمتغيرات $X_1, \ldots, X_n$ الـ **covariance matrix** اللي هي $\Sigma$ فيها:

$$\Sigma_{ij} = \mathrm{Cov}(X_i, X_j)$$

Variances على القطر ($\mathrm{Cov}(X_i, X_i) = \mathrm{Var}(X_i)$)، covariances بره القطر. دايماً symmetric، لأن $\mathrm{Cov}(X_i, X_j) = \mathrm{Cov}(X_j, X_i)$. خمس متغيرات بيدوا مصفوفة $5 \times 5$ فيها $\binom{5}{2} = 10$ أزواج covariance مميزة.

أمثلة معاد بناها من أرقام الفيديوهات اللي فاتت (المصفوفات نفسها على الشاشة بس في المحاضرة):

العمر والطول:
$$\Sigma = \begin{pmatrix} 9.17 & 17 \\ 17 & 39.56 \end{pmatrix}$$

لعبة 1 (الاتنين يكسبوا/يخسروا مع بعض) ولعبة 2 (العكس)، من فيديو 23:
$$\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} \qquad \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$$

زمن الانتظار والتقييم:
$$\Sigma = \begin{pmatrix} 8.526 & -7.878 \\ -7.878 & 10.163 \end{pmatrix}$$

إزاي تقراها: القطر بيقولك انتشار كل متغير لوحده؛ إشارة بره القطر بتقولك اتجاه علاقة كل زوج، وحجمها بالنسبة لخانات القطر بيقولك القوة (النسبة دي هي الـ correlation، الفيديو الجاي). covariance matrix قطرية معناها كل الأزواج uncorrelated — وللمتغيرات الـ Gaussian، ده معناه independent كمان.

الـ covariance matrix من الأشياء المركزية في الـ ML: هي اللي بتعرف الـ multivariate Gaussian (فيديو 26)، وهي اللي PCA بيعملها diagonalize، ومعكوسها بيظهر في Mahalanobis distance ونسخ Gaussian naive Bayes. كورس الـ linear algebra قابلها أصلاً في أسبوع PCA؛ هنا بتاخد معناها الاحتمالي.
