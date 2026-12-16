# 03 - Regression with a perceptron - Gradient Descent

دلوقتي نصغر الـ loss بـ gradient descent. بـ learning rate اسمه $\alpha$، كل parameter بيخطي عكس الـ partial derivative بتاعته:

$$w_1 \leftarrow w_1 - \alpha \frac{\partial L}{\partial w_1}, \qquad w_2 \leftarrow w_2 - \alpha \frac{\partial L}{\partial w_2}, \qquad b \leftarrow b - \alpha \frac{\partial L}{\partial b}$$

ابدأ من قيم ما، احسب الـ gradients التلاتة، حدث، وكرر. كل خطوة بتدي model بـ loss أصغر؛ اعمل ده وقت كفاية والـ weights هتبقى كويسة جداً.

## الـ derivatives، بـ chain rule

افتكر $\hat{y} = w_1 x_1 + w_2 x_2 + b$ و $L = \tfrac12 (y - \hat{y})^2$. الـ $L$ بتعتمد على $w_1$ عن طريق $\hat{y}$ بس، فـ

$$\frac{\partial L}{\partial w_1} = \frac{\partial L}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial w_1}$$

ونفس الشكل لـ $w_2$ و $b$. محتاجين أربع حتت بس، لأن $\partial L / \partial \hat{y}$ بتتكرر تلات مرات. تقسيمها كده أسهل بكتير من اشتقاق الكل مرة واحدة.

أول حتة، بـ chain rule (الـ $\tfrac12$ بتلغي الـ 2، ومشتقة اللي جوه $y - \hat{y}$ بالنسبة لـ $\hat{y}$ هي $-1$):

$$\frac{\partial L}{\partial \hat{y}} = -(y - \hat{y})$$

التلاتة التانيين سهلين، لأن أي حاجة مش فيها المتغير تبقى ثابت:

$$\frac{\partial \hat{y}}{\partial b} = 1, \qquad \frac{\partial \hat{y}}{\partial w_1} = x_1, \qquad \frac{\partial \hat{y}}{\partial w_2} = x_2$$

اضربهم في بعض:

$$\frac{\partial L}{\partial b} = -(y - \hat{y}), \qquad \frac{\partial L}{\partial w_1} = -(y - \hat{y})\,x_1, \qquad \frac{\partial L}{\partial w_2} = -(y - \hat{y})\,x_2$$

## خطوة الـ update

بالتعويض في gradient descent، الإشارات السالبة بتتلغي:

$$w_1 \leftarrow w_1 + \alpha\,(y - \hat{y})\,x_1, \qquad w_2 \leftarrow w_2 + \alpha\,(y - \hat{y})\,x_2, \qquad b \leftarrow b + \alpha\,(y - \hat{y})$$

اقراها ببساطة: لو التوقع قليل ($y > \hat{y}$)، زق الـ weights لفوق، أكتر للـ features الأكبر؛ لو عالي، زقهم لتحت. ولو التوقع صح أصلاً، مفيش حاجة بتتغير.

الـ chart اللي تحت بيشغل ده على التلات بيوت بـ model الـ feature الواحدة $\hat{y} = wx + b$ (وحدات مصغرة، البداية $w = b = 0$، و $\alpha = 0.1$، والـ gradients متوسط على التلات نقط). الخط بيلف ناحية البيانات ومتوسط الـ loss بينزل من $6.33$ لـ $0.0278$ في 500 خطوة، ويوصل لـ $w \approx 1.4997$ و $b \approx 0.3340$ — عملياً الـ least-squares optimum اللي هو $w = 1.5$ و $b = \tfrac13$.

![](../Charts/chart-loss-descent.png)

كده تدريب الـ regression خلص: perceptron، و loss، و chain rule، و gradient descent. الـ classification بعد كده، بمكون إضافي واحد.
