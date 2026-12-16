# 09 - Confidence Intervals for Proportion

نفس الفكرة، parameter مختلف: بدل mean $\mu$، قدر population proportion $p$ — قول نسبة بالغين Statistopia اللي عندهم عربية.

## القانون

عينة 30 شخص، 24 عندهم عربية. الـ sample proportion هو

$$\hat{p} = \frac{24}{30} = 0.80$$

الـ interval نفس الشكل، $\hat{p} \pm \text{MOE}$، بس الـ standard error بيتغير. للـ proportions هو

$$\text{SE} = \sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$

فـ

$$\hat{p} \pm z_{1-\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$

> تصحيح: في حتة المحاضرة بتقول الـ standard deviation بتاع sampling distribution الـ proportions هو "$\hat{p}$ times one minus $\hat{p}$ divided by $n$" — الجذر التربيعي ناقص في الجملة دي. القانون اللي بتستخدمه بعدها للـ margin of error فيه الجذر، ودي النسخة الصح.

## المثال

Confidence 95%، فـ $z = 1.96$:

$$\text{MOE} = 1.96\sqrt{\frac{0.8 \times 0.2}{30}} = 1.96 \times 0.0730 \approx 0.143$$

$$\text{CI} = 0.80 \pm 0.143 = (0.657,\ 0.943)$$

احنا واثقين 95% إن بين حوالي 66% و94% من بالغين Statistopia عندهم عربية. (المحاضرة بتقرب الـ margin of error لـ 0.14 والـ interval لـ $(0.66, 0.94)$؛ القيم من غير تقريب فوق.)

حاجتين تلاحظهم. الـ interval واسع لأن $n = 30$ صغيرة. والـ interval التقريبي بالـ normal ده ممكن يتصرف وحش لما $\hat{p}$ قريبة من 0 أو 1 أو $n$ صغيرة جداً — ممكن حتى يطلع حدود بره $[0, 1]$. فحص معتاد إن $n\hat{p}$ و $n(1-\hat{p})$ الاتنين يبقوا على الأقل حوالي 10؛ هنا هم 24 و6، فعامل النتيجة كتقريبية.

الفيديو الجاي: hypothesis testing — القرار بين ادعائين متنافسين.
