# 20 - Properties of the derivative - The product rule

لو $f = g \cdot h$، الـ derivative **مش** $g'h'$ — كل عامل بياخد دوره يبقى differentiated والتاني يفضل زي ما هو (صورة Serrano: اضرب $f$ بمطرقة الـ derivative، بس تقدر تضرب عامل واحد في المرة):

$$f' = g'h + gh'$$

## ليه: صورة مساحة البيت

طاقمين بيبنوا حيطة: طول الحيطة الجانبية $g(t)$، طول الحيطة الأمامية $h(t)$، فمساحة البيت $f(t) = g(t)h(t)$. في وقت صغير $\Delta t$ الحيطة بتكبر بـ $\Delta g$ و $\Delta h$، والمساحة الجديدة ثلاث مستطيلات:

$$\Delta f = \Delta g \cdot h + g \cdot \Delta h + \Delta g \cdot \Delta h$$

اقسم على $\Delta t$:

$$\frac{\Delta f}{\Delta t} = \frac{\Delta g}{\Delta t} h + g \frac{\Delta h}{\Delta t} + \frac{\Delta g \Delta h}{\Delta t}$$

لما $\Delta t \to 0$ الحد الأخير بيختفي (حاصل ضرب حاجتين صغيرين على حاجة صغيرة واحدة — أصغر من إنه يهم)، ويفضل $f' = g'h + gh'$.

مثال: $(x^2 e^x)' = 2x e^x + x^2 e^x$. عند $x = 1.3$ ده $\approx 15.7413$، متأكد عددياً في `week01_code.py`.

> غلطة في الـ transcript: "leave me alone" المفروض "leave $g$ alone".
