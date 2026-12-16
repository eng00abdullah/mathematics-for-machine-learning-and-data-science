# Practice Questions - Week 02

جرب كل واحدة قبل ما تفتح الإجابة.

**Q1.** لـ $f(x, y) = x^2 + y^2$، إيه الـ partial derivatives الاتنين، ومعناهم هندسياً إيه؟

<details>
<summary>Answer</summary>

$\frac{\partial f}{\partial x} = 2x$ و $\frac{\partial f}{\partial y} = 2y$. كل واحد slope الـ tangent line في شريحة واحدة من السطح: ثبت $y$ واشتق في $x$، أو ثبت $x$ واشتق في $y$. مع بعض بيوصفوا الـ tangent plane.
</details>

**Q2.** هات الـ partial derivatives الاتنين لـ $f(x, y) = 3x^2y^3$.

<details>
<summary>Answer</summary>

اعتبر $y$ constant: $\frac{\partial f}{\partial x} = 3 \cdot 2x \cdot y^3 = 6xy^3$. اعتبر $x$ constant: $\frac{\partial f}{\partial y} = 3x^2 \cdot 3y^2 = 9x^2y^2$.
</details>

**Q3.** هات gradient $f(x, y) = x^2 + y^2$ عند $(2, 3)$، والـ tangent plane عند $(2, 4)$.

<details>
<summary>Answer</summary>

$\nabla f = (2x, 2y)$، فعند $(2, 3)$ يساوي $(4, 6)$. عند $(2, 4)$: $f = 20$، partials $4$ و $8$، tangent plane $z = 20 + 4(x - 2) + 8(y - 4)$.
</details>

**Q4.** Function ليها 17 متغير. ليها كام partial derivative، والـ gradient بتاعها ليه كام مدخل؟

<details>
<summary>Answer</summary>

17 partial derivative، واحد لكل متغير، والـ gradient vector بـ17 مدخل.
</details>

**Q5.** هات minimum $f(x, y) = x^2 + y^2$ باستخدام partial derivatives. إيه الـ tangent plane هناك؟

<details>
<summary>Answer</summary>

ساوي $2x = 0$ و $2y = 0$، فـ $(x, y) = (0, 0)$. الـ tangent plane هناك parallel للأرضية ($z = 0$)، وده صح عند كل local minimum و maximum.
</details>

**Q6.** لساونا $T(x, y) = 85 - \frac{1}{90}x^2(x-6)y^2(y-6)$، اكتب الـ partial derivatives الاتنين.

<details>
<summary>Answer</summary>

$\frac{\partial T}{\partial x} = -\frac{1}{90}x(3x - 12)y^2(y - 6)$ و $\frac{\partial T}{\partial y} = -\frac{1}{90}x^2(x - 6)y(3y - 12)$. كل واحد جاي من اشتقاق $x^2(x-6) = x^3 - 6x^2$ لـ $x(3x - 12)$، ونفس الكلام في $y$، باعتبار المتغير التاني constant.
</details>

**Q7.** مساواة partial derivatives الساونا بصفر بتدي مرشحين كتير. أنهي نقطة أبرد واحدة في الأوضة الـ $5 \times 5$، حرارتها كام، وليه المرشحين بـ $x = 0$ أو $y = 0$ مرفوضين؟

<details>
<summary>Answer</summary>

الـ minimum هو $(4, 4)$ بـ $T = 73.62$ (المحاضرة بتقرب لـ $73.6$). المرشحين بإحداثي $6$ بره الأوضة. حيث $x = 0$ أو $y = 0$ الحرارة $85$، القيمة السخنة (في الحقيقة الحافة كلها مسطحة عند $85$)، فمش هما الـ minimum.
</details>

**Q8.** لخطوط الكهربا $(1, 2)$ و $(2, 5)$ و $(3, 3)$ وخط $y = mx + b$، اكتب التكلفة $E(m, b)$، فكها، وادي الـ partial derivatives الاتنين.

<details>
<summary>Answer</summary>

$E(m, b) = (m + b - 2)^2 + (2m + b - 5)^2 + (3m + b - 3)^2 = 14m^2 + 3b^2 + 12mb - 42m - 20b + 38$. Partials: $\frac{\partial E}{\partial m} = 28m + 12b - 42$ و $\frac{\partial E}{\partial b} = 12m + 6b - 20$.
</details>

**Q9.** حل $\nabla E = 0$ من Q8 وقول أحسن خط وأقل تكلفة. المسألة دي اسمها إيه في machine learning؟

<details>
<summary>Answer</summary>

