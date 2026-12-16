# 16 - Visualizing data: QQ plots

موديلات كتير بتفترض بيانات Gaussian — linear و logistic regression في صورتهم الكلاسيكية، Gaussian naive Bayes، اختبارات مختلفة. الـ histogram ممكن يوحي بالـ normality، بس الـ **QQ plot** (quantile-quantile plot) بيختبرها بحدة أكبر بكتير.

البناء:

1. اعمل standardize للبيانات (اطرح الـ mean، اقسم على الـ standard deviation).
2. رتبها وخد الـ quantiles بتاعتها.
3. ارسم quantiles العينة دي (محور y) قدام نفس quantiles الـ standard normal distribution (محور x).

لو البيانات normal فعلاً، النقط بتقع على خط قطري مستقيم. الانحناء المنتظم بعيد عن الخط بيبين بالظبط البيانات بتخرج عن الـ normality إزاي — ذيول أتقل، skew، وهكذا.

مثالين المحاضرة من advertising data: QQ plot ميزانية الجرايد بينحني بعيد عن الخط عند الطرفين والنقط مزدحمة على الشمال، بيأكد الـ right skew اللي شفناه في الـ box plot بتاعه. عمود الـ sales، اللي الـ histogram بتاعه كان شبه الجرس أصلاً، نقط الـ QQ بتاعته قريبة من الخط، بيدعم موديل Gaussian.

الـ chart اللي تحت بيعيد إنتاج التباين على بيانات synthetic: عينة normal لازقة في الخط، وعينة exponential (right-skewed بقوة) منحنية بعيد — مسطحة على الشمال لأن بيانات الـ exponential ليها أرضية صلبة عند 0، وطالعة لفوق على اليمين بسبب ذيلها الطويل.

![](../Charts/chart-qq-plots.png)

دليل قراءة: شكل S معناه ذيول أتقل أو أخف من الـ normal؛ منحنى ثابت (زي الجزء اليمين) معناه skew. التموجات الصغيرة في النص ضوضاء عينات عادية، خصوصاً مع بيانات قليلة؛ احكم على النمط الكلي، وادي وزن للذيول، لأن ده المكان اللي افتراضات الـ normality بتتكسر فيه عادة.
