# 10 - Some common derivatives - Higher degree polynomials

اللي جاي: الـ cubic $y = x^3$، نفس لعبة الـ secant، المرة دي عند $x = 0.5$ حيث $y = (1/2)^3 = 1/8$.

| $\Delta x$ | slope $\frac{(0.5+\Delta x)^3 - 0.125}{\Delta x}$ |
|---|---|
| 1 | $\frac{27/8 - 1/8}{1} = 3.25$ |
| 1/2 | $\frac{1 - 1/8}{1/2} = 1.75$ |
| 1/4 | 1.1875 |
| 1/8 | 0.953125 |
| 1/16 | 0.84765625 |
| 1/1000 | 0.7515 |

الـ slopes بتقرب من $0.75$، فـ $f'(0.5) = 0.75 = 3 \times 0.5^2$. رسمياً:

$$\frac{(x+\Delta x)^3 - x^3}{\Delta x} = 3x^2 + 3x\Delta x + \Delta x^2 \;\xrightarrow[\Delta x \to 0]{}\; 3x^2$$

(كل حد لسه فيه $\Delta x$ بيموت في الـ limit). إذن:

$$f(x) = x^3 \qquad\Longrightarrow\qquad f'(x) = 3x^2$$

نفس نمط $x^2 \to 2x$: نزّل الأس كمعامل ضرب، واطرح 1 من الأس. الفيديو الجاي بيخلي ده قاعدة عامة.

> غلطات في الـ transcript: $7/8$ متقري "0.86" (هو 0.875؛ الـ slope 1.75 لسه صح)، وكام قيمة $\Delta f$ متقربة جامد (0.3 و 0.12). الـ slopes في الجدول فوق هي الدقيقة، متأكد منها في `week01_code.py`.
