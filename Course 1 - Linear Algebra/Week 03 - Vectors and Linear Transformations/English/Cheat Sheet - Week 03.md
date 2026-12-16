# Cheat Sheet - Week 03

Vectors and linear transformations, the short version.

## Vectors

- L1 norm: $\|x\|_1 = |x_1| + \dots + |x_n|$ (taxicab distance)
- L2 norm: $\|x\|_2 = \sqrt{x_1^2 + \dots + x_n^2}$ (actual length, the default)
- Direction of $(a, b)$: $\theta = \arctan(b/a)$. Example $(4,3)$: norm $5$, L1 $7$, angle $36.87^\circ$.
- Addition/subtraction: component by component, sizes must match. $(4,1) + (1,3) = (5,4)$.
- Distance between vectors: norm of the difference. $(1,5)$ to $(6,2)$: L1 $= 8$, L2 $= \sqrt{34} \approx 5.83$.
- Scalar multiplication: $\lambda x = (\lambda x_1, \dots, \lambda x_n)$. Negative $\lambda$ flips through the origin.

## Dot product

- $x \cdot y = x_1 y_1 + \dots + x_n y_n$, result is a number. Example $(2,4,1)\cdot(3,5,2) = 28$.
- $x \cdot x = \|x\|_2^2$
- $x \cdot y = \|x\|\|y\|\cos\theta$
- Orthogonal if and only if $x \cdot y = 0$. Positive: same side. Negative: opposite side.
- Transpose $A^T$: columns become rows, dimensions swap. Dot product can be written $x^T y$.

## Matrices

- Matrix times vector: each entry is a dot product of a row with the vector. $(m \times n)(n) = (m)$.
- Linear transformation: columns of $A$ are where $(1,0)$ and $(0,1)$ land. Origin always stays.
- Matrix multiplication: composition of transformations. $BA$ means apply $A$ first, then $B$. Order matters.
- Entry $(i,j)$ of a product: row $i$ of the left matrix dot column $j$ of the right. $(m \times n)(n \times p) = (m \times p)$.
- Identity $I$: ones on diagonal, zeros elsewhere. $Ix = x$, $IA = AI = A$.
- Inverse: $AA^{-1} = A^{-1}A = I$. It undoes the transformation.
- Inverse exists if and only if non-singular, i.e. $\det(A) \neq 0$. Singular ($\det = 0$) means the plane got flattened, no way back.

## Worked numbers to remember

- $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ sends $(1,0) \to (3,1)$, $(0,1) \to (1,2)$, $(1,1) \to (4,3)$, $(-2,3) \to (-3,4)$.
- $A^{-1} = \frac{1}{5}\begin{bmatrix} 2 & -1 \\ -1 & 3 \end{bmatrix}$, $\det(A) = 5$.
- With $B = \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$: $BA = \begin{bmatrix} 5 & 0 \\ 2 & 4 \end{bmatrix}$ but $AB = \begin{bmatrix} 6 & -1 \\ 2 & 3 \end{bmatrix}$.

## Neural networks

- One layer: $a = \text{activation}(Wx + b)$. A perceptron is one neuron with a step activation.
- Spam example: weights $(1,1)$, threshold $1.5$, or bias $b = -1.5$ and check sign. Same weights and bias compute AND.
- Whole dataset at once: data matrix times weight vector gives all scores in one product.

## numpy

```python
import numpy as np
np.linalg.norm(v)        # L2 norm
np.linalg.norm(v, ord=1) # L1 norm
x @ y                    # dot product / matrix product
A.T                      # transpose
np.eye(n)                # identity
np.linalg.inv(A)         # inverse (fails if singular)
np.linalg.det(A)         # determinant
```
