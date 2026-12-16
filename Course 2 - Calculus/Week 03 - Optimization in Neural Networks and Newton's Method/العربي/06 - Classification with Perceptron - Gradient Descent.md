# 06 - Classification with Perceptron - Gradient Descent

نرجع لـ perceptron الكائنات الفضائية. خد الجملة "aack beep beep beep": $x_1 = 1$ و $x_2 = 3$، والـ label الحقيقي $y = 0$ (sad). افرض في نص التدريب الـ weights هي $w_1 = 4.5$ و $w_2 = 1.5$ و $b = 2$. يبقى

$$z = 4.5 \cdot 1 + 1.5 \cdot 3 + 2 = 11, \qquad \hat{y} = \sigma(11) \approx 0.99998$$

الـ model متأكد تقريباً إن الجملة happy، وهو غلطان. محتاجين loss تقول كده، بصوت عالي، و gradients تصلح الـ weights.

## Log loss

الـ squared error هتشتغل بشكل ما، بس للـ classification الـ loss الصح هي الـ **log loss** (الصيغة بتتعرض على الشاشة بس في المحاضرة؛ هي دي):

$$L(y, \hat{y}) = -\Big[\, y \log \hat{y} + (1 - y) \log (1 - \hat{y}) \,\Big]$$

حد واحد بس بيعيش لكل label:

- لو $y = 1$: $L = -\log \hat{y}$، صغيرة لما $\hat{y}$ قريبة من 1، وضخمة لما $\hat{y}$ قريبة من 0.
- لو $y = 0$: $L = -\log(1 - \hat{y})$، صغيرة لما $\hat{y}$ قريبة من 0، وضخمة لما $\hat{y}$ قريبة من 1.

في المثال اللي فوق، $L = -\log(1 - 0.99998) \approx 11.0$ — loss كبيرة لإجابة غلط وواثقة، بالظبط اللي احنا عايزينه. (صدفة حلوة: للتوقعات الغلط جداً الـ log loss تقريباً $|z|$.)

شفت الدالة دي قبل كده: هي loss مثال العملة بدري في الكورس (لاقي العملة اللي تفسر أحسن 7 heads و 3 tails في 10 رميات). وده مش صدفة. الـ classification احتمالية — $\hat{y} = 0.8$ معناها "احتمال 80% happy" — والـ log loss هي الـ loss اللي الاحتمالات بتديهالك.

الـ chart اللي تحت بيرسم الـ log loss قصاد $\hat{y}$ للـ labels الاتنين. خد بالك ازاي بتنفجر عند الطرف الغلط وازاي هي لطيفة عند الطرف الصح، وإن تخمين $\hat{y} = 0.5$ بيكلف $\log 2 \approx 0.69$ في الحالتين.

![](../Charts/chart-log-loss.png)

## Gradient descent، زي ما هو

الهدف متغيرش: نلاقي $w_1, w_2, b$ اللي بيصغروا $L$، بـ gradient descent:

$$w_1 \leftarrow w_1 - \alpha \frac{\partial L}{\partial w_1}, \qquad w_2 \leftarrow w_2 - \alpha \frac{\partial L}{\partial w_2}, \qquad b \leftarrow b - \alpha \frac{\partial L}{\partial b}$$

ابدأ من weights عشوائية، احسب الـ partial derivatives، حدث، وكرر. الفيديو الجاي بيحسب الـ derivatives دي — والـ sigmoid والـ log loss بيطلعوا متآمرين عشان يخلوها بسيطة جداً.
