# Multiplying a matrix by a vector

ضرب matrix في vector هو في الحقيقة كذا dot product محطوطين فوق بعض. وهو كمان بالظبط الطريقة اللي بيتكتب بيها system of linear equations.

## من المعادلات للـ dot products

معادلة واحدة، زي $2a + 4b + c = 28$، هي dot product بين الـ row اللي هو $(2, 4, 1)$ والـ column اللي هو $(a, b, c)$.

دلوقتي خد system من تلات معادلات:

$$a + b + c = 10, \qquad a + 2b + c = 15, \qquad a + b + 2c = 12$$

كل معادلة عبارة عن dot product مع نفس الـ vector اللي هو $(a, b, c)$: صفوف المعاملات هي $(1,1,1)$ و $(1,2,1)$ و $(1,1,2)$.

> ملحوظة: الـ transcript ملخبط في المعادلة التالتة (بيقول "$a + b = c$ ... تساوي 12")، بس صف المعاملات اللي قاله هو $(1, 1, 2)$ والطرف اليمين $12$، فالمعادلة هي $a + b + 2c = 12$ زي ما هي مكتوبة فوق.

## تجميعهم في matrix

بما إن الـ vector واحد في التلاتة، حط الصفوف فوق بعض في matrix:

$$\begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} \begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 10 \\ 15 \\ 12 \end{bmatrix}$$

كل عنصر في النتيجة هو dot product بين صف من الـ matrix والـ vector. حل الـ system ده بيدي $(a, b, c) = (3, 5, 2)$، وتقدر تتأكد: $3+5+2=10$ و $3+10+2=15$ و $3+5+4=12$.

الرسم ده بيوضح الترتيب: صفوف $A$ على الشمال، والـ vector في النص، ونتيجة لكل صف على اليمين.

![](../Charts/chart-matrix-vector.png)

## الأبعاد لازم تظبط

عدد columns الـ matrix لازم يساوي طول الـ vector، غير كده هتبقى بتعمل dot products لـ vectors بأطوال مختلفة. الـ matrix مش لازم تبقى مربعة: لو زودت معادلة رابعة هتبقى $4 \times 3$، وضربها في vector طوله 3 بيدي نتيجة طولها 4. بشكل عام:

$$(m \times n) \text{ matrix} \times (n \text{-vector}) = (m \text{-vector})$$

```python
import numpy as np
A = np.array([[1, 1, 1], [1, 2, 1], [1, 1, 2]], dtype=float)
rhs = np.array([10, 15, 12], dtype=float)
x = np.linalg.solve(A, rhs)   # [3. 5. 2.]
A @ x                          # [10. 15. 12.]
```
