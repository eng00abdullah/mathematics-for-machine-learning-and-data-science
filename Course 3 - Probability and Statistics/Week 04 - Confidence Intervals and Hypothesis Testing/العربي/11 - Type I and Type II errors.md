# 11 - Type I and Type II errors

أي قرار مبني على معلومات جزئية ممكن يغلط، بطريقتين بالظبط. للـ spam filter، مع $H_0$ = "ham" و $H_1$ = "spam":

|  | الحقيقة: $H_0$ (ham) | الحقيقة: $H_1$ (spam) |
|---|---|---|
| رفض $H_0$ (spam box) | **Type I error** (false positive) | صح |
| عدم رفض $H_0$ (inbox) | صح | **Type II error** (false negative) |

- **Type I error**: رفض $H_0$ وهي كانت صح فعلاً — إيميل كويس راح الـ spam box.
- **Type II error**: عدم رفض $H_0$ وهي كانت غلط فعلاً — إيميل spam نزل في الـ inbox.

مش هتعرف أبداً وقعت في أنهي خلية، لأنك متعرفش الـ ground truth. كل اللي تقدر تعمله تصمم الـ test بحيث احتمالات الخطأ تفضل تحت مستويات تقدر تتحملها.

## Significance level alpha

الخطأين مش زي بعض في السوء. خسارة إيميل كويس للأبد أسوأ من رؤية spam واحد، فأخطاء Type I هي اللي تتحكم فيها بإحكام. أقصى احتمال Type I error مستعد تتحمله هو الـ **significance level** $\alpha$:

$$\alpha = P(\text{reject } H_0 \mid H_0 \text{ true})$$

قيم معتادة: $\alpha = 0.05$ أو $0.01$. الأطراف بتوضح ليه هو اختيار تصميمي: $\alpha = 0$ يعني متسميش حاجة spam أبداً (مفيش Type I errors، بس كل spam بيعدي)، و $\alpha = 1$ يعني سمي كل حاجة spam (كل إيميل ham يبقى Type I error). الاتنين ملهمش لازمة.

المشكلة: لحجم عينة ثابت، تنزيل $\alpha$ بيرفع احتمال Type II error. فيه trade-off، و $\alpha$ هي مكان ما بتظبطها. وهي كمان بتحدد عتبة القرار: الأدلة لازم تبقى قوية قد إيه قبل ما ترفض $H_0$.

الـ chart اللي تحت بيوري الخطأين لـ test الطول المستخدم في الفيديوهات الجاية ($H_0$: $\mu = 66.7$، right-tailed، $\alpha = 0.05$، critical value يساوي 68.26)، في سيناريو إن الـ mean الحقيقي فعلاً 70. المنطقة الحمرا هي $\alpha = 0.05$؛ والمنطقة البرتقالي شمال الـ critical value تحت منحنى $\mu = 70$ هي احتمال Type II، $\beta \approx 0.033$.

![](../Charts/chart-type-errors.png)

الفيديو الجاي: التلات أشكال اللي الـ test ممكن ياخدها — right-tailed و left-tailed و two-tailed.
