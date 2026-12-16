# 29 - Sampling from a Distribution

**Sampling**: توليد قيم عشوائية بتتبع distribution معينة — مثلاً synthetic data شبه الـ data الحقيقية لما جمع المزيد غالي.

حالة discrete: ألوان بـ $P(\text{green}) = 0.3$، $P(\text{blue}) = 0.5$، $P(\text{orange}) = 0.2$. رصّ الاحتمالات في شريط على $[0, 1]$: أخضر $[0, 0.3)$، أزرق $[0.3, 0.8)$، برتقالي $[0.8, 1)$. اسحب $u$ uniformly من $[0,1)$ (الكمبيوترات بتعمل ده أصلاً)، شوف وقع في أي interval، طلّع اللون ده. احتمال أكبر = interval أوسع = بيتصاب أكتر. تحقق simulation، 10,000 سحبة (seed 42): أخضر 0.304، أزرق 0.500، برتقالي 0.195 — قريب من الأهداف، مش exact، زي ما هو متوقع من العشوائية.

حالة continuous، نفس الفكرة ملفوفة: اسحب $u$ uniformly على المحور العمودي $[0,1]$، امشِ أفقي لمنحنى الـ CDF، اقرأ لتحت لـ $x$. دي طريقة **inverse CDF**:

$$u \sim \text{Uniform}(0,1), \qquad x = F_X^{-1}(u) \;\Rightarrow\; x \sim X$$

ليه بتشتغل: الـ CDF حاد الانحدار حيث الـ PDF عالية، فـ $u$ uniform بيقع في المناطق الحادة كتير، بينتج قيم $x$ كتير هناك — بالظبط الـ density اللي عايزها. تحقق بالـ standard normal، 10,000 عينة (seed 42): mean 0.009، std 1.006، كسر اللي جوه $1\sigma$ هو 0.684 قصاد exact 0.6827.

الـ chart اللي تحت بيعرض شريط الألوان مع سحبات uniform، وعينات normal بالـ inverse CDF قصاد الـ PDF.

![](../Charts/chart-sampling-inverse-cdf.png)

تنظيم الكورس من آخر الفيديو: اتنين EDA labs الأسبوع ده (مقدمة Pandas مع dataset سعادة عالمية؛ تطبيق أفكار الأسبوع الأول على dataset rideshare شيكاغو)، وبعدين graded quiz و graded programming assignment بيطبق Bayes theorem على توقع spam.
