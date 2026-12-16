# Practice Questions - Week 01

جرّب كل واحدة قبل ما تفتح الإجابة.

**Q1.** عربية عند 122 m عند $t = 10$ ثواني و 202 m عند $t = 15$ ثانية. إيه الـ average velocity بتاعتها على الفترة دي، وليه ده مش بالضرورة velocity بتاعتها عند $t = 12.5$ ثانية؟ إيه البيانات الإضافية اللي تديلك تقدير أحسن؟

<details>
<summary>Answer</summary>

$(202-122)/(15-10) = 80/5 = 16$ m/s. ده slope الـ secant line، average على الفترة كلها؛ جوه الفترة العربية ممكن تكون أسرع أو أبطأ. قياسات أقرب لـ 12.5 ثانية تديلك تقدير أحسن — مثلاً مواضع عند 12 ثانية (155 m) و 13 ثانية (170 m) تديلك $(170-155)/1 = 15$ m/s. الـ instantaneous velocity الدقيقة هي limit لما الفترة تصغر لنقطة: tangent slope.
</details>

**Q2.** اشتق: (a) $f(x) = 7$ (b) $f(x) = 3x - 5$ (c) $f(x) = x^5$ (d) $f(x) = x^{-3}$

<details>
<summary>Answer</summary>

(a) $0$. (b) $3$ — الـ intercept بيختفي. (c) $5x^4$. (d) $-3x^{-4}$ (power rule: الأس ينزل، اطرح 1).
</details>

**Q3.** لـ $f(x) = x^2$، احسب secant slope عند $x = 1$ بـ $\Delta x = 0.5$ وبـ $\Delta x = 0.25$. بيقربوا من قيمة إيه، وإيه $f'(1)$؟

<details>
<summary>Answer</summary>

$\Delta x = 0.5$: $(2.25-1)/0.5 = 2.5$. $\Delta x = 0.25$: $(1.5625-1)/0.25 = 2.25$. بيقربوا من 2، وفعلاً $f'(x) = 2x$ يديلك $f'(1) = 2$.
</details>

**Q4.** فين $f(x) = x^2 - 6x + 5$ بتتصغّر؟ استخدم الـ derivative، وادّي قيمة الـ minimum.

<details>
<summary>Answer</summary>

$f'(x) = 2x - 6 = 0$ يديلك $x = 3$ (sum و scalar rules حد حد). قيمة الـ minimum $f(3) = 9 - 18 + 5 = -4$. الـ parabola فاتحة لفوق، فالـ candidate ده هو global minimum.
</details>

**Q5.** اشتق $f(x) = 4x^3 + 2\sin x - \log x$.

<details>
<summary>Answer</summary>

حد حد (scalar + sum rules): $f'(x) = 12x^2 + 2\cos x - 1/x$.
</details>

**Q6.** اشتق $f(x) = x^2 e^x$ وقيّم عند $x = 1.3$ تقريباً. (قارن بـ `week01_code.py`.)

<details>
<summary>Answer</summary>

Product rule: $f'(x) = 2x e^x + x^2 e^x = e^x(2x + x^2)$. عند $x = 1.3$: $\approx 15.7413$، مطابق الـ numeric derivative في الكود.
</details>

**Q7.** اشتق $f(x) = (x^2+1)^3$. اشرح outer derivative بيتقيّم فين.

<details>
<summary>Answer</summary>

Chain rule: $f'(x) = 3(x^2+1)^2 \cdot 2x$. الـ outer derivative $3(\cdot)^2$ بيتقيّم عند الـ inside function $x^2+1$ (مش عند $x$)، وبعدين يتضرب في inner derivative $2x$. عند $x = 1.3$ ده $\approx 56.4416$.
</details>

**Q8.** $f(x) = x^2$ و $g(y) = \sqrt{y}$ inverses. من غير اشتقاق $\sqrt{y}$ مباشرة، أوجد $g'(9)$.

<details>
<summary>Answer</summary>

$g'(y) = 1/f'(x)$ حيث $y = f(x)$. $y = 9$ معناه $x = 3$، و $f'(3) = 6$، فـ $g'(9) = 1/6$. (نفس نمط $g'(1) = 1/2$ و $g'(4) = 1/4$ في المحاضرة.)
</details>

