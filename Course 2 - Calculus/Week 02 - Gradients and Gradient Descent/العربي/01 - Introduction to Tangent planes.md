# 01 - Introduction to Tangent planes

الأسبوع الأول كان functions بمتغير واحد. الأسبوع ده functions بمتغيرين أو أكتر، وكل حاجة بتتعمم: الـ tangent line بيبقى tangent plane، والـ derivative بيبقى كذا partial derivatives، والـ optimization لسه شغال بنفس الطريقة، بس باتجاهات حركة أكتر. الأداة الجديدة لما الحل الدقيق يبقى معقد هي gradient descent، ودي جاية بعدين في الأسبوع.

## من tangent line لـ tangent plane

لـ $f(x) = x^2$، الـ derivative عند نقطة هو slope الـ tangent line عندها. عند $(2, 4)$ الـ slope يساوي $4$.

دلوقتي خد متغيرين: $f(x, y) = x^2 + y^2$. مدخلين ومخرج واحد، فالرسمة عايشة في 3D: $x$ و $y$ هما الأرضية، والارتفاع هو $z = f(x, y)$. الرسمة عبارة عن bowl. عند نقطة على الـ bowl مفيش tangent line واحد خلاص؛ بدل كده plane مسطح بيلمس السطح. ده الـ tangent plane.

الـ chart اللي تحت بيعرض الـ bowl $f(x, y) = x^2 + y^2$ مع الـ tangent plane بتاعه عند $(2, 4)$، حيث $f = 20$.

![](../Charts/chart-tangent-plane.png)

## إزاي تجيب الـ plane: شريحتين

اقطع السطح بـ vertical planes اتنين:

- ثبت $y = 4$. الشريحة هي الـ parabola $f(x, 4) = x^2 + 4^2 = x^2 + 16$، function في $x$ بس. الـ derivative بتاعها $2x$، فعند $x = 2$ الـ tangent line في الشريحة دي slopeه $4$.
- ثبت $x = 2$. الشريحة هي الـ parabola $f(2, y) = 2^2 + y^2 = 4 + y^2$، function في $y$ بس. الـ derivative بتاعها $2y$، فعند $y = 4$ الـ tangent line في الشريحة دي slopeه $8$.

خطين tangent متقاطعين بيحددوا plane واحد، والـ plane ده هو الـ tangent plane. في صورة معادلة، عند $(2, 4)$:

$$z = 20 + 4(x - 2) + 8(y - 4)$$

الـ slopes الاتنين $4$ و $8$ هما بالضبط الـ partial derivatives عند النقطة دي، وده الفيديو الجاي. (`week02_code.py` بيتحقق من الأرقام دي.)

> ملحوظة على الـ transcript: النقطة على $f(x) = x^2$ متقريه ملخبطة "0.2 comma four"؛ من الـ slope اللي هو 4 هي النقطة $(2, 4)$.
