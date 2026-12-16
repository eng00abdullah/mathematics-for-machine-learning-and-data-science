# Covariance Matrix

الـ covariance matrix بتخزن الـ variance بتاع كل feature والـ covariance بتاع كل زوج features في square matrix واحدة. لـ featureين:

$$C = \begin{pmatrix} \text{var}(x) & \text{cov}(x,y) \\ \text{cov}(y,x) & \text{var}(y) \end{pmatrix}$$

الـ variances على الـ diagonal، والـ covariances براها. وبما إن $\text{cov}(x,y) = \text{cov}(y,x)$، الـ matrix symmetric. وكمان $\text{cov}(x,x) = \text{var}(x)$، ففعليًا كل خانة هي مجرد "covariance بتاع feature الصف مع feature العمود".

الرسم ده بيوريك تلات datasets ليهم نفس الـ variances (3 و 1 على الـ diagonal) بس covariances مختلفة، وإزاي شكل البيانات بيتغير.

![](../Charts/chart-covariance-trends.png)

> ملحوظة: أرقام المحاضرة التوضيحية هي $\text{var}(x) = 3$ و $\text{var}(y) = 1$ و covariance يساوي $-2$ أو $0$ أو $+2$. حالات الـ $\pm 2$ مش ممكن تكون دقيقة: الـ covariance محدود بـ $|\text{cov}(x,y)| \le \sqrt{\text{var}(x)\,\text{var}(y)} = \sqrt{3} \approx 1.73$. الرسم اللي فوق بيستخدم $\pm 1.5$ بدلها، ودي قيمة ممكنة فعلًا. المحاضرة بتقول إن الأرقام تقريبية، بس يستاهل تعرف الحد ده.

## صيغة الـ matrix

مع data matrix اسمها $A$ (كل observation في صف، وكل feature في عمود) و $\mu$ هي matrix الـ column means مكررة على كل صف، الـ covariance matrix كلها عملية ضرب واحدة:

$$C = \frac{1}{n-1} (A - \mu)^T (A - \mu)$$

لو $A$ مقاسها $n \times 2$، يبقى $(A-\mu)^T$ مقاسها $2 \times n$ وحاصل الضرب $2 \times 2$، زي ما المفروض. فك الخانات بيديك بالظبط $\text{var}(x)$ و $\text{cov}(x,y)$ و $\text{cov}(y,x)$ و $\text{var}(y)$. نفس الصيغة بتشتغل مع أي عدد features: $n$ observations لـ 5 features بيدوا covariance matrix مقاس $5 \times 5$.

مثال المحاضرة: 8 observations والـ column means هي $\mu_x = 8$ و $\mu_y = 6$، فالمعامل اللي قدام $\frac{1}{7}$. النتيجة فيها variances متقاربة لـ $x$ و $y$ على الـ diagonal و covariance سالب، ماشي مع الاتجاه النازل في البيانات. (قيم البيانات نفسها ظاهرة على الشاشة بس، مش في الـ transcript، فـ `week04_code.py` بيوريك الصيغة على dataset من عنده وبيتأكد منها قدام `np.cov`.)

> ملحوظة: خد بالك من الأقواس. هي $\frac{1}{n-1}(A-\mu)^T(A-\mu)$، مش $\frac{1}{n} - 1$ مضروبة في حاجة. في الكود، اعمل centring الأول، وبعدين `Xc.T @ Xc / (n - 1)`.
