# 17 - Existence of the derivative

مش كل function ليها derivative في كل حتة. الـ function **differentiable عند نقطة** لو تقدر ترسم tangent *وحيد* هناك؛ differentiable على فترة لو ده حاصل عند كل نقطة في الفترة. ثلاث طرق للفشل:

## 1. Corner أو cusp

$f(x) = |x|$: يعني $x$ لـ $x \ge 0$ و $-x$ لـ $x < 0$ (فـ $|7| = 7$ و $|-7| = 7$). Differentiable في كل حتة إلا الـ origin، حيث الـ slope الشمال $-1$ واليمين $+1$، ومفيش tangent واحد ينفع. نسخة الـ quiz: function فيها corner عند $x = 1$ مش differentiable عند $x = 1$ (وبالتالي مش differentiable كـ function كلها). اختبار القلم: لو لازم تقف وتلف corner وانت بترسم، مفيش derivative هناك.

## 2. Jump discontinuity

مثال: $f(x) = 2$ لـ $x < -1$، و $f(x) = x + 1$ لـ $x > -1$. عند $x = -1$ الرسم بينط؛ لازم ترفع القلم. Function مش continuous عند نقطة مش differentiable هناك — مفيش tangent معقول.

## 3. Vertical tangent

$f(x) = x^{1/3}$ شكلها ناعمة، بس عند الـ origin الـ tangent رأسي. الخط الرأسي slope بتاعه undefined (rise على run صفر — "infinity" مش رقم)، فـ $f$ مش differentiable عند $x = 0$.

الـ chart اللي تحت بيعرض طرق الفشل التلاتة جنب بعض.

![](../Charts/chart-non-differentiable.png)

ملخص: corners/cusps و jump discontinuities و vertical tangents هي حالات الـ non-differentiable التلاتة اللي تتعرف من النظرة. ده مهم بعدين: الـ optimization بـ "derivative = 0" بيدور بس في النقط اللي الـ derivative موجود فيها.
