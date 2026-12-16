# 03 - Confidence Intervals - Margin of Error

دلوقتي القانون. الـ margin of error جاي من سؤال: الـ sample means عادة بتقع على بعد قد إيه من $\mu$؟

## z-scores و critical values

في أي normal distribution، حوالي 68% من المنحنى جوه standard deviation واحد من الـ mean وحوالي 95% جوه اتنين. بعد نقطة عن الـ mean، مقاس بالـ standard deviations، هو الـ **z-score** بتاعها. الـ standardising — اطرح الـ mean واقسم على الـ standard deviation — بيحول أي normal للـ standard normal $N(0,1)$، حيث الـ z-scores هي القيم على المحور نفسها.

عشان 95% بالظبط في نص الـ standard normal، نقط القطع هي $-1.96$ و $+1.96$. نقط القطع دي اسمها **critical values**. بترميز الـ quantile، $-1.96$ هي $z_{0.025}$ (2.5% من المنحنى على شمالها) و $+1.96$ هي $z_{0.975}$ (97.5% على شمالها). مع significance level $\alpha$، الـ critical values هي $z_{\alpha/2}$ و $z_{1-\alpha/2}$. لـ $\alpha = 0.10$ هي $z_{0.05} \approx -1.65$ و $z_{0.95} \approx 1.65$، وبيحتووا 90%.

الـ critical values بتيجي من جدول أو مكتبة، مش حساب يدوي — في الكود، `stats.norm.ppf(0.975)` بيدي 1.9600.

## من critical value لـ margin of error

$\bar{X}$ normal بـ mean يساوي $\mu$ و variance يساوي $\sigma^2/n$، فالـ standard deviation بتاعه — الـ **standard error** — هو $\sigma/\sqrt{n}$. الـ range اللي بيحتوي 95% من الـ sample means هو $\mu \pm 1.96\,\sigma/\sqrt{n}$، وده بيخلي الـ margin of error

$$\text{MOE} = z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}}$$

الـ range ده كلام عن $\bar{x}$، بس كام خطوة جبر على المتباينة (اطرح $\mu$، اطرح $\bar{x}$، اضرب في $-1$ واقلب علامات المتباينة) بيحولوه لكلام عن $\mu$:

$$P\!\left(\bar{x} - z_{1-\alpha/2}\frac{\sigma}{\sqrt{n}} \le \mu \le \bar{x} + z_{1-\alpha/2}\frac{\sigma}{\sqrt{n}}\right) = 1 - \alpha$$

فالـ confidence interval هو $\bar{x} \pm \text{MOE}$، زي ما اتوعدنا.

الـ chart اللي تحت بيرسم الـ margin of error ضد $n$ لـ $\sigma = 25$ سم و confidence 95%. التناقص بـ $1/\sqrt{n}$ سريع في الأول وبعدين بطيء بشكل مؤلم — من $n = 49$ (MOE يساوي 7.0 سم) لـ MOE يساوي 3 سم محتاج $n = 267$.

![](../Charts/chart-margin-of-error-n.png)

## طب لو الـ population مش normal؟

في الغالب مش مشكلة. اللي الاشتقاق محتاجه هو توزيع $\bar{X}$، وبـ **central limit theorem** ده تقريباً normal بـ mean يساوي $\mu$ و variance يساوي $\sigma^2/n$ لما $n$ يبقى كبير كفاية، مهما كان شكل الـ population. نفس القانون.

الفيديو الجاي: خطوات الحساب مرتبة.
