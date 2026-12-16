# 13 - Optimization using Gradient Descent - Least squares

رجوع لمسألة خطوط الكهربا، محلولة المرة دي بـ gradient descent بدل الجبر. حتى بمتغيرين الحل التحليلي كان متعب شوية؛ gradient descent سريع وسهل.

تذكير بالمسألة: هات الخط $y = mx + b$ اللي بيقلل مجموع مربعات تكاليف التوصيل

$$E(m, b) = (m + b - 2)^2 + (2m + b - 5)^2 + (3m + b - 3)^2$$

تحليلياً الإجابة كانت $m = \frac{1}{2}$ و $b = \frac{7}{3}$، بأقل تكلفة $E = 4.167$.

## نسخة gradient descent

Gradient $E$ معروف أصلاً من فيديو التحليلي:

$$\nabla E = \begin{pmatrix} 28m + 12b - 42 \\ 12m + 6b - 20 \end{pmatrix}$$

ابدأ عند نقطة ابتدائية $(m_0, b_0)$، slope و intercept عشوائيين، وبعدين كرر:

$$(m_{k+1}, b_{k+1}) = (m_k, b_k) - \alpha \, \nabla E(m_k, b_k)$$

خطوات صغيرة نازلة في الـ $(m, b)$ plane، لحد ما توصل للـ minimum.

الـ chart اللي تحت بيعرض التكلفة $E(m, b)$ كـ contours على الـ $(m, b)$ plane، مع مسار gradient descent من $(0, 0)$ باستخدام $\alpha = 0.01$ (المحاضرة مش بتدي نقطة بداية أو learning rate هنا، فدول اللي من `week02_code.py`).

![](../Charts/chart-least-squares-loss-bowl.png)

من $(0, 0)$ الخطوة الأولى $(m, b) = (0.42, 0.20)$، وبعد خطوات كفاية بيستقر عند $(0.5, 2.3333)$ بـ $E = 4.1667$، نفس الإجابة اللي الطريقة التحليلية اديتها.
