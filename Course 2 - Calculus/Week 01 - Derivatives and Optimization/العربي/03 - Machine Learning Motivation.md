# 03 - Machine Learning Motivation

خطة Week 1: حدس الـ derivative (بدءاً من الـ velocity)، derivatives الـ functions الأساسية (constant و linear و quadratic و exponential و logarithmic)، وبعدين قواعد تركيبهم (scalar multiplication و sum و product و chain). العائد هو الـ optimization — إيجاد maxima و minima — لأن تدريب موديل معناه تصغير loss function. الأسبوع ده بيتقدم loss functions اتنين: squared loss و log loss.

## مثال 1: أسعار البيوت (regression)

اتنبأ بسعر البيت من عدد الأوض. جدول البيانات فيه بيوت بـ 1 و 2 و 3 و 5 و 6 و 7 و 8 و 10 أوض وأسعارهم؛ البيت أبو 9 أوض سعره ناقص، وهو ده اللي بنتنبأ بيه. (جدول الأسعار الكامل ظاهر على الشاشة بس — الـ transcript بيقرأ البيت أبو أوضة واحدة بـ \$150,000 وبيتقطع عند السعر التاني، فمش هخترع الباقي.)

ارسم عدد الأوض (أفقي) ضد السعر (رأسي): البيانات نقط. الموديل هنا ببساطة خط بيعدي أقرب ما يمكن من كل النقط. الـ model training بيبدأ من خط عشوائي ويفضل يعدّل فيه عشان يحسّن الـ fit على النقط الموجودة. بعد التدريب، الخط بيتنبأ بـ **\$950,000** للبيت أبو 9 أوض. دي مشكلة **linear regression**.

## مثال 2: لغة الكائنات الفضائية (classification)

الكائنات بتقول جمل من "aack" و "beep"، وكل كائن إما happy أو sad:

| الجملة | عدد aack | عدد beep | المزاج |
|---|---|---|---|
| aack aack aack | 3 | 0 | happy |
| beep beep | 0 | 2 | sad |
| aack beep aack | 2 | 1 | happy |
| aack beep beep beep | 1 | 3 | sad |

ارسم عدد aack (أفقي) ضد عدد beep (رأسي). الموديل تاني خط، بس وظيفته دلوقتي يفصل نقط الـ happy عن نقط الـ sad، ويقسم الـ plane لمنطقة happy ومنطقة sad. الجملة الجديدة بتتصنف حسب أنهي ناحية من الخط وقعت فيها. ممكن يغلط، بس في الغالب هيشتغل كويس. تصنيف happy ضد sad = **sentiment analysis**، مشكلة classification.

## المغزى

المثالين شكلهم بسيط، بس التدريب وراه رياضيات كتير: gradients و derivatives و optimization و loss و cost functions و gradient descent. دي الآلية اللي الكورس بيفكها، وبتتطبق أبعد بكتير من المثالين دول — بما فيها neural networks.
