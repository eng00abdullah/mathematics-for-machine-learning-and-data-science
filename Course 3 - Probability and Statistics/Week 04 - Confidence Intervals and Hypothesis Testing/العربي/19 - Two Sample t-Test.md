# 19 - Two Sample t-Test

لحد دلوقتي: عينة واحدة، population واحد. دلوقتي قارن populationين مستقلين — متوسط طول اللي عندهم 18 سنة في أمريكا مقابل الأرجنتين.

البيانات (القيم الفردية اتعرضت على الشاشة بس؛ الملخصات هي اللي تهم): أمريكا، $n_x = 10$، $\bar{x} = 68.442$، $s_x = 3.113$؛ الأرجنتين، $n_y = 9$، $\bar{y} = 65.949$، $s_y = 3.106$ بوصة.

## Hypotheses وافتراضات

$H_0: \mu_{US} = \mu_{Arg}$ في كل النسخ؛ $H_1$ هي $\mu_{US} > \mu_{Arg}$ أو $<$ أو $\ne$. مكتوبة بحدود الفرق $\mu_{US} - \mu_{Arg}$، دول right- و left- و two-tailed tests لـ "الفرق $= 0$".

الافتراضات: محدش في المجموعتين، كل القياسات independent، والـ populationين تقريباً normal.

## الـ statistic

$\bar{X} - \bar{Y}$ تركيبة خطية من Gaussians، فهو Gaussian، بـ mean يساوي $\mu_{US} - \mu_{Arg}$ و variance يساوي $\sigma_{US}^2/n_x + \sigma_{Arg}^2/n_y$. الـ $\sigma$ات مش معروفة، فاستبدلها بالـ sample standard deviations — **Welch two-sample t statistic**:

$$T = \frac{(\bar{X} - \bar{Y}) - (\mu_{US} - \mu_{Arg})}{\sqrt{s_x^2/n_x + s_y^2/n_y}}$$

بيتبع t-distribution، بس الـ degrees of freedom بتيجي من قانون Welch–Satterthwaite، اللي المحاضرة بتسميه بحق معقد وبتسيبه للسوفتوير. للبيانات دي بيدي $\nu \approx 16.8$. (لاحظ إنه مش رقم صحيح، ومش ببساطة $n_x + n_y - 2 = 17$، رغم إنه بيقع قريب.)

> تصحيح: وهي بتعيد قول الـ statistic المحاضرة بتكتب المقام بـ $s_y^2/10$؛ الأرجنتين $n_y = 9$، فالمفروض $s_y^2/9$، زي القانون اللي قبله على طول. الأرقام المذكورة مطابقة لنسخة الـ $/9$.

## النتائج

فرق الـ means: $68.442 - 65.949 = 2.493$ بوصة. Standard error الفرق: $\sqrt{3.113^2/10 + 3.106^2/9} \approx 1.429$. الـ observed statistic: $t = 2.493/1.429 \approx 1.745$ على $\nu \approx 16.8$ degrees of freedom.

- **Right-tailed** ($H_1: \mu_{US} > \mu_{Arg}$): $p \approx 0.0496 < 0.05$. ارفض $H_0$ — على الحافة بالظبط — لصالح إن اللي عندهم 18 سنة في أمريكا أطول في المتوسط.
- **Two-tailed** ($H_1: \mu_{US} \ne \mu_{Arg}$): $p \approx 0.0992 > 0.05$. مفيش أدلة كفاية على فرق.

الـ chart اللي تحت بيوري meanين المجموعتين مع الـ standard errors بتاعتهم، ومساحة الـ right-tailed p-value تحت منحنى $t_{16.8}$.

![](../Charts/chart-two-sample-t.png)

p-value يساوي 0.0496 قصاد عتبة 0.05 لازم يقلقك شوية: الاستنتاج بيقلب مع شكل الـ test، وهيقلب مع تغييرات صغيرة في البيانات. بلغ الـ p-value نفسه، مش بس "significant".

الفيديو الجاي: عينات paired، حيث المجموعتين هم نفس الناس مرتين.
