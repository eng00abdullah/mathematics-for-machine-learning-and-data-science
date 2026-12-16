# Practice Questions - Week 03

جرب كل واحدة قبل ما تفتح الإجابة.

**Q1.** Regression perceptron عندها $w_1 = 2$ و $w_2 = -1$ و $b = 3$. بتتوقع إيه لـ $x_1 = 4$ و $x_2 = 5$؟ والـ weight السالب معناه إيه؟

<details>
<summary>الإجابة</summary>

$\hat{y} = 2\cdot4 + (-1)\cdot5 + 3 = 6$. الـ $w_2$ السالبة معناها زيادة $x_2$ بتقلل التوقع — feature 2 مرتبطة عكسياً بالـ output.
</details>

**Q2.** احسب regression loss $\frac12(y-\hat{y})^2$ لـ (a) $y = 10$ و $\hat{y} = 7$ و (b) $y = 10$ و $\hat{y} = 13$. ليه متساويين، وليه مش بنستخدم $y - \hat{y}$ على طول كـ loss؟

<details>
<summary>الإجابة</summary>

الاتنين $\frac12(3)^2 = 4.5$. التربيع بيشيل الإشارة: التوقع زيادة 3 أو نقص 3 وحشين زي بعض. الـ errors الخام $+3$ و $-3$ كانوا هيلغوا بعض لو اتجمعوا على dataset، ويخلوا model وحش يبان كامل.
</details>

**Q3.** Regression perceptron، نقطة بيانات واحدة $x_1 = 2$ و $x_2 = -1$ و $y = 5$. الـ parameters الحالية $w_1 = w_2 = 1$ و $b = 2$. احسب $\hat{y}$ والـ gradients التلاتة وخطوة gradient descent واحدة بـ $\alpha = 0.1$. اتأكد من التوقع الجديد.

<details>
<summary>الإجابة</summary>

$\hat{y} = 2 - 1 + 2 = 3$، فـ $y - \hat{y} = 2$. الـ gradients: $\partial L/\partial w_1 = -2\cdot2 = -4$ و $\partial L/\partial w_2 = -2\cdot(-1) = 2$ و $\partial L/\partial b = -2$. الـ updates $w_i \leftarrow w_i + \alpha(y-\hat{y})x_i$: $w_1 = 1.4$ و $w_2 = 0.8$ و $b = 2.2$. التوقع الجديد: $1.4\cdot2 + 0.8\cdot(-1) + 2.2 = 4.2$، أقرب لـ $5$.
</details>

**Q4.** احسب $\sigma(0)$ و $\sigma(\ln 3)$ و $\sigma'(\ln 3)$.

<details>
<summary>الإجابة</summary>

$\sigma(0) = \frac{1}{1+1} = 0.5$. $\sigma(\ln 3) = \frac{1}{1+e^{-\ln 3}} = \frac{1}{1+1/3} = 0.75$. $\sigma'(\ln 3) = 0.75 \times 0.25 = 0.1875$.
</details>

**Q5.** احسب الـ log loss لما $\hat{y} = 0.8$ و (a) $y = 1$ و (b) $y = 0$. أنهي الإجابة الغلط الواثقة؟

<details>
<summary>الإجابة</summary>

(a) $-\log 0.8 \approx 0.223$. (b) $-\log(1-0.8) = -\log 0.2 \approx 1.609$. حالة (b): الـ model قال 80% happy بس الـ label sad، فبيتعاقب أكتر بكتير.
</details>

**Q6.** Classification perceptron، $y = 0$ و $\hat{y} = 0.9$ و $x_1 = 1$ و $x_2 = 3$. احسب الـ gradients وقول $w_1, w_2, b$ بيتحركوا ازاي في خطوة gradient descent.

<details>
<summary>الإجابة</summary>

$y - \hat{y} = -0.9$. $\partial L/\partial w_1 = 0.9$ و $\partial L/\partial w_2 = 2.7$ و $\partial L/\partial b = 0.9$. Gradient descent بيطرح $\alpha$ في دول، فالتلاتة بيقلوا — $w_2$ أكتر حاجة، لأن $x_2$ الأكبر — وده بيزق $z$ و $\hat{y}$ لتحت ناحية الـ label الحقيقي 0.
</details>

**Q7.** في فيديو 07 الـ gradient طلع نفس شكل الـ regression، $-(y-\hat{y})x_i$، رغم إن الـ loss والـ output مختلفين خالص. العوامل الزيادة راحت فين؟

<details>
<summary>الإجابة</summary>

$\partial L/\partial\hat{y} = -(y-\hat{y})/\big(\hat{y}(1-\hat{y})\big)$ فيها $\hat{y}(1-\hat{y})$ في المقام، والاشتقاق من خلال الـ sigmoid بيضرب في $\sigma'(z) = \hat{y}(1-\hat{y})$. بيلغوا بعض بالظبط. الـ log loss والـ sigmoid زوج متطابق.
</details>

**Q8.** شبكة 2-2-1: $x_1 = 1$ و $x_2 = 0$؛ hidden weights $w_{11}=1$ و $w_{21}=-1$ و $b_1=-1$ و $w_{12}=0$ و $w_{22}=2$ و $b_2=0$؛ output weights $w_1=2$ و $w_2=-2$ و $b=0$. احسب $a_1$ و $a_2$ و $\hat{y}$. وبعدين، لـ $y = 1$، احسب $\partial L/\partial w_{11}$.

