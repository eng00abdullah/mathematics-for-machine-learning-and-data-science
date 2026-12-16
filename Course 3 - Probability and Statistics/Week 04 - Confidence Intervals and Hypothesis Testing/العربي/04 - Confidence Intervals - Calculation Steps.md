# 04 - Confidence Intervals - Calculation Steps

الوصفة من الفيديو اللي فات، على شكل checklist:

1. احسب الـ sample mean $\bar{x}$.
2. اختار الـ confidence level $1 - \alpha$ (95% ما لم يكن فيه سبب لغير كده).
3. هات الـ critical value $z_{1-\alpha/2}$ للمستوى ده (1.96 لـ 95%).
4. احسب الـ standard error، $\sigma/\sqrt{n}$ — الـ standard deviation بتاع sampling distribution الـ $\bar{X}$.
5. Margin of error $=$ critical value $\times$ standard error.
6. Interval $= \bar{x} \pm$ margin of error.

في سطر واحد:

$$\bar{x} \pm z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}}$$

## الافتراضات

شرطين بيخلوا ده صالح:

- العينة **random** (والمشاهدات independent). مفيش قانون بيصلح عينة biased.
- إما $n$ كبير كفاية عشان الـ central limit theorem يخلي $\bar{X}$ تقريباً normal، أو الـ population نفسه تقريباً normal. المحاضرة بتستخدم "أكبر من 30" كـ rule of thumb لـ "كبير كفاية"، رغم إن رسوماتها نفسها بتستخدم عينات أصغر للتوضيح.

> ملحوظة: $n > 30$ rule of thumb مش قانون. "كبير كفاية" بيعتمد على مدى انحراف (skewness) الـ population؛ لتوزيع منحرف جداً حتى 30 ممكن ميكفيش، ولتوزيع قريب من الـ normal أقل من كده بكتير يكفي.

النسخة دي لسه بتفترض $\sigma$ معروفة. الافتراض ده بيقع في فيديو 08.

الفيديو الجاي: مثال عددي كامل.
