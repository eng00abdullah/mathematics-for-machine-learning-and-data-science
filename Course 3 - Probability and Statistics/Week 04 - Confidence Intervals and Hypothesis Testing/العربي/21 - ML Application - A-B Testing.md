# 21 - ML Application - A-B Testing

**A/B testing** هو two-sample hypothesis testing كمنهجية تجريبية: قسم المستخدمين عشوائياً بين النسخة الحالية A ونسخة جديدة B، قيس نتيجة، وخلي test إحصائي يقرر إذا كانت B أحسن فعلاً. مثالين، واحد على means وواحد على proportions.

## مثال 1: متوسط مبلغ الشراء

مكانين لزرار "buy now". العملاء بيتوزعوا عشوائياً، والأقل بيروح للتصميم غير المثبت: A بتاخد $n_A = 80$، متوسط شراء \$50، $s_A = \$10$؛ B بتاخد $n_B = 20$، متوسط \$55، $s_B = \$15$.

$H_0: \mu_A = \mu_B$، $H_1: \mu_B > \mu_A$، $\alpha = 0.05$. بافتراض مشتريات تقريباً Gaussian (أو عينات كبيرة كفاية)، ده Welch two-sample t-test من فيديو 19. مكتوب A ناقص B، الـ statistic هو

$$t = \frac{50 - 55}{\sqrt{10^2/80 + 15^2/20}} = \frac{-5}{3.536} \approx -1.414$$

على $\nu \approx 23.4$ degrees of freedom. لأن الـ statistic هو A $-$ B و $H_1$ بتقول B أكبر، ده left-tailed test: $p = P(T < -1.414) \approx 0.085 > 0.05$. متقدرش ترفض $H_0$ — متوسط أعلى بـ \$5 في مجموعة 20 بس مش أدلة مقنعة.

> تصحيح: المحاضرة بتوصف الـ p-value ده على إنه "the probability that the standard normal is smaller than $-1.414$". القيمة اللي بتذكرها، 0.085، هي قيمة الـ t-distribution على 23.4 degrees of freedom (الـ standard normal كان هيدي حوالي 0.079). الاستنتاج واحد في الحالتين، بس التوزيع المسمى غلط.

## A/B testing أكبر من الـ t-test

الـ t-test هو الخطوة الأخيرة بس. A/B testing كمنهجية بيشمل كمان: اقتراح التغيير، تقسيم الأشخاص عشوائياً، عرض كل مجموعة نسختها، اختيار إيه يتقاس (mean، proportion، انتشار...)، وبعدين بس تشغيل الـ test المناسب. أنواع نتائج مختلفة محتاجة tests مختلفة — وده المثال التاني.

## مثال 2: conversion rate

دلوقتي النتيجة proportion: الزائر اشترى ولا لأ؟ A: ‏20 conversion من 80، فـ $\hat{p}_A = 0.25$. B: ‏8 من 20، فـ $\hat{p}_B = 0.40$. الأعداد binomial؛ وبـ central limit theorem الـ sample proportions تقريباً normal.

تحت $H_0: p_A = p_B = p$، المجموعتين بيقدروا نفس $p$، فاجمعهم (pool):

$$\hat{p} = \frac{20 + 8}{80 + 20} = 0.28$$

الـ test statistic بيعمل standardising للفرق باستخدام الـ pooled standard error:

$$z = \frac{\hat{p}_A - \hat{p}_B}{\sqrt{\hat{p}(1-\hat{p})\left(\frac{1}{n_A} + \frac{1}{n_B}\right)}} = \frac{0.25 - 0.40}{\sqrt{0.28 \times 0.72 \times (1/80 + 1/20)}} = \frac{-0.15}{0.1122} \approx -1.336$$

Left-tailed p-value: $p = P(Z < -1.336) \approx 0.091 > 0.05$. متقدرش ترفض $H_0$.

> تصحيح: جملة المحاضرة الختامية للمثال ده بتقول العكس — إن بما إن $p$ أكبر من $\alpha$ "you can reject the null hypothesis and accept that the conversion rate of design B is bigger". ده معكوس. $p = 0.091 > 0.05$ معناه الأدلة *مش* قوية كفاية: متقدرش ترفض $H_0$، ومأثبتش إن B بتحول أحسن، مهما 40% قصاد 25% شكلها واعد. مع 20 مستخدم بس في مجموعة B، فرق بالحجم ده ممكن معقول يكون حظ. (بدري في الاشتقاق المحاضرة كمان بتقول الـ standard deviation بتاع sample proportion من غير الجذر التربيعي؛ القانون المستخدم فعلياً فيه الجذر.)

الـ chart اللي تحت بيوري الـ conversion rates الاتنين مع الـ 95% intervals الفردية بتاعتهم — بتاع B واسع جداً لأن $n_B = 20$ — والـ pooled z-test مع مساحة الـ p-value بتاعته فاشلة توصل cut-off الـ $\alpha = 0.05$.

![](../Charts/chart-ab-test.png)

المثالين بيقعوا في نفس الحتة، وده الدرس الصادق للأسبوع: رقم شكله أحسن لـ B مش هو الأدلة. مجموعات B الصغيرة بتعمل intervals واسعة و tests ضعيفة؛ لو القرار مهم، اجمع بيانات أكتر قبل الشحن.

الفيديو الجاي: ختام الكورس.
