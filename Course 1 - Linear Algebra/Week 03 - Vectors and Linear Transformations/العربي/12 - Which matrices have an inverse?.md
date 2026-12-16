# Which matrices have an inverse?

الإجابة المختصرة: الـ non-singular بس، وتقدر تتأكد بالـ determinant.

## تشبيه الأرقام

معظم الأرقام ليها multiplicative inverse: الـ $5$ ليها $1/5$ والـ $8$ ليها $1/8$. بس الـ $0$ لأ، عشان مفيش حاجة في $0$ بتدي $1$. الـ matrices بتتصرف بنفس الطريقة. بعضها ليه inverse وبعضها، زي مثال التناقض في الفيديو اللي فات، لأ.

## القاعدة

- الـ **non-singular** matrices دايمًا ليها inverse. وبيتسموا كمان **invertible**، والـ determinant بتاعهم مش صفر.
- الـ **singular** matrices عمر ما ليها inverse. دول **non-invertible**، والـ determinant بتاعهم صفر.

$$\det(A) \neq 0 \iff A^{-1} \text{ موجود}, \qquad \det(A) = 0 \iff \text{مفيش inverse}$$

طريقة حلوة تفتكر بيها: determinant مش صفر زي رقم مش صفر، و determinant صفر زي الصفر نفسه.

## ليه singular يعني واقفين

هندسيًا، الـ singular matrix بتفعص المستوى على خط (أو نقطة). أول ما كل حاجة تتسطح، مفيش رجوع — نقط بداية مختلفة كتير بتقع في نفس المكان، فمفيش transformation تقدر ترجع في ده. مثلًا $S = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ الـ $\det(S) = 1\cdot4 - 2\cdot2 = 0$، والصف التاني بتاعها ضعف الأول بالظبط.

الصورة بتوضح الانهيار ده: الشبكة كلها بتقع على خط واحد. (الـ $S$ دي مثال من عندي عشان أرسم الفكرة؛ مثال المحاضرة الـ singular بيظهر على الشاشة بس.)

![](../Charts/chart-singular.png)

للمقارنة، $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ الـ $\det(A) = 3\cdot2 - 1\cdot1 = 5 \neq 0$، فهي invertible، وده بيطابق الفيديو اللي فات.

```python
import numpy as np
A = np.array([[3.0, 1.0], [1.0, 2.0]])
np.linalg.det(A)                    # 5.0 -> invertible
S = np.array([[1.0, 2.0], [2.0, 4.0]])
np.linalg.det(S)                    # 0.0 -> singular
np.linalg.inv(S)                    # بيرفع LinAlgError: Singular matrix
```
