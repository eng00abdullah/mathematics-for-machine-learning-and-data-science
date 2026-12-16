# 25 - Optimization of squared loss - The three powerline problem

ثلاث power lines عند مواضع $a$ و $b$ و $c$؛ بيت عند $x$. نفس المنطق، الإشارات مش مهمة بعد التربيع:

$$C(x) = (x-a)^2 + (x-b)^2 + (x-c)^2$$

خمّن الأول: بنمط الخطين، الإجابة لازم تبقى الـ average $\frac{a+b+c}{3}$. الرياضيات بتأكدها. Derivative يساوي صفر:

$$C'(x) = 2(x-a) + 2(x-b) + 2(x-c) = 0$$
$$3x - a - b - c = 0 \qquad\Longrightarrow\qquad x = \frac{a+b+c}{3}$$

هندسياً: كل حد parabola قاعدة فوق الـ power line بتاعها، الارتفاع عند $x$ هو تكلفة التوصيلة دي. جمع الارتفاعات التلاتة يديلك parabola أكبر واحدة (المنحنى الأسود)، الـ minimum بتاعها — tangent أفقي — قاعد عند الـ average.

الـ chart اللي تحت بيرسم ده بالضبط، بمواضع خطوط توضيحية $a=1$ و $b=4$ و $c=7$، فالأمثل $x = 4$ بتكلفة كلية $9 + 0 + 9 = 18$ (متأكد في `week01_code.py`، بما فيه grid search).

![](../Charts/chart-squared-loss.png)

## التعميم

بـ $n$ power lines عند $a_1, \dots, a_n$، نفس الاشتقاق يديلك $x = \frac{a_1 + \dots + a_n}{n}$: **القيمة اللي بتصغّر مجموع مربعات المسافات هي الـ average**. ده الـ squared loss شغال — هيظهر تاني لما نركّب models، حيث "power lines" بتبقى data points و $x$ بيبقى model parameter.

> غلطة في الـ transcript: إجابة الـ quiz متقري "$(x-a)^2 + (x+b)^2 + (x-c)^2$" — الحد اللي في النص المفروض $(x-b)^2$.
