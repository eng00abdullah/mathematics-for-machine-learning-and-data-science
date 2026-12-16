# Cheat Sheet - Week 03

الـ vectors والـ linear transformations، النسخة المختصرة.

## Vectors

- L1 norm: $\|x\|_1 = |x_1| + \dots + |x_n|$ (مسافة taxicab)
- L2 norm: $\|x\|_2 = \sqrt{x_1^2 + \dots + x_n^2}$ (الطول الحقيقي، وهو الافتراضي)
- اتجاه $(a, b)$: $\theta = \arctan(b/a)$. مثال $(4,3)$: الـ norm يساوي $5$، و L1 يساوي $7$، والزاوية $36.87^\circ$.
- الجمع والطرح: مكون بمكون، والأحجام لازم تتساوى. $(4,1) + (1,3) = (5,4)$.
- المسافة بين vectors: norm الفرق. من $(1,5)$ لـ $(6,2)$: L1 يساوي $8$، و L2 يساوي $\sqrt{34} \approx 5.83$.
- الضرب في scalar: $\lambda x = (\lambda x_1, \dots, \lambda x_n)$. الـ $\lambda$ السالب بيقلب حوالين نقطة الأصل.

## Dot product

- $x \cdot y = x_1 y_1 + \dots + x_n y_n$، والنتيجة رقم. مثال $(2,4,1)\cdot(3,5,2) = 28$.
- $x \cdot x = \|x\|_2^2$
- $x \cdot y = \|x\|\|y\|\cos\theta$
- Orthogonal لو وفقط لو $x \cdot y = 0$. موجب: نفس الناحية. سالب: ناحية معاكسة.
- الـ transpose اللي هو $A^T$: الـ columns بتبقى rows والأبعاد بتتبدل. الـ dot product ممكن يتكتب $x^T y$.

## Matrices

- ضرب matrix في vector: كل عنصر dot product بين صف والـ vector. $(m \times n)(n) = (m)$.
- Linear transformation: columns الـ $A$ هم $(1,0)$ و $(0,1)$ رايحين فين. نقطة الأصل دايمًا ثابتة.
- ضرب الـ matrices: تركيب transformations. $BA$ معناها طبّق $A$ الأول وبعدين $B$. الترتيب بيفرق.
- العنصر $(i,j)$ في الناتج: صف $i$ من الشمال dot column $j$ من اليمين. $(m \times n)(n \times p) = (m \times p)$.
- Identity $I$: واحدات على الـ diagonal وأصفار في الباقي. $Ix = x$ و $IA = AI = A$.
- Inverse: $AA^{-1} = A^{-1}A = I$. بيرجع في الـ transformation.
- الـ inverse بيوجد لو وفقط لو non-singular، يعني $\det(A) \neq 0$. Singular يعني $\det = 0$ والمستوى اتفعص، مفيش رجوع.

## أرقام محلولة تفتكرها

- $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ بتبعت $(1,0) \to (3,1)$ و $(0,1) \to (1,2)$ و $(1,1) \to (4,3)$ و $(-2,3) \to (-3,4)$.
- $A^{-1} = \frac{1}{5}\begin{bmatrix} 2 & -1 \\ -1 & 3 \end{bmatrix}$، و $\det(A) = 5$.
- مع $B = \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$: $BA = \begin{bmatrix} 5 & 0 \\ 2 & 4 \end{bmatrix}$ لكن $AB = \begin{bmatrix} 6 & -1 \\ 2 & 3 \end{bmatrix}$.

## Neural networks

- طبقة واحدة: $a = \text{activation}(Wx + b)$. الـ perceptron عبارة عن neuron واحد بـ step activation.
- مثال الـ spam: weights $(1,1)$ و threshold $1.5$، أو bias $b = -1.5$ ونتأكد من الإشارة. نفس الـ weights والـ bias بيحسبوا AND.
- الـ dataset كلها مرة واحدة: data matrix في weight vector بيدي كل الـ scores في ضربة واحدة.

## numpy

```python
import numpy as np
np.linalg.norm(v)        # L2 norm
np.linalg.norm(v, ord=1) # L1 norm
x @ y                    # dot product / ضرب matrices
A.T                      # transpose
np.eye(n)                # identity
np.linalg.inv(A)         # inverse (بيفشل لو singular)
np.linalg.det(A)         # determinant
```
