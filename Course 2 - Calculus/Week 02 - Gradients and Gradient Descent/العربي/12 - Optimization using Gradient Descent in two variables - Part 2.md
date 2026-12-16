# 12 - Optimization using Gradient Descent in two variables - Part 2

Gradient descent في متغيرين هو طريقة المتغير الواحد مع استبدال الـ derivative بالـ gradient.

## ليه الـ negative gradient

عند موقعك فيه خطين tangent، واحد لكل شريحة، بـ slopes هما الـ partial derivatives الاتنين. مرسومين على الأرضية كـ vectors ومتجمعين، بيدوك الـ gradient $\nabla f$.

الـ gradient بيشاور في اتجاه أشد صعود (steepest ascent): خطوة صغيرة واحدة في الناحية دي توصلك لأحر حتة ممكن توصلها في خطوة صغيرة واحدة. انت عايز العكس، فاتحرك في اتجاه الـ negative gradient $-\nabla f$، اتجاه أشد نزول (steepest descent). كبر الخطوة بالـ learning rate $\alpha$:

$$(x_1, y_1) = (x_0, y_0) - \alpha \, \nabla f(x_0, y_0)$$

بالضبط معادلة المتغير الواحد، بالـ gradient مكان الـ derivative.

## على الساونا

$$T(x, y) = 85 - \frac{1}{90} x^2 (x - 6) \, y^2 (y - 6)$$

الـ partial derivatives اتحسبت قبل كده في فيديو الساونا اللي فات، فالـ gradient هو الاتنين دول محطوطين في vector:

$$\nabla T = \begin{pmatrix} -\frac{1}{90} x (3x - 12) y^2 (y - 6) \\ -\frac{1}{90} x^2 (x - 6) y (3y - 12) \end{pmatrix}$$

ابدأ عند $(0.5, 0.6)$ بـ learning rate $\alpha = 0.05$. الـ gradient هناك حوالي $(-0.1134, -0.0935)$، وخطوة واحدة بتنزل عند

$$(0.5057, \ 0.6047)$$

أقرب شوية للـ minimum. كرر مرات كتير هتقرب جداً من $(4, 4)$.

الـ chart اللي تحت بيعرض المسار كله من نقطة بداية المحاضرة والـ learning rate بتاعها، على خريطة حرارة الساونا.

![](../Charts/chart-gradient-descent-2d-path.png)

## الخوارزمية، ونفس التحذيرات

1. اختار learning rate $\alpha$ ونقطة بداية $(x_0, y_0)$.
2. حدث: $(x_k, y_k) = (x_{k-1}, y_{k-1}) - \alpha \, \nabla f(x_{k-1}, y_{k-1})$.
3. كرر لحد ما تقرب كفاية من الـ minimum؛ تعرف لأن الخطوات بتبقى صغيرة جداً.

العيوب بتتنقل من متغير واحد: ممكن تنتهي في local minimum بدل الـ global. البدء من كذا حتة مختلفة جداً بيساعد: في صورة المحاضرة، ثلاث بدايات بينزلوا في ثلاث local minima مختلفة، واحدة منهم الـ global minimum. لسه مفيش طريقة تتأكد إنك لقيت الـ global minimum، بس بتشغيلات كتير أحسن نتيجة غالباً كويسة جداً.

> غلطات في الـ transcript: الملخص بيسميها "gradient ascent algorithm" مرة (هي descent)، والخطوة متوصفة إنها حركة "في اتجاه الـ gradient" حيث المعادلة بتطرحه صح. (`week02_code.py` بيطلع الخطوة الأولى $(0.5057, 0.6047)$ وبيوصل لـ $(4, 4)$ بـ $T = 73.6222$.)
