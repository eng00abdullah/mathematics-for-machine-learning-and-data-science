# 19 - Relationship between MAP, MLE and Regularization

فيديو الحصاد: regularization *هو* MAP estimation بـ Gaussian prior على الـ coefficients.

## الإعداد

تلات models بيظبطوا البيانات — خط، quadratic، polynomial درجة 10. بـ likelihood $P(\text{data} \mid \text{model})$ لوحده، الدرجة 10 بيكسب (أحسن fit). بس اسأل دلوقتي كمان: الـ model ده كان محتمل قد إيه أصلاً؟ الـ models البسيطة أرجح من المعقدة، فاضرب:

$$P(\text{data} \mid \text{model}) \times P(\text{model})$$

بـ $P(\text{model})$ معقول الكسبان بيقلب للـ quadratic — نفس القلبة اللي regularization عملها في محاضرة 13.

## العقوبة جاية منين

قول كل coefficient $a_i$ مسحوب من standard normal، $a_i \sim N(0,1)$. ساعتها

$$P(\text{model}) = \prod_i \frac{1}{\sqrt{2\pi}} e^{-a_i^2/2}$$

الـ coefficients الكبيرة مستبعدة تحت الـ prior ده — ده تفضيل البساطة، متعمل بدقة. ومن محاضرة 12، بـ Gaussian noise،

$$P(\text{data} \mid \text{model}) \propto e^{-\frac{1}{2}\sum_i d_i^2}$$

MAP بيكبّر الحاصل. خد logs (الضرب بيبقى جمع)، ارمي الثوابت:

$$\log P(\text{data}\mid\text{model}) + \log P(\text{model}) = -\frac{1}{2}\sum_i d_i^2 \;-\; \frac{1}{2}\sum_i a_i^2 + \text{const}$$

تكبير ده = تصغير

$$\sum_i d_i^2 + \sum_i a_i^2 = \text{squared loss} + \text{L2 penalty}$$

ده ridge regression. التطابق دقيق:

| Bayesian (MAP) | ممارسة ML |
|---|---|
| تكبير $P(\text{data} \mid \text{model})$ | تصغير squared loss |
| تكبير $P(\text{model})$، Gaussian prior | تصغير $\sum a_i^2$ (عقوبة L2) |
| نسبة قوة الـ prior لvariance الـ noise | regularization parameter $\lambda$ |

Prior أضيق (variance أصغر) معناه اعتقاد أقوى إن الـ coefficients صغيرة، يعني $\lambda$ أكبر. MLE هو الحالة الخاصة $\lambda = 0$ — مفيش prior، مفيش عقوبة.

`week03_code.py` بيفحص ده رقمياً: على بيانات simulated أوزان MLE هي $(2.184, -1.023, 0.859)$؛ ridge بـ $\lambda = 5$ بيصغّرهم لـ $(1.852, -0.731, 0.752)$، وأوزان ridge فعلاً بتدي القيمة الأقل لـ SSE $+ \lambda\sum a_i^2$ (48.06 مقابل 53.63). التصغير كل ما $\lambda$ تكبر:

![](../Charts/chart-map-vs-mle-ridge.png)

فأما تضيف weight decay لـ neural network، إنت — تقولها أو لا — حاطط Gaussian prior على الأوزان وبتعمل MAP.
