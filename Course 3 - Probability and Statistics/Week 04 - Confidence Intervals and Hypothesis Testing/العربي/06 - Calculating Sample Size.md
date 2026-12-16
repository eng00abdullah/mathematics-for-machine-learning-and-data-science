# 06 - Calculating Sample Size

نفس setup Statistopia، بس دلوقتي شغل قانون الـ margin of error بالعكس: $n$ لازم تبقى قد إيه عشان الـ margin of error يبقى 3 سم بالكتير، لسه عند confidence 95% و $\sigma = 25$ سم؟

## حلها لـ n

ابدأ من الشرط $\text{MOE} \le 3$. الأصغر كويس برضه، فهي متباينة مش معادلة:

$$z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}} \le 3
\qquad\Longrightarrow\qquad
n \ge \left(\frac{z_{1-\alpha/2}\,\sigma}{3}\right)^2$$

عوض بالأرقام:

$$n \ge \left(\frac{1.96 \times 25}{3}\right)^2 = (16.33)^2 \approx 266.78$$

أحجام العينات ناس صحيحة، والتقريب لتحت هيكسر الشرط، فقرب **لفوق**: $n = 267$ بالغ. اتأكد: عند $n = 267$ الـ margin of error هو $1.96 \times 25/\sqrt{267} \approx 2.999$ سم، تحت 3 بحاجة بسيطة.

## القانون العام

لهدف margin of error اسمه MOE:

$$n \ge \left(\frac{z_{1-\alpha/2}\,\sigma}{\text{MOE}}\right)^2$$

الـ chart اللي تحت بيوري $n$ المطلوبة ضد MOE المستهدف للأرقام دي. لأن MOE في المقام تربيع، الدقة غالية: تنصيف الـ margin of error بيضاعف حجم العينة أربع مرات. من 7 سم ($n = 49$) لـ 3.5 سم هيحتاج حوالي $n = 196$.

![](../Charts/chart-sample-size.png)

عقبة عملية: القانون محتاج $\sigma$، ودي عادة مش معروفة قبل جمع البيانات. عملياً الناس بتحط تقدير من pilot أو تخمين تقريبي من دراسات مشابهة، وبتعامل $n$ الناتجة كتقريبية.

الفيديو الجاي: ليه "واثقين 95%" مش "احتمال 95%".
