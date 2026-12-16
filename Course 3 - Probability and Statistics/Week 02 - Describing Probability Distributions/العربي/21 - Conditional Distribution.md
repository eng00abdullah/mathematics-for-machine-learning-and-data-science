# 21 - Conditional Distribution

الـ marginalizing بيتجاهل المتغير التاني. الـ conditioning **بيثبته**: إيه distribution الطول بين اللي عمرهم 9 سنين بس؟

خد صف العمر 9 من الجدول الـ joint: طول 49 بـ probability 0.3، طول 50 بـ probability 0.1، وكل حاجة تانية 0. بس الصف ده مجموعه 0.4، مش 1 — لسه مش distribution. اعمل normalize بالقسمة على مجموع الصف:

$$P(Y = 49 \mid X = 9) = \frac{0.3}{0.4} = \frac34, \qquad P(Y = 50 \mid X = 9) = \frac{0.1}{0.4} = \frac14$$

الصيغة العامة هي قاعدة الـ conditional probability من الأسبوع الأول، مطبقة خانة خانة:

$$p_{Y|X}(y \mid x) = \frac{p_{XY}(x, y)}{p_X(x)}$$

الـ joint مقسوم على marginal المتغير اللي عملت conditioning عليه. المقام هو بالظبط مجموع الصف، عشان كده normalize الشريحة وتطبيق الصيغة نفس الحاجة.

## اختبارات

زهرين independent: اعمل conditioning على إن الزهر الأول 4. الصف فيه ست خانات كل واحدة $1/36$؛ القسمة على الـ marginal $p_X(4) = 1/6$ بتدي $1/6$ لكل قيمة للزهر التاني. معرفة الزهر الأول مش بتقولك حاجة — وده معنى الـ independence: $p_{Y|X}(y \mid x) = p_Y(y)$ لكل $x$.

النسخة الـ continuous: اقطع الـ joint density عند، قول، زمن انتظار $x = 4$ دقايق. الشريحة منحنى فوق التقييمات؛ اعملها normalize (اقسم على الـ marginal density $f_X(4)$) وتجيب الـ conditional density:

$$f_{Y|X}(y \mid x) = \frac{f_{XY}(x, y)}{f_X(x)}$$

نفس الصيغة، densities بدل masses. الـ conditional distributions هي محرك التنبؤ: $f_{Y|X}$ حرفياً "distribution النتيجة بشرط اللي لاحظناه"، وموديلات الـ regression تقديرات للـ mean بتاعه.
