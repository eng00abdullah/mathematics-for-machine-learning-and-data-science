# 13 - Regularization

تلات models بيظبطوا نفس الـ dataset: خط، و quadratic، و polynomial درجة 10. الـ losses بتاعتهم (squared error) هي 10 و 2 و 0.1. بالـ loss لوحده الـ polynomial درجة 10 بيكسب — بس هو منحنى فوضوي بيجري ورا كل نقطة ومش هيعمم. الشكل الحقيقي للبيانات quadratic طالع لفوق.

**Regularization** بيصلح ده بإضافة عقوبة على التعقيد للـ loss. مع **L2 regularization** العقوبة هي مجموع مربعات الـ coefficients (ما عدا الحد الثابت):

| model | loss | عقوبة L2 | loss + عقوبة |
|---|---|---|---|
| $y = 4x + 3$ | 10 | $4^2 = 16$ | 26 |
| $y = 2x^2 - 4x + 5$ | 2 | $2^2 + (-4)^2 = 20$ | 22 |
| polynomial درجة 10 | 0.1 | 262 | 262.1 |

دلوقتي الـ quadratic بيكسب، وهو الـ model اللي عايزينه فعلاً. بدّلنا شوية fit بـ model أبسط بكتير.

عموماً، بـ regularization parameter $\lambda$ بيتحكم تعاقب بقوة قد إيه:

$$\text{regularized loss} = \text{loss} + \lambda \sum_i a_i^2$$

الجدول فوق هو حالة $\lambda = 1$. $\lambda$ صغيرة: العقوبة بالكاد بتفرق، خطر overfitting. $\lambda$ كبيرة: الـ coefficients بتتسحق ناحية 0، خطر underfitting. اختيار $\lambda$ جزء من تصميم الـ model.

شكل التلاتة fits على بيانات شكلها quadratic (simulated، نفس فكرة صورة المحاضرة):

![](../Charts/chart-regularization-models.png)

> [!note] أرقام على الشاشة بس
> coefficients الدرجة 10 والـ losses 10 / 2 / 0.1 اتعرضت على الشاشة؛ بس مجموع العقوبة 262 مذكور في الـ transcript. اعتبر الجدول توضيح للآلية، مش أرقام تعيد حسابها.

خليك فاكر السؤال اللي المحاضرة خلصت بيه: عقاب الـ coefficients علاقته إيه بالاحتمال و MLE؟ محاضرة 19 بتجاوب — العقوبة هي prior متنكر.
