# The dot product

الـ dot product طريقة مختصرة لكتابة مجموع ضربات متقابلة. بيظهر على طول، فمهم تبقى سريع فيه.

## مثال الفاكهة

اشتريت 2 تفاح و4 موز و1 كرزة. التفاحة بـ \$3 والموزة بـ \$5 والكرزة بـ \$2. الإجمالي:

$$2 \cdot 3 + 4 \cdot 5 + 1 \cdot 2 = 6 + 20 + 2 = 28$$

لو الكميات هي الـ vector اللي هو $(2, 4, 1)$ والأسعار هي $(3, 5, 2)$، فالإجمالي ده هو بالظبط الـ dot product بتاعهم. عادة بيتكتب الـ vector الأول كـ row والتاني كـ column.

## التعريف

لو $x$ و $y$ عندهم نفس عدد المكونات:

$$x \cdot y = x_1 y_1 + x_2 y_2 + \dots + x_n y_n$$

النتيجة رقم واحد، مش vector. وممكن تشوفه مكتوب بـ angle brackets كده $\langle x, y \rangle$.

## الـ dot product مع نفسه بيدي الـ norm

بالنسبة لـ $v = (4, 3)$:

$$v \cdot v = 4 \cdot 4 + 3 \cdot 3 = 25 = \|v\|^2$$

ده دايمًا صح: $\|x\|_2 = \sqrt{x \cdot x}$.

## الـ transpose

الـ transpose بيحول column vector لـ row vector والعكس. بيتكتب بـ superscript $T$. وبيشتغل كمان على الـ matrices: كل column في الأصلية بيبقى row في الـ transpose، فالأبعاد بتتبدل. Matrix أبعادها $3 \times 2$ الـ transpose بتاعها $2 \times 3$.

$$A = \begin{bmatrix} 2 & 1 \\ 4 & 0 \\ 1 & 5 \end{bmatrix}, \qquad A^T = \begin{bmatrix} 2 & 4 & 1 \\ 1 & 0 & 5 \end{bmatrix}$$

الـ transpose بيستخدم كتير عشان نظبط الـ vectors قبل الـ dot product، ونكتبه $x^T y$.

```python
import numpy as np
amounts = np.array([2, 4, 1]); prices = np.array([3, 5, 2])
amounts @ prices   # 28
v = np.array([4.0, 3.0])
v @ v              # 25.0, وهو ||v||^2
M = np.array([[2, 1], [4, 0], [1, 5]])
M.T                # shape (2, 3)
```
