# Geometric Dot Product

الـ dot product ليه كمان معنى هندسي: بيقيس الـ vectors بتشاور في نفس الاتجاه قد إيه.

## الـ orthogonal vectors

خد $(-1, 3)$ و $(6, 2)$. دول متعامدين، والـ dot product بتاعهم:

$$(-1)(6) + (3)(2) = -6 + 6 = 0$$

ده دايمًا بيشتغل في الاتجاهين: vectorين بيبقوا orthogonal (متعامدين) لو وفقط لو الـ dot product بتاعهم $0$.

## معادلة الزاوية

لو $\theta$ هي الزاوية بين $u$ و $v$، يبقى:

$$u \cdot v = \|u\| \, \|v\| \cos\theta$$

ممكن تشوفها عن طريق الـ projection: اعمل إسقاط عمودي لـ $v$ على $u$ (الضل اللي $v$ بيسيبه على $u$)، وبعدين الـ dot product هو طول الـ projection بالإشارة مضروب في $\|u\|$. ولو عملت projection لـ $u$ على $v$ بدل كده هتطلع نفس الرقم.

حالات خاصة تستاهل تتحفظ:

- نفس الاتجاه: $\cos\theta = 1$، فـ $u \cdot v = \|u\|\|v\|$. وبالذات $u \cdot u = \|u\|^2$.
- متعامدين: $\cos\theta = 0$، فـ $u \cdot v = 0$.
- اتجاهات متعاكسة: الـ dot product بيبقى سالب.

## إشارة الـ dot product

ثبت $u = (6, 2)$ وقارن تلاتة vectors:

- $(-1, 3)$ متعامد معاه: dot product يساوي $0$.
- $(2, 4)$ في نفس الناحية، الزاوية $45^\circ$: dot product يساوي $6\cdot2 + 2\cdot4 = 20$، موجب.
- $(-4, 1)$ في الناحية التانية، الزاوية حوالي $147.53^\circ$: dot product يساوي $6\cdot(-4) + 2\cdot1 = -22$، سالب، عشان الـ projection بتاعه على $u$ بيشاور لورا.

> تصحيح صغير: الـ transcript بيقول "the sine of the dot product" هنا. المقصود الـ **sign** (الإشارة: موجب أو سالب أو صفر).

الصورة بتوضح $u$، والـ projection بتاع $(2,4)$ عليه، و vector من كل منطقة.

![](../Charts/chart-dot-projection.png)

يعني المستوى بيتقسم تلات حتت بالنسبة لـ $u$: خط التعامد اللي الـ dot product عنده $0$، ونص المستوى اللي عنده موجب، ونص المستوى اللي عنده سالب. دي بالظبط فكرة الـ linear classifier اللي هنشوفها آخر الأسبوع.

```python
import numpy as np
u = np.array([6.0, 2.0])
for other in [[-1, 3], [2, 4], [-4, 1]]:
    other = np.array(other, dtype=float)
    cos_theta = (u @ other) / (np.linalg.norm(u) * np.linalg.norm(other))
    print(u @ other, np.degrees(np.arccos(cos_theta)))
# 0.0 90.0 / 20.0 45.0 / -22.0 147.53
```
