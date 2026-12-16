# 02 - Partial derivatives - Part 1

الـ partial derivative هو derivative عادي بعد ما تجمد كل المتغيرات التانية. اقطع السطح شريحة، و slope الـ tangent line في الشريحة دي هو الـ partial derivative.

## الصورة

خد $f(x, y) = x^2 + y^2$ مرسومة في 3D. اقطعها بـ vertical plane هتاخد parabola، function بمتغير واحد، مع tangent line. اقطعها في الاتجاه التاني هتاخد parabola تانية مع tangent line تاني. الـ slopes الاتنين هما الـ partial derivatives الاتنين.

الـ chart اللي تحت بيعرض الشريحتين اللي بيعدوا من النقطة $(2, 4)$: تثبيت $y = 4$ على الشمال، وتثبيت $x = 2$ على اليمين.

![](../Charts/chart-partial-derivative-slices.png)

## الحساب

ثبت $y$ (قول $y = 4$، بس القيمة مش مهمة) واعتبره constant. ساعتها $f$ بتبقى function في $x$ بس:

$$\frac{\partial f}{\partial x} = 2x + 0 = 2x$$

لأن $y^2$ بقى constant و derivative الـ constant صفر.

ثبت $x$ بدل كده واشتق بالنسبة لـ $y$:

$$\frac{\partial f}{\partial y} = 0 + 2y = 2y$$

الترميز: $\frac{\partial f}{\partial x}$ أو $f_x$ للـ partial derivative بالنسبة لـ $x$، و $\frac{\partial f}{\partial y}$ أو $f_y$ للي بالنسبة لـ $y$. الرمز $\partial$ هو اللي بيعلمها إنها partial.

Function بعشر متغيرات ليها عشر partial derivatives، واحد لكل متغير.

## الخطوتين على مهل

لـ $f(x, y) = x^2 + y^2$:

1. اعتبر المتغير التاني constant. لـ $\frac{\partial f}{\partial x}$، $y$ constant، فـ $y^2$ ممكن يبقى $1$: فكر في الـ function على إنها $x^2 + 1$.
2. اشتق بالقواعد العادية. $\frac{\partial f}{\partial x} = 2x$.

نفس الكلام للتاني: $x$ constant، فكر في الـ function على إنها $1 + y^2$ (أو $7 + y^2$، أي constant)، فـ $\frac{\partial f}{\partial y} = 2y$.

> غلطة في الـ transcript: الترميز متقري مرة "di f over di y" أثناء الاشتقاق بالنسبة لـ $x$؛ الصح $\frac{\partial f}{\partial x}$.
