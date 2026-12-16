# Cheat Sheet - Week 03: Optimization in Neural Networks and Newton's Method

## الـ perceptron

$$z = w_1 x_1 + w_2 x_2 + b$$

| المهمة | الـ output | الـ loss |
|---|---|---|
| Regression | $\hat{y} = z$ | $L = \frac12 (y-\hat{y})^2$ |
| Classification | $\hat{y} = \sigma(z)$ | $L = -\big[y\log\hat{y} + (1-y)\log(1-\hat{y})\big]$ |

الـ weights = أهمية كل feature (سالب = ارتباط عكسي)، و $b$ = bias. Loss الـ dataset = مجموع أو متوسط losses النقط.

## Sigmoid

$$\sigma(z) = \frac{1}{1+e^{-z}}, \qquad \sigma'(z) = \sigma(z)\big(1-\sigma(z)\big)$$

$\sigma(0) = 0.5$ و $\sigma(2) \approx 0.8808$ و $\sigma(-2) \approx 0.1192$، وأقصى مشتقة $0.25$ عند $z=0$، والمشتقة $\approx 0$ في الذيول (vanishing gradient).

## الـ gradients (الشكل النضيف، للمهمتين)

$$\frac{\partial L}{\partial w_i} = -(y-\hat{y})\,x_i, \qquad \frac{\partial L}{\partial b} = -(y-\hat{y})$$

الـ update: $w_i \leftarrow w_i + \alpha\,(y-\hat{y})\,x_i$ و $b \leftarrow b + \alpha\,(y-\hat{y})$. في الـ classification ده جاي من $\frac{\partial L}{\partial \hat{y}} = -\frac{y-\hat{y}}{\hat{y}(1-\hat{y})}$ وهي بتلغي $\hat{y}(1-\hat{y})$ من مشتقة الـ sigmoid.

## Neural network (2-2-1)

$$z_i = w_{1i}x_1 + w_{2i}x_2 + b_i, \quad a_i = \sigma(z_i) \ (i=1,2), \qquad z = w_1a_1 + w_2a_2 + b, \quad \hat{y} = \sigma(z)$$

$$\frac{\partial L}{\partial w_1} = -(y-\hat{y})a_1, \quad \frac{\partial L}{\partial b} = -(y-\hat{y}), \quad \frac{\partial L}{\partial w_{11}} = -(y-\hat{y})\,w_1\,a_1(1-a_1)\,x_1, \quad \frac{\partial L}{\partial b_1} = -(y-\hat{y})\,w_1\,a_1(1-a_1)$$

(الباقي بتبديل الـ subscripts). الـ **backpropagation** = chain rule من الـ output لورا، مع إعادة استخدام derivatives متخزنة. ابدأ الـ hidden units بـ weights عشوائية مختلفة وإلا هيفضلوا متطابقين للأبد.

## Newton's method

جذر $f$: $\;x_{k+1} = x_k - \dfrac{f(x_k)}{f'(x_k)}$. Minimum $g$: $\;x_{k+1} = x_k - \dfrac{g'(x_k)}{g''(x_k)}$ (أصفار $g'$ هي المرشحين).

متغيرات كتير: $\;\mathbf{p}_{k+1} = \mathbf{p}_k - H(\mathbf{p}_k)^{-1}\nabla f(\mathbf{p}_k)$ — في الكود حل $H\mathbf{d} = \nabla f$، متقلبش. سريع (الـ error بيتربع تقريباً قريب من الإجابة؛ وبالظبط في خطوة واحدة على quadratic) بس ممكن يتباعد، وينفجر لو المشتقة/الـ Hessian قريبة من singular، ويوصل لـ max أو saddle. وغالي لـ $n$ ضخمة، عشان كده الـ deep learning بيستخدم gradient descent.

## المشتقة التانية والـ Hessian

$f'$: بتزيد/بتقل. $f''$: concave up ($>0$، convex) / concave down ($<0$). عند $f'(x)=0$: $f''>0$ local min، و $f''<0$ local max، و $f''=0$ غير حاسم.

$$H = \begin{pmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{pmatrix}, \qquad f_{xy} = f_{yx} \text{ (متماثلة)}$$

عند $\nabla f = 0$، بـ eigenvalues الـ $H$: كلها $>0$ positive definite وطبق و local min؛ كلها $<0$ negative definite وقبة و local max؛ إشارات مختلطة saddle point؛ أي واحدة $=0$ غير حاسم.

## أرقام تفتكرها من المحاضرات

- البيوت: $(1000, \$20k), (2000, \$30k), (3000, \$50k)$، والأوض $2,4,7$؛ الـ model بيتوقع $\$15k, \$30k, \$45k$. أحسن خط feature واحدة (مصغر): $w = 1.5$ و $b = \frac13$.
- بيانات الفضائيين: $(3,0)$ happy و $(0,2)$ sad و $(1,3)$ sad و $(2,1)$ happy. بعد التدريب: $w \approx (4.36, -3.61)$ و $b \approx 0.373$ و log loss $0.00186$.
- مثال نص التدريب: $w_1=4.5, w_2=1.5, b=2$ و $x=(1,3)$ و $y=0$ بيدي $z=11$ و $\hat{y} \approx 0.99998$ و log loss $\approx 11.0$.
- Newton على $g(x) = e^x - \ln x$ من $x_0 = 0.05$: $0.0972, 0.1832, 0.3205, 0.4773, 0.5578, 0.5671$ (ثابت omega $0.567143$).
- مثال الـ Hessian $f = 2x^2+3y^2-xy$: $H = \begin{pmatrix}4&-1\\-1&6\end{pmatrix}$، والـ eigenvalues $5\pm\sqrt2 \approx 6.41, 3.59$.
- العربية: أبعد نقطة $3.75$ km عند 6 دقائق، والبيت عند 11 دقيقة؛ العجلات $1500$ و $0$ و $-3000$ و $0$ km/h².