<details>
<summary>الإجابة</summary>

$z_1 = 1 - 0 - 1 = 0$، فـ $a_1 = 0.5$. $z_2 = 0 + 0 + 0 = 0$، فـ $a_2 = 0.5$. $z = 2(0.5) - 2(0.5) + 0 = 0$، فـ $\hat{y} = 0.5$. يبقى $\partial L/\partial w_{11} = -(y-\hat{y})\,w_1\,a_1(1-a_1)\,x_1 = -(0.5)(2)(0.25)(1) = -0.25$. Gradient descent هيزود $w_{11}$.
</details>

**Q9.** استخدم خطوة Newton واحدة لتقريب $\sqrt{9}$ بداية من $x_0 = 4$ (جذر $f(x) = x^2 - 9$)، وبعدين خطوة كمان.

<details>
<summary>الإجابة</summary>

$x_1 = 4 - \frac{16-9}{8} = 4 - 0.875 = 3.125$. $x_2 = 3.125 - \frac{3.125^2-9}{2\cdot3.125} = 3.125 - \frac{0.765625}{6.25} = 3.125 - 0.1225 = 3.0025$. أصلاً في حدود $0.0025$ من الجذر الحقيقي $3$.
</details>

**Q10.** صغر $g(x) = x^2 - 4x + 7$ بـ Newton's method بداية من $x_0 = 0$. كام خطوة للوصول للـ minimum، وليه قليلين كده؟

<details>
<summary>الإجابة</summary>

$g'(x) = 2x - 4$ و $g''(x) = 2$. $x_1 = 0 - \frac{-4}{2} = 2$، وهو الـ minimum بالظبط. خطوة واحدة: Newton بالظبط في خطوة واحدة على أي quadratic، لأن نموذج المماس لـ $g'$ هو الدالة نفسها.
</details>

**Q11.** لـ $f(x) = x^3 - 3x$، لاقي الـ critical points وصنف كل واحدة باختبار المشتقة التانية.

<details>
<summary>الإجابة</summary>

$f'(x) = 3x^2 - 3 = 0$ عند $x = \pm1$. $f''(x) = 6x$: عند $x = 1$، $f'' = 6 > 0$، local minimum ($f(1) = -2$)؛ عند $x = -1$، $f'' = -6 < 0$، local maximum ($f(-1) = 2$).
</details>

**Q12.** لـ $f(x,y) = x^2 + 4y^2 + 2xy$، احسب الـ gradient والـ Hessian والـ eigenvalues بتاعتها، وصنف الـ critical point.

<details>
<summary>الإجابة</summary>

$\nabla f = (2x + 2y,\ 2x + 8y)$، صفر عند $(0,0)$ بس. $H = \begin{pmatrix} 2 & 2 \\ 2 & 8 \end{pmatrix}$. الـ eigenvalues: $\lambda^2 - 10\lambda + 12 = 0$، فـ $\lambda = 5 \pm \sqrt{13} \approx 8.61$ و $1.39$. الاتنين موجبين — positive definite، طبق، و $(0,0)$ local (وفي الحقيقة global) minimum.
</details>

**Q13.** $f(x,y) = x^2 - y^2$. صنف $(0,0)$ باستخدام الـ Hessian، وبعدين خد خطوة Newton واحدة من $(1,1)$. هتوصل فين، وده بيحذرك من إيه؟

<details>
<summary>الإجابة</summary>

$H = \begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$، والـ eigenvalues $2$ و $-2$: إشارات مختلطة، saddle point. Newton من $(1,1)$: $\nabla f = (2, -2)$ و $H^{-1}\nabla f = (1, 1)$، فـ $\mathbf{p}_1 = (1,1) - (1,1) = (0,0)$. Newton وصل في خطوة واحدة — لـ saddle، مش minimum. هو بيلاقي critical points؛ التأكد من نوعها شغلانتك.
</details>

**Q14.** خد خطوة Newton واحدة لـ $f(x,y) = 2x^2 + 3y^2 - xy$ بداية من $(4,4)$. قارن بمثال المحاضرة، اللي احتاج 8 خطوات من $(4,4)$ — الفرق بيقولك إيه عن دالة المحاضرة؟

<details>
<summary>الإجابة</summary>

$\nabla f = (4x - y,\ 6y - x) = (12, 20)$ عند $(4,4)$؛ $H = \begin{pmatrix} 4 & -1 \\ -1 & 6 \end{pmatrix}$ و $H^{-1} = \frac{1}{23}\begin{pmatrix} 6 & 1 \\ 1 & 4 \end{pmatrix}$. الخطوة: $H^{-1}\nabla f = \frac{1}{23}(92, 92) = (4,4)$، فـ $\mathbf{p}_1 = (0,0)$ — خلصت في خطوة واحدة، لأن $f$ quadratic. دالة المحاضرة خدت 8 خطوات، فمكنتش quadratic (كان فيها حدود أعلى، معروضة على الشاشة بس).
</details>
