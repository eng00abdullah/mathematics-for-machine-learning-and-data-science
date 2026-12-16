# 15 - Hessians and concavity

متغير واحد: $f''(x) > 0$ concave up و local minimum؛ $f''(x) < 0$ concave down و local maximum؛ $f''(x) = 0$ غير حاسم. متغيرات كتير بتشتغل بنفس الطريقة، بس "موجب" و "سالب" دلوقتي على matrix — وللـ matrix، بتشيك على الـ **eigenvalues** بتاعتها.

## الطبق (bowl): positive definite

$f(x,y) = 2x^2 + 3y^2 - xy$ من الفيديو اللي فات، الـ minimum عند $(0,0)$، والـ Hessian $H = \begin{pmatrix} 4 & -1 \\ -1 & 6 \end{pmatrix}$. الـ eigenvalues من $\det(H - \lambda I) = 0$:

$$(4-\lambda)(6-\lambda) - 1 = \lambda^2 - 10\lambda + 23 = 0 \;\Longrightarrow\; \lambda = 5 \pm \sqrt{2} \approx 6.41,\ 3.59$$

الاتنين موجبين: الـ matrix **positive definite**، والدالة concave up (طبق)، و $(0,0)$ minimum.

## القبة (dome): negative definite

$f(x,y) = -2x^2 - 3y^2 - xy + 15$، الـ maximum عند $(0,0)$. الـ gradient $(-4x - y,\ -x - 6y)$، والـ Hessian $\begin{pmatrix} -4 & -1 \\ -1 & -6 \end{pmatrix}$، والـ eigenvalues

$$\lambda = -5 \pm \sqrt{2} \approx -3.59,\ -6.41$$

الاتنين سالبين: **negative definite**، concave down (قبة)، و $(0,0)$ maximum.

> تصحيح: المحاضرة بتقول الـ eigenvalues هي $-3.49$ و $-6.41$. الأولى $-3.59$ ($-5 + \sqrt2$)، مراية حالة الطبق.

## الـ saddle

$f(x,y) = 2x^2 - 2y^2$، الـ saddle / شيبسي البطاطس. الـ gradient $(4x, -4y)$ — المحاضرة بتقولها "4x ناقص 4y"، بس هو vector بالمكونين دول. الـ Hessian $\begin{pmatrix} 4 & 0 \\ 0 & -4 \end{pmatrix}$، والـ eigenvalues $4$ و $-4$: واحد موجب وواحد سالب. النقطة $(0,0)$ **saddle point** — minimum في اتجاه $x$، و maximum في اتجاه $y$، ولا حاجة عموماً.

## الاختبار، كل الحالات

عند critical point ($\nabla f = 0$)، بص على eigenvalues الـ Hessian:

| الـ eigenvalues | الشكل | النتيجة |
|---|---|---|
| كلها $> 0$ | طبق، concave up | local minimum |
| كلها $< 0$ | قبة، concave down | local maximum |
| شوية $> 0$ وشوية $< 0$ | saddle | saddle point — لا max ولا min |
| شوية $= 0$ (والباقي نفس الإشارة) | اتجاه مسطح | غير حاسم، محتاج شغل أكتر |

> تصحيح: ملخص المحاضرة بيحط حالة الإشارات المختلطة مع "غير حاسم"، وبعدين بيقول صح إنك بتاخد saddle. الإشارات المختلطة حاسمة فعلاً: هي saddle point. الـ eigenvalue الصفر بس هو اللي بيخلي الاختبار غير حاسم (زي $f'' = 0$ في متغير واحد).

الـ chart اللي تحت بيعرض الدوال التلاتة كـ contour plots. الطبق والقبة عندهم contours بيضاوية مقفولة حوالين المركز؛ و contours الـ saddle hyperbolas بتفتح في اتجاهات عكس بعض.

![](../Charts/chart-hessian-shapes.png)

لـ $n$ متغير مفيش حاجة بتتغير مفاهيمياً: $n$ eigenvalues، كلها موجبة للـ minimum، وكلها سالبة للـ maximum.
