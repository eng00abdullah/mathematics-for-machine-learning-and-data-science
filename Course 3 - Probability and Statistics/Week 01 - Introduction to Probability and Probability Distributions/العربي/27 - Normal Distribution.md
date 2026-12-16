# 27 - Normal Distribution

الـ **normal (Gaussian) distribution**: منحنى جرس، في كل حتة في statistics والـ ML. حدس الأول: binomial PMFs لـ $n = 2, 3, \dots, 100$ رمية بتتحول لشكل جرس — لـ $n$ كبيرة، Binomial بيتقرب كويس بمنحنى normal. تحقق: $\text{Bin}(100, 0.5)$ عنده $P(X = 50) \approx 0.0796$؛ الـ normal المطابق ($\mu = 50$، $\sigma = 5$) ارتفاع قمته $1/(\sigma\sqrt{2\pi}) \approx 0.0798$.

بناء الـ formula من $e^{-x^2/2}$: انقل المركز لـ $\mu$ (الـ **mean**)، وسّع بـ $\sigma$ (الـ **standard deviation**، الانتشار)، وبعدين اقسم على $\sigma\sqrt{2\pi}$ عشان المساحة تبقى 1:

$$f_X(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x-\mu)^2}{2\sigma^2}}, \qquad X \sim \mathcal{N}(\mu, \sigma^2)$$

لاحظ الاتفاق: الـ parameter التاني هو $\sigma^2$، الـ **variance**، مش $\sigma$. المنحنى متماثل حوالين $\mu$، موجب في كل حتة (صغير جداً في الذيول البعيدة)، والمدى كل الأعداد الحقيقية.

**Standard normal**: $\mu = 0$، $\sigma = 1$. أي normal بيتحول ليها بالـ **standardization**:

$$z = \frac{x - \mu}{\sigma}$$

مثال: $X \sim \mathcal{N}(2, 2.5^2)$، قيمة $x = 7$ بتدي $z = (7-2)/2.5 = 2$، يعني 2 standard deviations فوق الـ mean، $P(X \le 7) \approx 0.977$. الـ standardization بيخليك تقارن متغيرات متقاسة بمقاييس مختلفة.

مساحات تتعرف (قاعدة 68-95-99.7): جوه $1\sigma$: 68.27%، $2\sigma$: 95.45%، $3\sigma$: 99.73%. وكمان $P(Z > 1.96) \approx 0.025$.

الـ chart اللي تحت بيعرض إزاي $\mu$ و $\sigma$ بيغيروا المنحنى، وتظليل 68-95-99.7.

![](../Charts/chart-normal.png)

استخدامات: أطوال، أوزان، IQ، noise قنوات الاتصال، مجاميع تأثيرات independent صغيرة كتير — و models ML كتير بتفترض normality بهدوء، فاتأكد إن ده يناسب الـ data بتاعتك.

> [!note] غلطات في الـ transcript
> تصليحين. (1) التوسيع: الـ transcript بيقول "dividing the exponent by 3" لـ $\sigma = 3$؛ في الـ formula الأس هو $-(x-\mu)^2/(2\sigma^2)$، يعني مقسوم على $2\sigma^2 = 18$. (2) مساحة الـ CDF: الـ transcript بيقول "it can be computed analytically" — الـ normal CDF *معندهاش* closed form ابتدائية، وده بالظبط سبب استخدام الجداول (زمان) والـ software (دلوقتي).
