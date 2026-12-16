# 12 - The inverse function and its derivative

الـ **inverse function** بيلغي اللي الأصلية عملته: لو $f$ بتبعت 3 لـ 5، الـ inverse بتاعها بيبعت 5 راجع لـ 3. صورة Serrano: $f$ بتلبّس شخص قبعة، والـ inverse $g$ بيقلعها.

Notation: $g(x) = f^{-1}(x)$. خد بالك — الـ $-1$ دي مجرد notation، **مش** معناها $1/f(x)$. تطبيق $f$ وبعدين $g$ بيرجع قيمة البداية.

مثال: $f(x) = x^2$ و $g(y) = \sqrt{y}$ ($x$ موجب، الجذر الموجب). النقط بتبدل إحداثياتها: $(1/2, 1/4)$ على $f$ بتقابل $(1/4, 1/2)$ على $g$؛ $(1,1)$ على الاتنين؛ $(3/2, 9/4)$ بتقابل $(9/4, 3/2)$؛ $(\sqrt{3}, 3)$ بتقابل $(3, \sqrt{3})$. رسم الـ inverse هو انعكاس الأصلية على القطر $y = x$.

## Derivatives الـ inverses مقلوبات

خد secant على الشمال slope بتاعه $\Delta f / \Delta x$. تحت الانعكاس، المسافات الأفقية والرأسية بتتبدل، فالـ secant المقابل على اليمين slope بتاعه $\Delta g / \Delta y = \Delta x / \Delta f$. بأخد الـ limit:

$$g'(y) = \frac{1}{f'(x)} \qquad \text{حيث } y = f(x)$$

أمثلة بـ $f(x) = x^2$ و $f'(x) = 2x$ و $g(y) = \sqrt{y}$:

- عند $(1,1)$: $f'(1) = 2$، فـ $g'(1) = 1/2$.
- عند $(2,4)$ / $(4,2)$: $f'(2) = 4$، فـ $g'(4) = 1/4$.

الـ chart اللي تحت بيعرض الانعكاس و tangent slopes المقلوبة.

![](../Charts/chart-inverse-reflection.png)

ده شكله فضول، بس هو بالضبط إزاي بنجيب derivative $\log x$ بعد فيديوهين: log هو inverse $e^x$.

> غلطة في الـ transcript: آخر جملة بتقول "the derivative of $g$ is 1 over the derivative of $x$" — المفروض "of $f$".
