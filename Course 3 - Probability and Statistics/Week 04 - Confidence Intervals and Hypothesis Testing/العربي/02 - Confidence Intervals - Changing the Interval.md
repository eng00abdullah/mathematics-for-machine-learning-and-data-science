# 02 - Confidence Intervals - Changing the Interval

زرارين بيتحكموا في الـ confidence interval: حجم العينة $n$ والـ confidence level. الفيديو ده بيلف كل واحد لوحده.

## عينة أكبر، interval أضيق

توزيع $\bar{X}$ (الـ sampling distribution) الـ mean بتاعه دايماً $\mu$ مهما كان $n$. الـ standard deviation بتاعه هو اللي بيعتمد على $n$:

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

مع $n = 1$ ده $\sigma$ نفسه. مع $n = 2$ بيبقى $\sigma/\sqrt{2}$، فالمنحنى بيبقى أطول وأرفع حوالين نفس المركز. الـ sample means بتتركز أقرب لـ $\mu$، فـ margin of error أصغر بيكفي يمسك 95% منهم. الـ interval بيصغر والـ confidence level ثابت 95% — تقدير أدق ببلاش، تمنه بيانات أكتر.

عملياً، مع $\sigma = 25$ سم و confidence 95%، الـ margin of error حوالي 49.0 سم عند $n = 1$، و34.6 سم عند $n = 2$، و15.5 سم عند $n = 10$، و7.0 سم عند $n = 49$ (الأرقام من `week04_code.py`). لاحظ الـ $\sqrt{n}$: مضاعفة العينة أربع مرات بتنصف الـ margin of error بس.

## confidence أعلى، interval أوسع

دلوقتي ثبت $n$ ونزل الـ confidence level لـ 70%. توزيع $\bar{X}$ مش بيتغير خالص — بس الـ margin of error بيصغر، لأن $\bar{x}$ محتاج يقع جواه 70% من الوقت بس. Intervals مبنية كده بتحتوي $\mu$ في 70% من الوقت وبتضيعه 30%، مش لأن العينات بقت أسوأ، لكن لأنك اخترت مسافة بحث أصغر. دي نفس trade-off المفتاح الضايع من الفيديو اللي فات.

الـ chart اللي تحت بيوري عرض الـ interval لأرقام Statistopia ($\bar{x} = 170$، $\sigma = 25$، $n = 49$) مع ارتفاع الـ confidence level: العرض 7.4 سم عند 70%، و11.7 سم عند 90%، و14.0 سم عند 95%، و18.4 سم عند 99%.

![](../Charts/chart-ci-width-confidence.png)

## ملخص الـ trade-offs

- الـ interval له مكونين: $\bar{x}$ عشوائي و margin of error مضاف على الناحيتين، فالـ interval نفسه random.
- الـ confidence level هو معدل نجاح الـ intervals المبنية بالطريقة دي في احتواء $\mu$ على المدى الطويل. 95% هو المعتاد؛ أقل من 90% نادر.
- مينفعش تاخد confidence عالي و interval ضيق ببلاش. الطريقة الصادقة لتضييق الـ interval هي بيانات أكتر؛ والطريقة الرخيصة هي قبول confidence أقل.

الفيديو الجاي: حساب الـ margin of error فعلياً.
