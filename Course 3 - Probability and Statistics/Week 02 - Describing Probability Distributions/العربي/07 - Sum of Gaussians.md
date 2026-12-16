# 07 - Sum of Gaussians

زمن الاستجابة الكلي لنظام كمبيوتر هو زمن المعالجة زائد تأخير الشبكة: $R = T + L$. افرض:

- $T$ Gaussian بـ mean 10 ms و standard deviation 2 ms،
- $L$ Gaussian بـ mean 5 ms و standard deviation 1 ms،
- $T$ و $L$ independent.

اعمل simulation لـ 10000 من كل واحد، اجمعهم أزواج، والـ histogram بتاع $R$ لسه على شكل جرس: **مجموع Gaussians مستقلة هو Gaussian**. البارامترات بس اللي محتاجة تتحسب.

الـ mean، بـ linearity الـ expectation (مش محتاجة independence):

$$\mu_R = E[T + L] = E[T] + E[L] = 10 + 5 = 15 \text{ ms}$$

الـ variance: هنا الـ independence أساسية. للمتغيرات الـ independent، الـ variances بتتجمع:

$$\mathrm{Var}(R) = \mathrm{Var}(T) + \mathrm{Var}(L) = 2^2 + 1^2 = 5$$

فـ $\sigma_R = \sqrt{5} \approx 2.236$ ms. خد بالك إن الـ standard deviations **مش** بتتجمع ($2 + 1 = 3$ هتبقى غلط)؛ الـ variances بتتجمع، وبعدين تاخد الجذر. الحدس: الخطأين أحياناً بيكنسلوا بعض، فالانتشار الكلي أقل من مجموع الانتشارين.

الـ chart اللي تحت بيعرض الجزأين والمجموع الـ simulated قدام منحنى $N(15, 5)$. في `week02_code.py` الـ 10000 مجموع الـ simulated الـ mean بتاعهم 14.975 والـ standard deviation 2.211، قريبين من 15 و 2.236.

![](../Charts/chart-sum-of-gaussians.png)

عموماً، لو $X \sim N(\mu_X, \sigma_X^2)$ و $Y \sim N(\mu_Y, \sigma_Y^2)$ independent، فلأي ثوابت $a$ و $b$:

$$aX + bY \sim N\big(a\mu_X + b\mu_Y,\ a^2\sigma_X^2 + b^2\sigma_Y^2\big)$$

> أخطاء transcript: "variance of $r$" في النص المفروض variance of $L$، والجملة اللي بتدي الـ standard deviation الناتج بتلخبطه على إنه 5 — الـ variance هو 5، والـ standard deviation هو $\sqrt5 \approx 2.236$.
