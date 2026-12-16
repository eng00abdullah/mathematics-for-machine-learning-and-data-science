# PCA - Overview

دلوقتي الحتت بتتجمع. اعمل centring للبيانات، ابنِ الـ covariance matrix بتاعتها، وخد الـ eigenvectors بتاعة الـ matrix دي. الـ eigenvectors دول هما الـ principal components، واللي ليه أكبر eigenvalue هو الاتجاه اللي بيحافظ على أكبر variance لما تعمل projection عليه.

مثال المحاضرة: افترض إن الـ covariance matrix هي:

$$C = \begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$$

($x$-variance يساوي 9، و $y$-variance يساوي 3، و covariance يساوي 4، فالاتجاه طالع). دي نفس matrix السؤال من فيديو الـ eigenvalues، فاحنا عارفين أزواجها: $\lambda_1 = 11$ والـ eigenvector هو $(2,1)$، و $\lambda_2 = 1$ والـ eigenvector هو $(-1,2)$. الـ eigenvectorين orthogonal (عموديين على بعض)، وده مش صدفة: eigenvectors الـ symmetric matrix دايمًا يقدروا يتاخدوا orthogonal، وكل covariance matrix symmetric.

اعمل projection على $(2,1)$، الـ eigenvector اللي ليه أكبر eigenvalue، وارمي التاني. كل observation بتبقى رقم واحد $z$، مكانها على الاتجاه ده. الـ dimension قل من 2 لـ 1، مع الحفاظ على أكبر variance ممكن: $\frac{11}{11+1} = \frac{11}{12} \approx 91.7\%$ من الـ variance الكلي.

الرسم ده بيوريك الـ principal components على بيانات متناثرة، PC1 على أكبر spread و PC2 عمودي عليه.

![](../Charts/chart-pca-principal-axes.png)

## datasets أكبر

نفس الوصفة لـ 9 features مثلًا: الـ covariance matrix مقاسها $9 \times 9$، لاقي الـ 9 أزواج eigenvalue/eigenvector بتوعها، رتبهم بالـ eigenvalue من الأكبر للأصغر، وخلي أكبر components على قد ما انت عايز. عشان تقلل لـ featureين، خلي أكبر eigenvectorين كأعمدة في $V$ (كل واحد مقسوم على الـ norm بتاعه، فطوله واحد) واعمل projection بـ $X_p = X_c V$، حيث $X_c$ هي البيانات بعد الـ centring.

> ملحوظة: تفصيلتين المحاضرة عدّت عليهم بسرعة. أولًا، "eigenvectors الـ symmetric matrix دايمًا orthogonal" صح بالظبط للـ eigenvectors اللي eigenvalues بتاعتهم مختلفة؛ لو eigenvalue اتكررت، لسه تقدر تختار مجموعة orthogonal جوه الـ eigenspace بتاعها، وهو ده اللي الروتينات العددية بترجعه. ثانيًا، اعمل projection للبيانات بعد الـ centring، مش البيانات الخام، وإلا الـ mean هيتسرب لكل component. وأعمدة $V$ هي الـ eigenvectors مقسومة على الـ norm بتاعها، مش مضروبة فيه.

في `week04_code.py` بيانات التجربة الـ eigenvalues بتاعتها حوالين 4.18 و 0.34، فـ PC1 لوحده بيحافظ على حوالين 92.4% من الـ variance، و `PCA` بتاعة scikit-learn بتدي نفس الـ components والنسب.
