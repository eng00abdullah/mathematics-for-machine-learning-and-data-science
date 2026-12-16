# 24 - Optimization of squared loss - The two powerline problem

Power lines اتنين: زرقا عند موضع $a$، برتقالية عند موضع $b$ (مسافات من الـ origin)، بيت عند موضع $x$. المسافات $x - a$ و $b - x$؛ بما إن $(b-x)^2 = (x-b)^2$، الإشارات مش مهمة بعد التربيع، فاكتب التكلفتين بنفس الطريقة. التكلفة الكلية:

$$C(x) = (x-a)^2 + (x-b)^2$$

تخيل كل تكلفة كمساحة مربع ضلعه المسافة. بعيد شمال زيادة والمربع البرتقالي ضخم؛ بعيد يمين زيادة والمربع الأزرق ضخم؛ في حتة في النص المساحة الكلية أصغر ما يمكن.

## الحل بالـ calculus

$C(x)$ quadratic فاتحة لفوق (معامل $x^2$ هو 2، موجب)، فالـ minimum بتاعها حيث الـ derivative صفر. باستخدام chain rule، $\frac{d}{dx}(x-a)^2 = 2(x-a)$:

$$C'(x) = 2(x-a) + 2(x-b) = 0$$
$$2x - a - b = 0 \qquad\Longrightarrow\qquad x = \frac{a+b}{2}$$

المكان الأمثل بالضبط **midpoint** الـ power lines الاتنين — average مواضعهم. كلمة "average" دي هي التلميح لثلاث خطوط.

الـ chart اللي تحت بيعرض parabolas تكلفة تربيعية بتتجمع لـ parabola كلية واحدة minimum بتاعها عند الـ average (مرسوم لثلاث خطوط، الفيديو الجاي؛ حالة الخطين نفس الصورة بـ parabola أقل).

![](../Charts/chart-squared-loss.png)

> غلطة في الـ transcript: في نص الاشتقاق بيقول "x equal a plus b" قبل ما يصحح لـ $x = (a+b)/2$.
