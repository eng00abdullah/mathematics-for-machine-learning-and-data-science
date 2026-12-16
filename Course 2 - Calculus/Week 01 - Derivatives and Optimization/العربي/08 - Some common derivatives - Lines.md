# 08 - Some common derivatives - Lines

هدف الفيديوهات الجاية: derivatives الـ functions اللي نعرفها فعلاً — constants و lines و quadratics و polynomials و exponentials و logarithms و trig. كلهم derivatives بسيطة وحلوة.

## Constant function

$f(x) = c$، خط أفقي ($c$ ممكن تبقى $-173.5$، أي حاجة، طالما عمرها ما بتتغير). الـ tangent في كل مكان هو الخط نفسه. الـ slope بين أي نقطتين: $\Delta y = c - c = 0$، فـ:

$$\frac{\Delta y}{\Delta x} = 0 \qquad\Longrightarrow\qquad f'(x) = 0$$

## خط عام

$f(x) = ax + b$، حيث $a$ الـ slope و $b$ الـ $y$-intercept. الـ tangent عند كل نقطة هو الخط نفسه، فالـ derivative لازم يبقى $a$ بس. بالتحقق بالتعريف، باستخدام النقطتين $(x, ax+b)$ و $(x+\Delta x,\ a(x+\Delta x)+b)$:

$$\frac{\Delta y}{\Delta x} = \frac{a(x+\Delta x)+b - (ax+b)}{\Delta x} = \frac{a\Delta x}{\Delta x} = a$$

إذن:

$$f(x) = ax + b \qquad\Longrightarrow\qquad f'(x) = a$$

لاحظ إن الـ intercept $b$ اختفى — تزحيح خط لفوق أو لتحت مش بيغير الـ slope بتاعه. (دي كمان قاعدة الـ constant مستخبية جوه: $b$ لوحدها derivative بتاعها صفر.)

> غلطة في الـ transcript: إحداثيات النقطة التانية والبسط متلخبطين في الـ transcript ("a x plus Delta x b plus b")؛ التوسيع الصح هو اللي فوق. وكمان "this line has a slope of eight" سماع غلط لـ "slope of $a$".
