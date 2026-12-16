# 05 - Gradients and maxima-minima

الـ gradient بيلاقي minima و maxima functions متعددة المتغيرات بنفس طريقة الـ derivative لمتغير واحد: ساويه بصفر وحل.

## تذكير بمتغير واحد

لـ $f(x) = x^2$، الـ minimum عند ما الـ slope صفر. حل $f'(x) = 2x = 0$ هتاخد $x = 0$.

## متغيرين

لـ $f(x, y) = x^2 + y^2$، عند الـ minimum الـ tangent plane بيبقى parallel للأرضية. ده بيحصل عند كل local minimum و maximum. Parallel للأرضية يعني خطين الـ tangent في الشريحتين مسطحين، فالـ partial derivatives الاتنين صفر:

$$\frac{\partial f}{\partial x} = 2x = 0, \qquad \frac{\partial f}{\partial y} = 2y = 0$$

الحل بيديك $(x, y) = (0, 0)$، قاع الـ bowl.

الـ chart اللي تحت بيحط الحالتين جنب بعض: tangent line مسطح في متغير واحد، والـ partial derivatives الاتنين صفر في متغيرين.

![](../Charts/chart-gradient-zero-minimum.png)

بمتغيرات أكتر نفس الفكرة بمعادلات أكتر: function بـ12 متغير محتاجة الـ12 partial derivatives كلهم يساووا صفر عند minimum أو maximum.

فالوصفة: ساوي كل partial derivative بصفر، حل نظام المعادلات، والحلول هي مرشحينك للـ minima والـ maxima. أحياناً حل النظام سهل، وأحياناً بياخد شغل، وأحياناً (بعدين في الأسبوع ده) مش عملي أصلاً، وهنا بييجي دور gradient descent.