**Q9.** إيه slope الـ tangent لـ $y = e^x$ عند $x = 2$؟ و slope الـ tangent لـ $y = \log x$ عند $x = e^2$؟ ليه مرتبطين؟

<details>
<summary>Answer</summary>

$(e^x)' = e^x$، فعند $x = 2$ الـ slope هو $e^2 \approx 7.39$ — مساوي الارتفاع. $(\log x)' = 1/x$، فعند $x = e^2$ الـ slope هو $1/e^2 \approx 0.135$. هما مقلوبات لأن $\log$ هو inverse $e^x$، والـ inverse functions ليها tangent slopes مقلوبة عند نقط مقابلة.
</details>

**Q10.** لكل function، قول فين مش differentiable وليه: (a) $|x|$ (b) $f(x) = 2$ لـ $x < -1$، $x+1$ لـ $x > -1$ (c) $x^{1/3}$.

<details>
<summary>Answer</summary>

(a) عند $x = 0$: corner — slope شمال $-1$، يمين $+1$، مفيش tangent وحيد. (b) عند $x = -1$: jump discontinuity؛ مش continuous هناك، فمش differentiable. (c) عند $x = 0$: vertical tangent، slope undefined.
</details>

**Q11.** بنك بيدفع فايدة سنوية 100% compound شهري (bank 12). بدءاً من \$1، كام بعد سنة؟ إيه الـ limit المطلق بـ compound متكرر بلا نهاية؟

<details>
<summary>Answer</summary>

$(1 + 1/12)^{12} \approx \$2.613$. الـ limit لما $n \to \infty$ لـ $(1+1/n)^n$ هو $e \approx \$2.71828$ — compound أكتر دايماً بيساعد، بس بعوائد متناقصة محكومة بـ $e$.
</details>

**Q12.** Power lines عند مواضع 2 و 8. البيت يروح فين عشان يصغّر $(x-2)^2 + (x-8)^2$، وإيه تكلفة الـ minimum؟ لو خط تالت اتضاف عند موضع 5؟

<details>
<summary>Answer</summary>

Midpoint: $x = (2+8)/2 = 5$، تكلفة $9 + 9 = 18$. بخطوط عند 2 و 8 و 5 الأمثل هو average $(2+8+5)/3 = 5$ تاني، تكلفة $9 + 9 + 0 = 18$. عموماً أمثل squared-loss هو average المواضع.
</details>

**Q13.** في لعبة العملة (7 heads و 3 tails)، احسب $P(\text{win})$ لـ $p = 0.7$ و $p = 0.5$. وبعدين استخدم خدعة الـ log عشان تبين $p = 0.7$ أمثل بين كل العملات.

<details>
<summary>Answer</summary>

$p = 0.7$: $0.7^7 \cdot 0.3^3 \approx 0.00222$. $p = 0.5$: $0.5^{10} \approx 0.00098$. لـ $p$ عامة، كبّر $G(p) = 7\log p + 3\log(1-p)$ (نفس maximizer $g(p) = p^7(1-p)^3$). $G'(p) = 7/p - 3/(1-p) = 0$ يديلك $7(1-p) = 3p$، فـ $p = 0.7$. الأطراف $p = 0, 1$ تديلك احتمال 0، فـ $p = 0.7$ هو global optimum.
</details>

**Q14.** ليه ML بيصغّر log loss بدل ما يكبّر حاصل ضرب احتمالات مباشرة؟ ادّي السببين من المحاضرة، بمثال $0.5^{1000}$.

<details>
<summary>Answer</summary>

(1) Derivatives: حاصل ضرب حدود كتير محتاج product rule متكرر وبيبقى فوضى؛ log بيحوّله لمجموع، بيتشتق حد حد (كل حد بيساهم بحاجة زي $1/p$). (2) حسابات: حاصل ضرب أرقام كتير في $(0,1)$ بيعمل underflow — $0.5^{1000} \approx 9.3\times10^{-302}$ قرب حد التمثيل أصلاً، وحاصل ضرب أطول بينهار لـ 0. الـ log، $1000\log 0.5 \approx -693.1$، رقم مريح. بنصغّر سالب الـ log لأن $\log p < 0$ لـ $0<p<1$، مخلي log loss كمية موجبة للتصغير.
</details>
