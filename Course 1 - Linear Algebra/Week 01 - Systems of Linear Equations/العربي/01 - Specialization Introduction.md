# 01 - Specialization Introduction

Andrew Ng بيقدم الـ specialization والمحاضر Luis Serrano (دكتوراه في pure math، اشتغل في Google على YouTube recommender، وكان lead AI educator في Apple، وعنده قناة Serrano Academy على يوتيوب، وكاتب كتاب *Grokking Machine Learning*).

ليه نهتم بالرياضيات أصلاً؟ الـ vectors والـ matrices والـ gradients والـ optimization والـ probability distributions والـ p-values موجودة في كل حتة في الـ ML. لما تفهمها:

- هتفهم الخوارزميات شغالة إزاي وليه، مش بس تشغلها جاهزة
- هتقدر تعدل الـ models وتختار الـ technique المناسبة للمشكلة
- الـ debugging هيبقى أسهل — الـ model تقريباً عمره ما بيشتغل من أول مرة، والرياضيات بتقولك تصلحه إزاي
- وممكن في يوم تخترع خوارزمية جديدة بنفسك

الـ specialization فيها 3 كورسات:

1. **Linear algebra** (4 أسابيع) — vectors و matrices و linear transformations و systems of equations و determinants. الـ matrix مش مجرد جدول أرقام، زي ما الكتاب مش مجرد حروف مرصوصة. والـ neural network في الأساس matrices وبينها activations، بتلف وتشوه الـ space طبقة ورا طبقة لحد ما الإجابة تطلع.
2. **Calculus** — أساساً تكبير وتصغير الدوال (maximizing و minimizing). أغلب خوارزميات التعلم بتعرف cost function وبتصغرها (gradient descent و Adam وغيرهم)، فلو متخيل الـ derivative بيعمل إيه هتعرف تظبط الـ optimizer أحسن.
3. **Probability and statistics** — الـ models كتير بتطلع probabilities، والتدريب ممكن يبقى maximum likelihood estimation: تدور على الـ model اللي غالباً هو اللي ولّد البيانات اللي معاك.

فيه Python labs طول الكورسات، فمطلوب أساسيات Python، وفيه مصادر لو عايز تراجع. المستوى بيبدأ من رياضيات ثانوي تقريباً وبيوصل لأساسيات رياضيات الـ ML والـ data science.

> تصحيح صغير على الـ transcript: "priority distributions" المقصود بيها probability distributions، والـ optimizer المذكور هو Adam (مش "atom").
