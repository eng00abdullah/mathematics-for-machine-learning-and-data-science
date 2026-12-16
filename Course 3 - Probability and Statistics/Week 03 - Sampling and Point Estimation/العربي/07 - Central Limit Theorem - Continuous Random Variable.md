# 07 - Central Limit Theorem - Continuous Random Variable

نفس النظرية، الحالة الـ continuous. وقت انتظار الدعم الفني $X \sim \text{Uniform}(0, 15)$ دقيقة (من أسبوع 1): density مسطحة، متوسط $\mu = 7.5$، variance $\sigma^2 = 18.75$.

عرّف $Y_n$ = متوسط الانتظار على $n$ مكالمة. اعمل simulation لتكرارات كتير لـ $n = 1, 2, 3, 4, 5$:

- $n=1$: الـ histogram مسطح، زي الـ uniform نفسه.
- $n=2$: مثلث، متماثل حوالين 7.5.
- $n=3,4,5$: شكل جرس أكتر وأكتر، لسه متمركز عند 7.5، وأضيق.

منحنيات الـ kernel density الخضرا في المحاضرة والمنحنيات الـ Gaussian البرتقالية تحت بيبقوا أصعب يفرّقوا عن بعض كل ما $n$ تكبر:

![](../Charts/chart-clt-uniform-means.png)

## متوسط و variance المتوسط

لـ $X_i$ i.i.d. بمتوسط $\mu$ و variance $\sigma^2$، و $Y_n = \frac{1}{n}\sum X_i$:

$$E[Y_n] = \mu, \qquad \text{Var}(Y_n) = \frac{\sigma^2}{n}$$

ليه: خطية الـ expectation بتدي $E[Y_n] = \frac{1}{n} \cdot n\mu = \mu$. للـ variance، الـ $1/n$ بتطلع مربعة، والـ independence بيحوّل variance المجموع لمجموع الـ variances، فـ $\text{Var}(Y_n) = \frac{1}{n^2} \cdot n\sigma^2 = \sigma^2/n$.

لأوقات الانتظار: المتوسط ثابت 7.5، والـ variance هي $18.75/n$ — يعني 18.75 و 9.375 و 3.75 و 0.625 لـ $n = 1, 2, 5, 30$. الـ simulation في `week03_code.py` بيطابق دول عن قرب (18.767 و 9.411 و 3.732 و 0.616).

> [!note] غلطة في المحاضرة
> الـ transcript بيقول "as n grows, so does the variance of the average". العكس: الـ variance *بتصغر* زي $\sigma^2/n$، وده بالظبط التضييق اللي في الـ histograms. المحاضرة نفسها بتقولها صح بعد دقيقة.

## CLT رسمياً، وملاحظات عملية

اعمل standardization للمتوسط وهيتقارب لـ standard normal:

$$\frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} \;\longrightarrow\; N(0,1) \qquad \text{أو بنفس المعنى} \qquad \frac{\sum X_i - n\mu}{\sqrt{n}\,\sigma} \;\longrightarrow\; N(0,1)$$

- الـ standardization بيخلي $n$ المختلفة قابلة للمقارنة، وهو الشكل اللي أسبوع 4 بيستخدمه لما $\mu$ و $\sigma$ مش معروفين.
- مثال الـ uniform باين Gaussian أصلاً عند $n = 4$ أو 5 لأن الـ uniform متماثل ومهذب. القاعدة العامة الآمنة من المحاضرة: حوالي $n \approx 30$. الـ populations الـ skewed جداً محتاجة أكتر.
- ده بيحصل مهما كان التوزيع الأصلي — دي النقطة كلها.
