# 09 - Classification with a Neural Network - Minimizing log-loss

تدريب الشبكة معناه حساب $\partial L / \partial(\text{كل weight و bias})$ وتخطية كل واحد عكس الـ gradient بتاعه. الـ partial derivative بتقولك بالظبط تحرك الـ parameter ده في أنهي اتجاه عشان تقلل الـ loss. كلها chain rule — بس سلاسل أطول. (الصيغ النهائية في الفيديو ده بتتعرض على الشاشة مش بتتقال؛ هي متشتقة بالكامل تحت.)

ترميز الفيديو اللي فات: $z_1 = w_{11}x_1 + w_{21}x_2 + b_1$ و $a_1 = \sigma(z_1)$، وبالمثل $z_2, a_2$، وبعدين $z = w_1 a_1 + w_2 a_2 + b$ و $\hat{y} = \sigma(z)$ و $L$ log loss.

## Weight في الـ hidden layer: $w_{11}$

تتبع $w_{11}$ بتوصل لـ $L$ ازاي: $w_{11} \to z_1 \to a_1 \to z \to \hat{y} \to L$. Chain rule واحدة طويلة:

$$\frac{\partial L}{\partial w_{11}} = \frac{\partial L}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial z} \cdot \frac{\partial z}{\partial a_1} \cdot \frac{\partial a_1}{\partial z_1} \cdot \frac{\partial z_1}{\partial w_{11}}$$

كل عامل سهل لوحده:

- $\dfrac{\partial z_1}{\partial w_{11}} = x_1$ (خطي، $x_1$ هي الثابت اللي جنب $w_{11}$)
- $\dfrac{\partial a_1}{\partial z_1} = a_1(1-a_1)$ (مشتقة sigmoid)
- $\dfrac{\partial z}{\partial a_1} = w_1$ (خطي)
- $\dfrac{\partial \hat{y}}{\partial z} = \hat{y}(1-\hat{y})$ (مشتقة sigmoid)
- $\dfrac{\partial L}{\partial \hat{y}} = -\dfrac{y-\hat{y}}{\hat{y}(1-\hat{y})}$ (من فيديو 07)

الـ $\hat{y}(1-\hat{y})$ بتتلغي تاني، ويتبقى

$$\frac{\partial L}{\partial w_{11}} = -(y-\hat{y}) \cdot w_1 \cdot a_1(1-a_1) \cdot x_1$$

اقراها: إشارة error $(y-\hat{y})$، معدية لورا من خلال weight الـ output $w_1$، متظبطة بمدى حساسية الـ hidden unit حالياً $a_1(1-a_1)$، في الـ input $x_1$.

## الـ hidden bias $b_1$، وباقي layer 1

نفس السلسلة، آخر عامل $\partial z_1 / \partial b_1 = 1$ بدل $x_1$:

$$\frac{\partial L}{\partial b_1} = -(y-\hat{y}) \cdot w_1 \cdot a_1(1-a_1)$$

الـ hidden unit التانية متماثلة — بدل الـ subscripts $1 \leftrightarrow 2$ (و $w_1 \to w_2$ لوزن الـ output اللي بتغذيه):

$$\frac{\partial L}{\partial w_{12}} = -(y-\hat{y}) \cdot w_2 \cdot a_2(1-a_2) \cdot x_1, \qquad \frac{\partial L}{\partial w_{21}} = -(y-\hat{y}) \cdot w_1 \cdot a_1(1-a_1) \cdot x_2$$

$$\frac{\partial L}{\partial w_{22}} = -(y-\hat{y}) \cdot w_2 \cdot a_2(1-a_2) \cdot x_2, \qquad \frac{\partial L}{\partial b_2} = -(y-\hat{y}) \cdot w_2 \cdot a_2(1-a_2)$$

## الـ output layer

سلاسل أقصر — دي حسابات الـ perceptron من فيديو 07 بـ inputs $a_1, a_2$ بدل $x_1, x_2$:

$$\frac{\partial L}{\partial w_1} = -(y-\hat{y})\,a_1, \qquad \frac{\partial L}{\partial w_2} = -(y-\hat{y})\,a_2, \qquad \frac{\partial L}{\partial b} = -(y-\hat{y})$$

## حدث الكل

كل parameter بيخطي بنفس الطريقة، مثلاً

$$w_{11} \leftarrow w_{11} - \alpha \frac{\partial L}{\partial w_{11}} = w_{11} + \alpha\,(y-\hat{y})\,w_1\,a_1(1-a_1)\,x_1$$

اعمل ده للـ parameters التسعة كلهم، كرر على البيانات، والشبكة هتتدرب. `week03_code.py` بينفذ الـ gradients دي بالظبط في صورة matrices لشبكة XOR وبيتحقق من $\partial L / \partial w_{11}$ قصاد تقدير finite difference: التحليلي $0.04010666$، والعددي $0.04010666$ — الـ chain rule اللي فوق صح.

نقطة عملية المحاضرة بتعديها: الـ hidden units لازم يبدأوا بـ weights عشوائية **مختلفة**. لو $w_{11} = w_{12}$ و $w_{21} = w_{22}$ و $b_1 = b_2$، الوحدتين هيحسبوا نفس الحاجة، وياخدوا نفس الـ gradients، ويفضلوا متطابقين للأبد — عملياً hidden unit واحدة. الـ random initialization بيكسر التماثل ده.
