# 11 - Singular vs Non-Singular Matrices

بما إن الثوابت مش بتقرر الـ singularity، انساها وخلي الـ coefficients بس. حط الـ coefficients في صندوق — array، **matrix** — ودي matrix الـ system.

لـ system 1، $a + b = 0$ و $a + 2b = 0$ (وكتابة $a$ في صورة $1a$):

$$A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

كل row معادلة؛ وكل column فيه coefficients متغير واحد (العمود الأول لـ $a$ والتاني لـ $b$). وللـ system الـ singular، $a + b = 0$ و $2a + 2b = 0$:

$$S = \begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$$

الـ matrix مجرد array أرقام في مستطيل — $2 \times 2$ هنا، وأكبر بعدين. والـ matrices بتورث المصطلحات: الـ matrix **non-singular** لو الـ system بتاعها ليه حل وحيد، و **singular** لو لأ. فـ $A$ فوق non-singular و $S$ singular. وفيه اختبارات أسرع من حل الـ system، جاية في الفيديوهات الجاية.

## أنظمة $3 \times 3$ تاني

أنظمة $3 \times 3$ الأربعة من محاضرة 08: الأول complete و non-singular، والتلاتة التانيين singular (redundant و contradictory و redundant). صفر الثوابت وبص على الحلول:

1. **System الفاكهة** $a + b + c = 0$ و $a + 2b + c = 0$ و $a + b + 2c = 0$: non-singular، فالحل الوحيد هو اللي نعرفه أصلاً، $(0, 0, 0)$.
2. **System 2 و 3 بيبقوا نفس الـ system** بعد تصفير الثوابت: $a + b + c = 0$ و $a + b + 2c = 0$ و $a + b + 3c = 0$. بمقارنة معادلة 1 و 2، الـ $c$ الزيادة مش بتغير حاجة، فـ $c = 0$؛ وبعدين $a + b = 0$، يعني $a = -b$. الحلول: كل النقط $(-b, b, 0)$. Redundant و singular.
3. **System 4**: $a + b + c = 0$ و $2a + 2b + 2c = 0$ و $3a + 3b + 3c = 0$. الحلول كل النقط اللي فيها $a + b + c = 0$ — اختار $a$ و $b$ براحتك، وبعدين $c = -a - b$. Redundant و singular.

الـ coefficient matrices بتاعتهم (الـ rows معادلات، والـ columns coefficients الـ $a$ و $b$ و $c$):

$$\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}
\qquad
\begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 2 \\ 1 & 1 & 3 \end{pmatrix}
\qquad
\begin{pmatrix} 1 & 1 & 1 \\ 2 & 2 & 2 \\ 3 & 3 & 3 \end{pmatrix}$$

Non-singular و singular و singular بالترتيب — نفس حكم أنظمتهم. `week01_code.py` بيتحقق من دول: determinants تساوي $1$ و $0$ و $0$ و ranks تساوي $3$ و $2$ و $1$.
