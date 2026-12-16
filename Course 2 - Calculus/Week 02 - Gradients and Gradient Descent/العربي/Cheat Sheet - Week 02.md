# Cheat Sheet - Week 02: Gradients and Gradient Descent

## الفكرة الأساسية

متغير واحد: derivative = slope الـ tangent line. متغيرين أو أكتر: اقطع السطح شريحة في كل اتجاه، وكل شريحة بتدي partial derivative. اجمعهم في الـ gradient، واستخدمه يا إما تحل للـ minimum بدقة (gradient $= 0$) يا إما تمشي نازل خطوة خطوة (gradient descent).

## Partial derivatives

جمد كل متغير تاني، وبعدين اشتق عادي.

$$f(x, y) = x^2 + y^2 \quad\longrightarrow\quad \frac{\partial f}{\partial x} = 2x, \qquad \frac{\partial f}{\partial y} = 2y$$

$$f(x, y) = 3x^2y^3 \quad\longrightarrow\quad \frac{\partial f}{\partial x} = 6xy^3, \qquad \frac{\partial f}{\partial y} = 9x^2y^2$$

الترميز: $\frac{\partial f}{\partial x}$ أو $f_x$. Function بـ $n$ متغير ليها $n$ partial derivatives.

## Gradient و tangent plane

$$\nabla f = \begin{pmatrix} \partial f / \partial x \\ \partial f / \partial y \end{pmatrix}$$

- $\nabla f$ بيشاور لفوق، في اتجاه أشد صعود (steepest ascent)، عابر خطوط الـ contours.
- $-\nabla f$ بيشاور لتحت، أشد نزول (steepest descent).
- Tangent plane عند $(x_0, y_0)$: $z = f(x_0, y_0) + f_x(x_0, y_0)(x - x_0) + f_y(x_0, y_0)(y - y_0)$.
- مثال: $f = x^2 + y^2$ عند $(2, 3)$ gradientه $(4, 6)$؛ وعند $(2, 4)$ الـ tangent plane هو $z = 20 + 4(x - 2) + 8(y - 4)$.

## Optimization تحليلي

عند local minimum أو maximum الـ tangent plane بيبقى parallel للأرضية:

$$\nabla f = 0 \quad\text{(كل partial derivative } = 0\text{)}$$

حل النظام، وبعدين افحص المرشحين واحد واحد (بعضهم ممكن يبقى maxima، أو حواف مسطحة، أو بره المنطقة اللي تهمك).

## Gradient descent

| | متغير واحد | متغيرين (أو أكتر) |
|---|---|---|
| التحديث | $x_k = x_{k-1} - \alpha f'(x_{k-1})$ | $\mathbf{x}_k = \mathbf{x}_{k-1} - \alpha \nabla f(\mathbf{x}_{k-1})$ |
| الاتجاه | عكس الـ slope | عكس الـ gradient (steepest descent) |
| اقف لما | الخطوات تبطل تتغير كتير | الخطوات تبقى صغيرة جداً |

- $\alpha$ هو الـ learning rate. كبير زيادة: تعدي، تتذبذب، تتباعد. صغير زيادة: تزحف. مفيش طريقة مؤكدة تلاقي المثالي؛ طرق تكيفية موجودة.
- الخطوات بتصغر تلقائياً جنب الـ minimum لأن الـ slope/gradient بيصغر.
- عمرك ما بتحل $f' = 0$؛ بتقيم الـ derivative/gradient عند كل خطوة بس.
- Local minima بتحبسك: شغل من نقط بداية مختلفة كتير وخد أحسن نتيجة. مفيش ضمان للـ global minimum.

## Least squares (linear regression)

نقط $(x_i, y_i)$، خط $y = mx + b$، مربعات فجوات رأسية:

$$E(m, b) = \sum_i (mx_i + b - y_i)^2, \qquad L(m, b) = \frac{1}{2n} \sum_{i=1}^{n} (mx_i + b - y_i)^2$$

نسخة $\frac{1}{2n}$ بتاخد متوسط الـ loss والـ $2$ بتلغي اللي جاية من اشتقاق المربع. تكبير التكلفة بـ constant مش بيحرك الـ minimum.

Gradients $L$:

$$\frac{\partial L}{\partial m} = \frac{1}{n} \sum_i x_i (mx_i + b - y_i), \qquad \frac{\partial L}{\partial b} = \frac{1}{n} \sum_i (mx_i + b - y_i)$$

حل $\nabla E = 0$ تحليلياً لما صغير، أو شغل gradient descent على $(m, b)$ لما المتغيرات/الملاحظات كتير. كل نقطة في الـ $(m, b)$ plane هي خط واحد؛ النزول في loss bowl = مناسبة أحسن.

## NumPy

```python
import numpy as np

# gradient descent on E(m, b) for points (1,2), (2,5), (3,3)
m, b, alpha = 0.0, 0.0, 0.01
for _ in range(2000):
    grad_m = 28 * m + 12 * b - 42
    grad_b = 12 * m + 6 * b - 20
    m, b = m - alpha * grad_m, b - alpha * grad_b
print(m, b)   # 0.5, 2.3333... = 7/3
```

## أرقام تفتكرها من المحاضرات

- $f(x, y) = x^2 + y^2$: gradient $(2x, 2y)$؛ عند $(2, 3)$ يساوي $(4, 6)$؛ minimum عند $(0, 0)$.
- $f(x, y) = 3x^2y^3$: partials $6xy^3$ و $9x^2y^2$.
- ساونا $T(x, y) = 85 - \frac{1}{90}x^2(x-6)y^2(y-6)$: أبرد نقطة $(4, 4)$، $T = 73.62$. خطوة نزول واحدة من $(0.5, 0.6)$ بـ $\alpha = 0.05$ بتنزل عند $(0.5057, 0.6047)$.
- $f(x) = e^x - \log x$: minimum عند $x = 0.5671$ (Omega constant). نزول من $0.05$ بـ $\alpha = 0.005$: $x_1 = 0.1447$، $x_2 = 0.1735$.
- خطوط كهربا $(1, 2)$ و $(2, 5)$ و $(3, 3)$: أحسن خط $y = \frac{1}{2}x + \frac{7}{3}$، أقل تكلفة $E = 4.167$.
