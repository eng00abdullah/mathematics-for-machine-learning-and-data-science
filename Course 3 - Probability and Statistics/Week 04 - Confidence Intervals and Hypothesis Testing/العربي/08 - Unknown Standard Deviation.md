# 08 - Unknown Standard Deviation

كل اللي فات افترض $\sigma$ معروفة، وده تقريباً مش بيحصل أبداً. الحل تعويضة واحدة وتعديلة واحدة.

## استبدل sigma بـ s، و z بـ t

قدر $\sigma$ من العينة نفسها، باستخدام الـ sample standard deviation $s$. بس ساعتها الكمية الـ standardised

$$T = \frac{\bar{X} - \mu}{s/\sqrt{n}}$$

مبقتش بتتبع standard normal — $s$ نفسها random، وده بيزود uncertainty إضافية. بدل كده $T$ بتتبع **Student's t-distribution**: شكلها bell ومتماثلة زي الـ normal، بس tails أتخن، يعني قيم بعيدة عن المركز احتماليتها أعلى.

فالـ margin of error لازم يستخدم t critical value بدل z:

$$\bar{x} \pm t_{1-\alpha/2,\,n-1}\,\frac{s}{\sqrt{n}}$$

جنب بعض: $\sigma$ معروفة ← $\sigma$ في القانون و z-score؛ $\sigma$ مش معروفة ← $s$ في القانون و t-score. استخدام $s$ مع z critical value هيقلل الـ uncertainty ويدي intervals بتغطي $\mu$ أقل من الموعود.

## Degrees of freedom

مفيش t-distribution واحد، فيه عيلة مفهرسة بـ **degrees of freedom** $\nu = n - 1$. $\nu$ صغير: tails تخينة جداً. مع كبر $\nu$ منحنى t بيقرب من الـ standard normal، وده منطقي — بيانات أكتر يعني $s$ أقرب لـ $\sigma$، ومعرفة $\sigma$ هي حالة الـ normal بالظبط.

الـ chart اللي تحت بيقارن منحنيات t لـ $\nu = 1, 5, 10, 30$ بالـ standard normal. الـ tails التخينة عند $\nu = 1$ درامية؛ عند $\nu = 30$ المنحنيات صعب تفرق بينها.

![](../Charts/chart-t-vs-normal.png)

تمن عدم معرفة $\sigma$ بيظهر في الـ critical values. لـ confidence 95%: $t = 12.706$ عند $\nu = 1$، و $2.571$ عند $\nu = 5$، و $2.262$ عند $\nu = 9$، و $2.042$ عند $\nu = 30$، وبيقرب من $z = 1.960$ (القيم من `week04_code.py`). Intervals أوسع، بتعكس الـ uncertainty الإضافية بصدق.

مثال: عينة الطول المستخدمة بعدين في الأسبوع $\bar{x} = 68.442$ بوصة، $s = 3.113$، $n = 10$. الـ 95% interval هو $68.442 \pm 2.262 \times 3.113/\sqrt{10} = 68.442 \pm 2.227$، يعني $(66.22,\ 70.67)$ بوصة.

الفيديو الجاي: intervals لـ proportion بدل mean.
