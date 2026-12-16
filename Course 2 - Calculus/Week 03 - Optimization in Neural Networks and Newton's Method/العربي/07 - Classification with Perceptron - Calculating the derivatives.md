# 07 - Classification with Perceptron - Calculating the derivatives

محتاجين $\partial L / \partial w_1$ و $\partial L / \partial w_2$ و $\partial L / \partial b$ لـ classification perceptron: $z = w_1 x_1 + w_2 x_2 + b$ و $\hat{y} = \sigma(z)$ و $L$ هي الـ log loss.

## تجهيز الـ chain rule

$w_1$ بتأثر على $L$ عن طريق $\hat{y}$ بس، فـ

$$\frac{\partial L}{\partial w_1} = \frac{\partial L}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial w_1}$$

ونفس الكلام لـ $w_2$ و $b$. تاني أربع حتت بس: $\partial L / \partial \hat{y}$ (مشتركة) والتلاتة $\partial \hat{y} / \partial(\cdot)$.

## حتة 1: مشتقة الـ log loss

$$L = -\big[\, y \log \hat{y} + (1-y) \log(1-\hat{y}) \,\big]$$

بما إن $\frac{d}{d\hat{y}} \log \hat{y} = \frac{1}{\hat{y}}$ و $\frac{d}{d\hat{y}} \log(1-\hat{y}) = \frac{-1}{1-\hat{y}}$:

$$\frac{\partial L}{\partial \hat{y}} = -\frac{y}{\hat{y}} + \frac{1-y}{1-\hat{y}} = \frac{\hat{y} - y}{\hat{y}(1-\hat{y})} = -\frac{y - \hat{y}}{\hat{y}(1-\hat{y})}$$

(الجبر المنطوق في المحاضرة هنا ملخبط — "الـ $y$ ناقص $\hat{y}$ دي في المقام" — بس ده التبسيط الصح؛ الحدين بيتجمعوا على المقام المشترك $\hat{y}(1-\hat{y})$.)

## حتت 2–4: الاشتقاق من خلال الـ sigmoid

باستخدام $\sigma'(z) = \sigma(z)(1-\sigma(z)) = \hat{y}(1-\hat{y})$ و $\partial z / \partial w_1 = x_1$:

$$\frac{\partial \hat{y}}{\partial w_1} = \hat{y}(1-\hat{y})\,x_1, \qquad \frac{\partial \hat{y}}{\partial w_2} = \hat{y}(1-\hat{y})\,x_2, \qquad \frac{\partial \hat{y}}{\partial b} = \hat{y}(1-\hat{y})$$

## الإلغاء

اضرب الحتت. الـ $\hat{y}(1-\hat{y})$ اللي في البسط بتلغي اللي في المقام:

$$\frac{\partial L}{\partial w_1} = -(y - \hat{y})\,x_1, \qquad \frac{\partial L}{\partial w_2} = -(y - \hat{y})\,x_2, \qquad \frac{\partial L}{\partial b} = -(y - \hat{y})$$

نفس شكل الـ regression بالـ squared loss بالظبط. دي المؤامرة اللي المحاضرة وعدت بيها: log loss زائد sigmoid بيدوا أنضف gradient ممكن. وبيتقرأ كويس كمان: لو $y$ و $\hat{y}$ قريبين، الـ gradient صغير وحاجة قليلة بتتغير؛ لو التوقع غلط جامد، الـ gradient كبير والـ weights بتتحرك كتير.

## خطوة الـ update

$$w_1 \leftarrow w_1 + \alpha\,(y - \hat{y})\,x_1, \qquad w_2 \leftarrow w_2 + \alpha\,(y - \hat{y})\,x_2, \qquad b \leftarrow b + \alpha\,(y - \hat{y})$$

كرر وهتوصل لـ weights كويسة. في `week03_code.py`، البداية من $w = 0$ و $b = 0$ بـ $\alpha = 0.5$ على الأربع جمل الفضائية، الـ log loss بتنزل من $0.693$ (كل التوقعات $0.5$) لـ $0.00186$ بعد 1000 خطوة، بـ $w \approx (4.36, -3.61)$ و $b \approx 0.373$ والأربع جمل متصنفين صح. الـ $w_1$ الموجبة بتقول "aack" بتزق ناحية happy؛ والـ $w_2$ السالبة بتقول "beep" بتزق ناحية sad، زي ما هو متوقع.