$28m + 12b = 42$ و $12m + 6b = 20$. ضاعف التانية واطرح: $4m - 2 = 0$، فـ $m = \frac{1}{2}$، وبعدين $b = \frac{7}{3}$. أحسن خط $y = \frac{1}{2}x + \frac{7}{3}$، أقل تكلفة $E = 4.167$. دي linear regression (least squares).
</details>

**Q10.** ليه $f(x) = e^x - \log x$ إعلان كويس لـ gradient descent؟ الـ minimum بتاعها فين؟

<details>
<summary>Answer</summary>

$f'(x) = e^x - \frac{1}{x}$، وحل $f'(x) = 0$ معناه حل $e^x = \frac{1}{x}$، وده صعب تحليلياً. الـ minimum عند $x = 0.5671\ldots$، Omega constant. Gradient descent بيلاقيه تقريبياً من غير ما يحل المعادلة دي أبداً؛ بيقيم $f'$ عند كل خطوة بس.
</details>

**Q11.** اكتب تحديث gradient descent في متغير واحد وفي متغيرين. ليه علامة الناقص، و $\alpha$ بيعمل إيه؟

<details>
<summary>Answer</summary>

متغير واحد: $x_k = x_{k-1} - \alpha f'(x_{k-1})$. متغيرين: $(x_k, y_k) = (x_{k-1}, y_{k-1}) - \alpha \nabla f(x_{k-1}, y_{k-1})$. الـ gradient بيشاور لفوق (steepest ascent)، فطرحه بيتحرك لتحت. $\alpha$، الـ learning rate، بيكبر الخطوة عشان slope حاد ميعملش قفزة ضخمة تعدي.
</details>

**Q12.** Gradient descent على $f(x) = e^x - \log x$ بيبدأ عند $x_0 = 0.05$ بـ $\alpha = 0.005$. احسب $x_1$ (الآلة الحاسبة مسموحة) وقول التكرارات بتنتهي فين تقريباً.

<details>
<summary>Answer</summary>

$f'(0.05) = e^{0.05} - \frac{1}{0.05} \approx 1.0513 - 20 = -18.9487$. بعدين $x_1 = 0.05 - 0.005 \cdot (-18.9487) \approx 0.1447$. بعدها $x_2 \approx 0.1735$، والتكرارات بتزحف ناحية الـ minimum عند $0.5671$.
</details>

**Q13.** إيه اللي بيبوظ بـ learning rate كبير زيادة، وواحد صغير زيادة؟ ادي سلوك $f(x) = x^2$، بداية $x = 3$ لـ $\alpha = 0.1$ و $0.4$ و $0.9$ و $1.1$.

<details>
<summary>Answer</summary>

كبير زيادة بيعدي وممكن ميستقرش أبداً؛ صغير زيادة بيزحف وممكن ميوصلش أبداً. لـ $x \leftarrow x - 2\alpha x$ من $x = 3$: $\alpha = 0.1$ بيدي $3, 2.4, 1.92, \ldots$ (بطيء)؛ $\alpha = 0.4$ بيدي $3, 0.6, 0.12, \ldots$ (سريع)؛ $\alpha = 0.9$ بيتذبذب $3, -2.4, 1.92, \ldots$؛ $\alpha = 1.1$ بيتباعد $3, -3.6, 4.32, \ldots$
</details>

**Q14.** خطوة gradient descent واحدة في الساونا من $(0.5, 0.6)$ بـ $\alpha = 0.05$ بتنزل عند $(0.5057, 0.6047)$. وبعدين: لـ $n$ ملاحظة، اكتب تكلفة least-squares $L(m, b)$، اشرح الـ $\frac{1}{2n}$، وقول gradient descent لسه ممكن يتحبس إزاي والحل العملي إيه.

<details>
<summary>Answer</summary>

الـ gradient عند $(0.5, 0.6)$ حوالي $(-0.1134, -0.0935)$، فطرح $0.05$ فيهم بيحرك الإحداثيين الاتنين لفوق شوية، ناحية $(4, 4)$. لـ $n$ نقطة، $L(m, b) = \frac{1}{2n}\sum_{i=1}^{n}(mx_i + b - y_i)^2$: القسمة على $n$ بتاخد متوسط الـ loss، والـ $2$ بتلغي الـ $2$ من اشتقاق المربع؛ تكبير التكلفة مش بيحرك الـ minimum. Gradient descent ممكن يتحبس في local minimum بدل الـ global؛ الحل العملي تشغيلات كتير من نقط بداية مختلفة وأخذ الأحسن، من غير ضمان.
</details>
