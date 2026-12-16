# 03 - Partial derivatives - Part 2

مثال كمان عشان الـ partial derivatives تثبت، المرة دي المتغيرات مضروبة في بعض بدل ما تتجمع:

$$f(x, y) = 3x^2 y^3$$

## Partial derivative بالنسبة لـ $x$

خطوة 1: اعتبر $y$ constant. غطي $y^3$ بصندوق عشان تفتكر إنه مجرد رقم constant.

خطوة 2: اشتق بالقواعد العادية. الـ $3$ constant وبيضرب في الناتج، و derivative $x^2$ هو $2x$، والصندوق الـ constant $y^3$ بيضرب زي ما هو:

$$\frac{\partial f}{\partial x} = 3 \cdot 2x \cdot y^3 = 6xy^3$$

## Partial derivative بالنسبة لـ $y$

دلوقتي اعتبر $x$ هو الـ constant وغطي $x^2$ بصندوق. الـ $3$ بيضرب، والصندوق $x^2$ بيضرب، و derivative $y^3$ هو $3y^2$:

$$\frac{\partial f}{\partial y} = 3x^2 \cdot 3y^2 = 9x^2y^2$$

تحقق سريع عند نقطة، قول $(1, 2)$: $\frac{\partial f}{\partial x} = 6 \cdot 1 \cdot 8 = 48$ و $\frac{\partial f}{\partial y} = 9 \cdot 1 \cdot 4 = 36$. (`week02_code.py` بيأكد.)

العادة اللي تبنيها: قبل ما تشتق، قرر أنهي متغير هو "الحي" واعتبر كل الباقي مجرد أرقام.
