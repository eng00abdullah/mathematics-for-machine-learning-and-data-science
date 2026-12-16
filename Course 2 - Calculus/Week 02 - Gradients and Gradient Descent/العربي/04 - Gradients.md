# 04 - Gradients

الـ gradient هو كل الـ partial derivatives متجمعة في vector واحد. مفيش حساب جديد، مجرد تجميعة مرتبة.

لـ $f(x, y) = x^2 + y^2$ الـ partial derivatives هما $\frac{\partial f}{\partial x} = 2x$ و $\frac{\partial f}{\partial y} = 2y$، فالـ gradient هو الـ vector

$$\nabla f = \begin{pmatrix} 2x \\ 2y \end{pmatrix}$$

الرمز $\nabla$ اسمه nabla. عموماً $\nabla f$ هو vector الـ partial derivatives بالنسبة لكل متغير: مدخلين لمتغيرين، و17 مدخل لـ17 متغير.

الـ gradient كمان وصف كويس للـ tangent plane، لأن مدخلاته هما slopes خطين الـ tangent اللي بيكونوا الـ plane.

## تمرين

هات gradient $f(x, y) = x^2 + y^2$ عند النقطة $(2, 3)$.

عوض $x = 2$ و $y = 3$ في $(2x, 2y)$: الـ gradient يساوي $(4, 6)$.

الـ chart اللي تحت بيعرض أسهم الـ gradient على دوائر الـ contours بتاعة $x^2 + y^2$. بيشاوروا لبره مباشرة، عابرين الـ contours، في الاتجاه اللي $f$ بتكبر فيه أسرع حاجة.

![](../Charts/chart-gradient-contours.png)

اتجاه الصعود ده هو الحقيقة الأساسية لبعدين: الـ negative gradient $-\nabla f$ بيشاور لتحت، وده بالضبط مكان خطوة gradient descent.
