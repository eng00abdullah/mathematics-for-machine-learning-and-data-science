# 26 - Uniform Distribution

أبسط continuous distribution: كل قيمة في interval $[a, b]$ متساوية الاحتمال. أتوبيس كل 10 دقايق، الجدول مش معروف — انتظارك متوزع بالتساوي على $[0, 10]$. كول سنتر بيرد أي وقت في $[0, 15]$ دقيقة باحتمال متساوي: 200 انتظار مسجل متناثرين بالتساوي، histogram ثابت تقريباً.

PDF ثابتة على $[a,b]$، صفر براها. الثابت مفروض من المساحة $= 1$: الارتفاع $\times (b-a) = 1$، فـ

$$f_X(x) = \frac{1}{b-a} \quad \text{لـ } a \le x \le b, \qquad X \sim \text{Uniform}(a, b)$$

لـ $[0, 15]$: الارتفاع $= 1/15 \approx 0.0667$، ومثلاً $P(T \le 5) = 5/15 = 1/3$. Interval أوسع، ارتفاع أقل — المساحة لازم تفضل 1.

الـ CDF: $F_X(x) = 0$ لـ $x < a$، $F_X(x) = 1$ لـ $x > b$، وفي النص هي كسر الـ interval المتغطي:

$$F_X(x) = \frac{x - a}{b - a} \qquad (a \le x \le b)$$

حالة خاصة $\text{Uniform}(0,1)$: ارتفاع PDF واحد، والـ CDF هي $F_X(x) = x$ بس — ثابت، قطري، ثابت. دي مهمة بره المحاضرة: هي اللي مولدات الأرقام العشوائية في الكمبيوتر بتنتجها، و lecture 29 بيبني كل sampling تاني فوقها.

الـ chart اللي تحت بيعرض uniform PDFs بعروض مختلفة ومنحنى CDF الـ Uniform(0,1).

![](../Charts/chart-uniform.png)

> [!note] غلطات في الـ transcript
> الـ transcript بيقول "a continuous variable is set to follow a continuous distribution if all possible values have the same frequency" — قصده الـ *uniform* distribution. وبيقرّب $1/15$ لـ 0.06؛ القيمة $0.0667$.
