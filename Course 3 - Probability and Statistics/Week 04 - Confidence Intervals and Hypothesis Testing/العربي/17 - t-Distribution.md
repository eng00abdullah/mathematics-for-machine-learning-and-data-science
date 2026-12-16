# 17 - t-Distribution

مراجعة لفيديو 08، دلوقتي متأطرة للـ hypothesis testing. الأطوال بتتمدل كـ Gaussian بـ parameters $\mu$ و $\sigma$، الاتنين مش معروفين عملياً.

## z statistic مقابل t statistic

لو $\sigma$ معروفة، عمل standardising للـ sample mean بيدي الـ **z statistic**:

$$Z = \frac{\bar{X} - \mu}{\sigma/\sqrt{n}} \sim N(0,1)$$

مع $\sigma$ مش معروفة، استبدلها بتقديرها من العينة $s$، حيث

$$s = \sqrt{\frac{\sum_{i=1}^{n}(X_i - \bar{X})^2}{n-1}}$$

(لاحظ الـ $n-1$: ده اللي بيخلي $s^2$ تقدير unbiased لـ $\sigma^2$). النتيجة هي الـ **t statistic**:

$$T = \frac{\bar{X} - \mu}{s/\sqrt{n}}$$

$T$ مش بتتبع standard normal. بتتبع Student's t-distribution، لأن المقام بقى random هو كمان، والـ uncertainty الإضافية دي بتخن الـ tails: القيم المتطرفة احتماليتها أعلى مما الـ normal بيتنبأ.

> تصحيح: المحاضرة بتوصف الـ z statistic على إنه "the sample mean minus $\mu$ divided by the sample standard deviation" — المقسوم عليه المفروض $\sigma/\sqrt{n}$، الـ standard error، مش $\sigma$ لوحدها (وللـ z هي $\sigma$ بتاعة الـ population مش بتاعة العينة). قانون t اللي بعده على طول فيه الـ $\sqrt{n}$ في مكانه.

## Degrees of freedom

الـ t-distribution لها parameter واحد، الـ **degrees of freedom** $\nu$، وبتتكتب $T \sim t_\nu$. لعينة واحدة، $\nu = n - 1$ — لعينة الطول، $n = 10$ بتدي $\nu = 9$. بيعتمد على كمية البيانات اللي جمعتها بس، مش على $\mu$ أو $\sigma$.

مع كبر $\nu$، منحنى t بيقرب من الـ standard normal؛ عند $\nu \approx 30$ بيبقوا شبه متطابقين، وده سبب من أسباب إن "30 عينة" هي الـ rule of thumb. الـ chart اللي تحت (نفس بتاع فيديو 08) بيوري التقارب: tails تخينة عند $\nu = 1$، وشبه normal عند $\nu = 30$.

![](../Charts/chart-t-vs-normal.png)

Rule of thumb لكل اللي جاي: population Gaussian، $\sigma$ مش معروفة ← t statistic بـ $\nu = n - 1$.

الفيديو الجاي: إعادة tests الطول بالـ t statistic.
