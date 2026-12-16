# 10 - Defining Hypotheses

**Hypothesis testing** إجراء للقرار، من البيانات، إذا كان اعتقاد عن population غالباً صح ولا غلط. المثال الشغال spam filter.

## Null و alternative

كل test له جملتين متنافسين:

- **Null hypothesis** $H_0$: الافتراض الأساسي — مفيش حاجة مميزة بتحصل. للـ spam filter: الإيميل ham (مش spam). ده الـ default الآمن، لأن مسح إيميل كويس أسوأ من تعدية spam واحد.
- **Alternative hypothesis** $H_1$: الادعاء المنافس، عادة اللي بتحاول تثبته. هنا: الإيميل spam.

الاتنين لازم يبقوا **mutually exclusive** — الإيميل مينفعش يبقى ham و spam في نفس الوقت — ومع بعض يغطوا الاحتمالات. الـ hypotheses جمل عن population parameters، أبداً عن العينة: "$\mu = 66.7$" hypothesis، "$\bar{x} = 68.442$" مجرد بيانات.

## عدم التماثل

ده الجزء اللي الناس بتغلط فيه. الـ test يقدر يتكلم فعلاً في اتجاه واحد بس:

- أدلة قوية ضد $H_0$ (عبارات محفزة زي "earn extra cash" و "risk free" و "act immediately" — عبارات احتمالها ضعيف جداً في إيميل حقيقي): **ارفض $H_0$**، عامل الإيميل كـ spam.
- أدلة ضعيفة: **متقدرش ترفض $H_0$** (fail to reject). ده *مش* بيثبت إن الإيميل ham. معناه بس إن مفيش أدلة كفاية تسميه spam.

> تصحيح: المحاضرة في حتة بتقول، لحالة الأدلة الضعيفة، "then you can reject the null hypothesis" — ده معكوس؛ المفروض "then you *cannot* reject the null hypothesis". باقي الفيديو بيقول عدم التماثل صح. وبتقول كمان إن العبارات المحفزة "are very likely to happen if the email is not spam" — معكوسة برضه: هي *unlikely* جداً في الـ ham، وده بالظبط سبب إنها أدلة على spam.

فقاعدة التصميم: حط الادعاء اللي عايز تثبته في $H_1$، والـ default الآمن في $H_0$، لأن الـ test مبني يكشف أدلة ضد $H_0$.

الفيديو الجاي: الطريقتين اللي القرار ممكن يغلط بيهم.
