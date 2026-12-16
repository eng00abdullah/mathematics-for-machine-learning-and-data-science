# 05 - Confidence Intervals - Example

Statistopia فيها 6,000 بالغ. بتاخد عينة عشوائية 49 منهم وتلاقي mean الطول $\bar{x} = 170$ سم. الـ population standard deviation معروف: $\sigma = 25$ سم. هات 95% confidence interval لمتوسط الطول الحقيقي $\mu$.

## الحساب

Critical value لـ 95%: $z_{0.975} = 1.96$. Standard error:

$$\frac{\sigma}{\sqrt{n}} = \frac{25}{\sqrt{49}} = \frac{25}{7} \approx 3.57 \text{ cm}$$

Margin of error:

$$\text{MOE} = 1.96 \times \frac{25}{7} = 7.0 \text{ cm}$$

(الأرقام مختارة عشان تطلع نضيفة). فالـ interval هو

$$170 \pm 7 \quad\Longrightarrow\quad (163,\ 177) \text{ cm}$$

احنا واثقين 95% إن متوسط طول البالغين في Statistopia بين 163 و177 سم — بمعنى إن intervals مبنية كده بتحتوي الـ mean الحقيقي 95% من الوقت (فيديو 07 عن ليه الصياغة مهمة).

> تصحيح: المحاضرة بتقول قانون الـ margin of error هو "1 minus z of alpha over 2, times sigma over root n". لو اتقرت حرفياً هتبقى $(1 - z_{\alpha/2})\,\sigma/\sqrt{n}$، وده غلط. الـ critical value هي $z_{1-\alpha/2}$ — الـ "1 minus" مكانها جوه الـ subscript، زي ما حساب المحاضرة نفسه ($1.96 \times 25/7$) بيأكد.

لاحظ إن الـ 6,000 مدخلتش الحساب أصلاً. طول ما العينة جزء صغير من الـ population، حجم الـ population مش بيأثر على الـ interval؛ اللي بيأثر هو $n$ و $\sigma$ والـ confidence level بس.

الفيديو الجاي: 7 سم شكلها واسعة — عينة قد إيه تخليها 3 سم؟
