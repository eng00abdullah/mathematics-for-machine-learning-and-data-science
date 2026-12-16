# Matrix inverse

الـ inverse بتاع رقم هو اللي تضربه فيه عشان يديك $1$: inverse الـ $2$ هو $1/2$، و inverse الـ $-5$ هو $-1/5$. الـ inverse بتاع matrix اسمها $A$، وبيتكتب $A^{-1}$، هو الـ matrix اللي ضربها في $A$ بيدي الـ identity:

$$A A^{-1} = A^{-1} A = I$$

كـ transformation، $A^{-1}$ بترجع في اللي $A$ عملته: لو $A$ حولت مربع الوحدة لـ parallelogram، فـ $A^{-1}$ بترجع الـ parallelogram ده للمربع.

## مثال

بالنسبة للـ matrix المعتادة بتاعتنا:

$$A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}, \qquad A^{-1} = \begin{bmatrix} 2/5 & -1/5 \\ -1/5 & 3/5 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 2 & -1 \\ -1 & 3 \end{bmatrix}$$

تقدر تتأكد إن $A A^{-1} = I$ بأنك تضربهم.

التلات أجزاء بيورونا المربع، والـ parallelogram بعد $A$، والمربع تاني بعد تطبيق $A^{-1}$.

![](../Charts/chart-inverse.png)

## إزاي نجيبه

اكتب الـ inverse المجهول كده $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ وحط $A A^{-1} = I$. ده بيدي أربع dot products، يعني system من أربع معادلات خطية في $a, b, c, d$. حل بالحذف elimination هتطلع $a = 2/5$ و $b = -1/5$ و $c = -1/5$ و $d = 3/5$. عمليًا هتخلي numpy يعملها، بس كويس تعرف إنها بس حل معادلات خطية، مفيش حاجة جديدة.

## أحيانًا مفيش inverse

المحاضرة بتعمل كويزين. في الأول الـ inverse موجود وبيطلع $a = 1/4$ و $b = -1/4$ و $c = -1/8$ و $d = 5/8$ (الـ matrix نفسها بتظهر على الشاشة بس). في التاني الـ system هو:

$$a + c = 1, \qquad 2b + 2d = 0, \qquad 2a + 2c = 0, \qquad b + d = 1$$

وده تناقض: لو $a + c = 1$ يبقى $2a + 2c$ لازم تبقى $2$، مش $0$. فالـ matrix دي ملهاش inverse. الفيديو الجاي بيشرح بالظبط أنهي matrices ليها inverse وأنهي لأ.

```python
import numpy as np
A = np.array([[3.0, 1.0], [1.0, 2.0]])
Ainv = np.linalg.inv(A)
print(Ainv)            # [[ 0.4 -0.2] [-0.2  0.6]]
print(A @ Ainv)        # [[1. 0.] [0. 1.]]
```
