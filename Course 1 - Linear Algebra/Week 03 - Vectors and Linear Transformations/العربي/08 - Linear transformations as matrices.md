# Linear transformations as matrices

الفيديو اللي فات راح من matrix لـ transformation. ده بيعمل العكس: معاك الـ transformation، هات الـ matrix. وهو أسهل مما يبان.

## نقطتين بس اللي يهموا

افترض transformation بتبعت:

- $(0, 0) \to (0, 0)$ — دايمًا صح، مفيهاش معلومة.
- $(1, 0) \to (3, -1)$
- $(0, 1) \to (2, 3)$
- $(1, 1) \to (5, 2)$

مش محتاج كل ده. الـ basis vectors اللي هم $(1, 0)$ و $(0, 1)$ كفاية، عشان أي نقطة تانية تركيبة منهم. وخلي بالك إن $(1,1)$ وهي رايحة لـ $(5,2)$ دي بس $(3,-1) + (2,3)$.

## الـ columns هي الصور

الـ matrix بتتبني بأنك تحط نقطتين الوصول دول كـ columns بتوعها:

$$A = \begin{bmatrix} 3 & 2 \\ -1 & 3 \end{bmatrix}$$

الـ column الأول: $(1,0)$ رايحة فين. الـ column التاني: $(0,1)$ رايحة فين. دي القاعدة كلها، وبتشتغل عشان ضرب $A$ في $(1,0)$ بيطلع الـ column الأول، وضربها في $(0,1)$ بيطلع الـ column التاني.

الصورة بتوضح مربع الوحدة قبل وبعد، ومعلمة الـ column vectors الاتنين.

![](../Charts/chart-transformation-to-matrix.png)

دي كمان أسرع طريقة تبني بيها transformation matrix بنفسك: قرر عايز $(1,0)$ و $(0,1)$ يوصلوا فين (rotation أو shear أو stretch)، اكتبهم كـ columns، وخلاص.

```python
import numpy as np
B = np.column_stack([[3, -1], [2, 3]])  # الـ columns هي صور e1 و e2
print(B)
# [[ 3  2]
#  [-1  3]]
B @ [1, 1]   # [5 2]
```
