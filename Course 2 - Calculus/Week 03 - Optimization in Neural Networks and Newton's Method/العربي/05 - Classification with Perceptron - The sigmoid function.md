# 05 - Classification with Perceptron - The sigmoid function

الـ sigmoid

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

بتاخد خط الأعداد كله (المحور الأفقي) للفترة $(0, 1)$ (المحور الرأسي)، بـ asymptotes عند 0 و 1: عمرها ما بتلمسهم بالظبط، كل output بينهم تماماً. علامات مهمة:

- $\sigma(0) = \frac{1}{1 + e^{0}} = \frac12$
- $\sigma(1000)$ قريبة جداً من 1
- $\sigma(-1000)$ قريبة جداً من 0
- $\sigma(2) \approx 0.8808$ و $\sigma(-2) \approx 0.1192$ (من الكود)

## المشتقة هي الحتة الحلوة

هنشتق الدالة دي على طول، فمهم إن مشتقتها تبقى بسيطة. اكتب $\sigma(z) = (1 + e^{-z})^{-1}$ واستخدم chain rule:

$$\sigma'(z) = -1 \cdot (1 + e^{-z})^{-2} \cdot \frac{d}{dz}\left(1 + e^{-z}\right) = -(1 + e^{-z})^{-2} \cdot \left(-e^{-z}\right) = \frac{e^{-z}}{(1 + e^{-z})^2}$$

دلوقتي الحركة: زود واطرح 1 في البسط، $e^{-z} = (1 + e^{-z}) - 1$، وقسم:

$$\sigma'(z) = \frac{1 + e^{-z}}{(1 + e^{-z})^2} - \frac{1}{(1 + e^{-z})^2} = \frac{1}{1 + e^{-z}} - \left(\frac{1}{1 + e^{-z}}\right)^2$$

طلع $\frac{1}{1+e^{-z}}$ عامل مشترك، وهي بالظبط $\sigma(z)$:

$$\sigma'(z) = \sigma(z)\,\big(1 - \sigma(z)\big)$$

مشتقة الـ sigmoid هي الـ sigmoid في واحد ناقص الـ sigmoid. مفيش exponentials فاضلة — لو حسبت $\sigma(z)$ أصلاً في الـ forward pass، المشتقة ضربة واحدة.

الـ chart اللي تحت بيعرض المنحنيين. المشتقة نتوء قمته عند $z = 0$ بقيمة $\sigma(0)(1-\sigma(0)) = 0.25$، وبتختفي تقريباً في الذيول المسطحة. الاختفاء ده مهم بعدين: لما $\hat{y}$ تتشبع قريب من 0 أو 1، الـ gradients اللي معدية على الـ sigmoid بتصغر جداً (مشكلة الـ vanishing gradient).

![](../Charts/chart-sigmoid.png)
