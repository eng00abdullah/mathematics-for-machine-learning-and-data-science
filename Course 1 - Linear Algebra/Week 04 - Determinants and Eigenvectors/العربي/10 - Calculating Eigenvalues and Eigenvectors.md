# Calculating Eigenvalues and Eigenvectors

## الفكرة الأساسية

لو $\lambda$ eigenvalue، يبقى $A$ والـ scaling الصافي $\lambda I$ بيتفقوا على vectors لا نهائية (خط الـ eigenvector كله). فالفرق بينهم بيبعت vectors لا نهائية للصفر، وده معناه إن $A - \lambda I$ singular، وده معناه إن الـ determinant بتاعها صفر:

$$\det(A - \lambda I) = 0$$

الـ determinant ده، كدالة في $\lambda$، اسمه الـ characteristic polynomial. والجذور بتاعته هي الـ eigenvalues.

لـ $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$:

$$\det \begin{pmatrix} 2-\lambda & 1 \\ 0 & 3-\lambda \end{pmatrix} = (2-\lambda)(3-\lambda) = 0$$

فـ $\lambda = 2$ أو $\lambda = 3$. وبعدين لكل eigenvalue حل $Av = \lambda v$: الـ $\lambda = 2$ بتدي الاتجاه $(1,0)$، والـ $\lambda = 3$ بتدي $(1,1)$ (أو أي مضاعف).

الرسم ده بيرسم الـ characteristic polynomial والجذرين بتوعه.

![](../Charts/chart-characteristic-polynomial.png)

## مثال السؤال

لـ $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$ الـ characteristic polynomial هو:

$$\det \begin{pmatrix} 9-\lambda & 4 \\ 4 & 3-\lambda \end{pmatrix} = \lambda^2 - 12\lambda + 11 = (\lambda - 11)(\lambda - 1)$$

فـ $\lambda = 11$ والـ eigenvector هو $(2,1)$، و $\lambda = 1$ والـ eigenvector هو $(-1,2)$. اتأكد: $A(2,1) = (22,11) = 11(2,1)$ و $A(-1,2) = (-1,2) = 1 \cdot (-1,2)$. افتكر الـ matrix دي، هترجع تاني كـ covariance matrix في الـ PCA.

> ملحوظة: المحاضرة بتقول إن الـ polynomial هو $\lambda^2 - 2\lambda + 11$، وده مش بيتحلل لـ $(\lambda-11)(\lambda-1)$. المعامل اللي في النص المفروض $-12$ (هو سالب الـ trace، يعني $9+3$). الـ eigenvalues نفسهم 11 و 1 صح.

## مثال 3x3

لـ $A = \begin{pmatrix} 2 & 1 & -1 \\ 1 & 0 & -3 \\ -1 & -3 & 0 \end{pmatrix}$، الـ characteristic polynomial هو $-\lambda^3 + 2\lambda^2 + 11\lambda - 12 = 0$، وجذوره $\lambda = 4, 1, -3$. حل $Av = \lambda v$ لكل واحدة:

- $\lambda = 4$: $v = (1,1,-1)$، اتأكد $Av = (4,4,-4) = 4v$.
- $\lambda = 1$: $v = (2,-1,1)$، اتأكد $Av = (2,-1,1) = 1v$.
- $\lambda = -3$: $v = (0,1,1)$، اتأكد $Av = (0,-3,-3) = -3v$.

> ملحوظة: المحاضرة بتربط دول بالعكس، بتقول $\lambda = 1$ مع $(0,1,1)$ و $\lambda = -3$ مع $(2,-1,1)$. الضرب المباشر (زي اللي فوق، وفي `week04_code.py`) بيوريك إن الربط اللي في النوت دي هو الصح. وخطوتها الوسيطة "$2x_1 = -x_3$" لحالة $\lambda = 4$ غلط برضه؛ الحلول بتحقق $x_1 = x_2 = -x_3$.

الـ eigenvalues والـ eigenvectors موجودين للـ square matrices بس، لأن الـ determinant في $\det(A - \lambda I)$ محتاج square matrix، ولأن $Av$ و $\lambda v$ لازم يكونوا في نفس الـ space عشان يتقارنوا.

> ملحوظة: جملة "لأي square matrix تقدر تلاقي eigenvalues" محتاجة تقييد صغير. على الأعداد الحقيقية فيه matrices مفيش ليها eigenvalues، مثلًا دوران 90 درجة $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ بيلف كل vector، فمفيش اتجاه حقيقي بيتحفظ. الـ eigenvalues بتاعتها complex ($\pm i$). الـ symmetric matrices زي الـ covariance matrices دايمًا ليها eigenvalues حقيقية، وعشان كده الـ PCA في أمان.
