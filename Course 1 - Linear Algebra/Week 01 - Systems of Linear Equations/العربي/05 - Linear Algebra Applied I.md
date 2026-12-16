# 05 - Linear Algebra Applied I

Week 1 عن systems of linear equations وتمثيلاتها: كخطوط في الـ plane، وكـ matrix. وكمان مقدمة عن singular و non-singular systems. الفيديو ده بيحفز الموضوع بأشهر تطبيق: linear regression.

ملحوظة على الأسلوب: في كورسات الـ ML، Andrew ساعات بيقول "متقلقش من الرياضيات". هنا العكس — متقلقش من تفاصيل الـ ML. الأمثلة للسياق بس، والهدف هو أساس الرياضيات.

## Linear regression بـ feature واحدة

الـ linear regression نوع من supervised learning: عندك بيانات فيها inputs و output، وعايز العلاقة بينهم. مثال المحاضرة: توقع قدرة توربينة رياح (power output) من سرعة الرياح (wind speed).

ارسم wind speed على محور $x$ والـ power على محور $y$، هتلاقي النقط مرسومة بنمط واضح. الـ model هو خط أفضل تطابق (line of best fit)، بافتراض إن العلاقة linear:

$$y = mx + b$$

وفي كتابة الـ ML غالباً بتتكتب بـ $w$ للـ weight و $b$ للـ bias:

$$y = wx + b$$

هنا $y$ هي الـ power output و $x$ هي wind speed. إيجاد الـ model يعني إيجاد أفضل $w$ و $b$. في model المحاضرة، رياح بسرعة 5 m/s بتتوقع 1500 kW. النقط متبعترة حوالين الخط، فالـ model مش مثالي، لكنه تقدير معقول.

الـ chart اللي تحت بيوضح نفس الفكرة — قياسات متبعترة، وخط واحد مرسوم عليها، والتوقع عند 5 m/s (النقط توضيحية، مرسومة حوالين power $= 300 \times$ wind speed عشان توقع الـ 5 m/s يبقى 1500 kW بالضبط).

![](../Charts/chart-regression-line.png)

## Features أكتر

ضيف temperature كـ feature تانية والـ model يبقى

$$y = w_1 \cdot \text{wind speed} + w_2 \cdot \text{temperature} + b$$

رسم المعادلة دي بيدي plane في 3D space بدل خط. و features أكتر (pressure و humidity وغيرهم) يعني weights أكتر بس. مع $n$ features:

$$y = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b$$

## من صف واحد لـ system

تخيل المعادلة دي صف واحد في dataset: الـ $x$'s والـ $y$ معروفين، والمجاهيل هي الـ weights $w_1, \dots, w_n$ والـ bias $b$. والـ dataset فيها صفوف كتير، فبتاخد معادلة لكل record. بنستخدم superscript بين قوسين لرقم الصف — $x^{(1)}$ لأول record و $x^{(2)}$ للتاني لحد $x^{(m)}$ لو عندك $m$ records (الـ superscripts دي labels مش exponents):

$$
\begin{cases}
w_1 x_1^{(1)} + w_2 x_2^{(1)} + \dots + w_n x_n^{(1)} + b = y^{(1)} \\
w_1 x_1^{(2)} + w_2 x_2^{(2)} + \dots + w_n x_n^{(2)} + b = y^{(2)} \\
\vdots \\
w_1 x_1^{(m)} + w_2 x_2^{(m)} + \dots + w_n x_n^{(m)} + b = y^{(m)}
\end{cases}
$$

المثالي إن مجموعة weights و bias واحدة تحقق كل المعادلات في نفس الوقت، أو على الأقل تقرب على قد ما تقدر. مجموعة المعادلات دي هي **system of linear equations** — موضوع الأسبوع الأساسي.
