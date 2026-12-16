# 08 - Standardizing a Distribution

الـ distributions أسهل في المقارنة لما تشارك مركز ومقياس. الـ **standardizing** بيحول أي متغير $X$ بـ mean اسمه $\mu$ و standard deviation اسمه $\sigma$ لـ

$$Z = \frac{X - \mu}{\sigma}$$

اللي الـ mean بتاعه 0 والـ standard deviation بتاعه 1. هي خطوتين:

**Centering.** اطرح الـ mean: $X - \mu$. بالـ linearity، $E[X - \mu] = E[X] - \mu = 0$. الشكل والانتشار مش بيتغيروا، المكان بس.

**Scaling.** اقسم على $\sigma$. بما إن $\mathrm{Var}(cX) = c^2\mathrm{Var}(X)$ مع $c = 1/\sigma$:

$$\mathrm{Var}\left(\frac{X-\mu}{\sigma}\right) = \frac{1}{\sigma^2}\mathrm{Var}(X) = \frac{\sigma^2}{\sigma^2} = 1$$

فالـ standard deviation الجديد $\sqrt1 = 1$.

الـ chart اللي تحت بيمشي بالخطوتين على Gaussian بـ $\mu = 50$ و $\sigma = 10$. الشكل عمره ما بيتغير؛ تسميات المحاور بس (الـ density بتعلى في آخر جزء لأن نفس المساحة الكلية 1 مضغوطة في مدى أضيق).

![](../Charts/chart-standardization.png)

القيمة الـ standardized بتتقرا بـ "كام sigma من الـ mean": $Z = 2$ يعني اتنين standard deviations فوق المتوسط، أياً كانت الوحدات الأصلية. لرمية زهر، القيم الـ standardized من 1 لـ 6 حوالي $-1.464, -0.878, -0.293, 0.293, 0.878, 1.464$ (من الكود) — حتى أقصى رمية أقل من $1.5\sigma$ من الـ mean.

الـ standardizing في كل حتة في الـ ML: feature scaling قبل التدريب، z-scores للـ outliers، وهو التجهيز للـ skewness والـ kurtosis في الفيديوهات الجاية، اللي متعرفين على المتغير الـ standardized عشان الوحدات والمقياس يكنسلوا.

تحذير واحد: الـ standardizing مش بيخلي الـ distribution تبقى normal. هو بيظبط الـ mean والـ standard deviation بس؛ الشكل، بالـ skew اللي فيه، بيفضل زي ما هو بالظبط.
