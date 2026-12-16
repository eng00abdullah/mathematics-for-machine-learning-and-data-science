# Which matrices have an inverse?

Short answer: exactly the non-singular ones, and you can check with the determinant.

## The number analogy

Most numbers have a multiplicative inverse: $5$ has $1/5$, $8$ has $1/8$. But $0$ does not, because nothing times $0$ gives $1$. Matrices behave the same way. Some have inverses and some, like the contradictory example last video, do not.

## The rule

- **Non-singular** matrices always have an inverse. They are also called **invertible**, and their determinant is non-zero.
- **Singular** matrices never have an inverse. They are **non-invertible**, and their determinant is zero.

$$\det(A) \neq 0 \iff A^{-1} \text{ exists}, \qquad \det(A) = 0 \iff \text{no inverse}$$

A good way to remember it: non-zero determinant is like a non-zero number, zero determinant is like zero itself.

## Why singular means stuck

Geometrically, a singular matrix squashes the plane onto a line (or a point). Once everything is flattened, there is no way back — many different starting points land on the same place, so no transformation can undo it. For example $S = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ has $\det(S) = 1\cdot4 - 2\cdot2 = 0$, and its second row is just twice the first.

The picture shows that collapse: the whole grid ends up on one line. (This $S$ is my own example to draw the idea; the lecture's singular example is only shown on screen.)

![](../Charts/chart-singular.png)

For comparison, $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ has $\det(A) = 3\cdot2 - 1\cdot1 = 5 \neq 0$, so it is invertible, which matches last video.

```python
import numpy as np
A = np.array([[3.0, 1.0], [1.0, 2.0]])
np.linalg.det(A)                    # 5.0 -> invertible
S = np.array([[1.0, 2.0], [2.0, 4.0]])
np.linalg.det(S)                    # 0.0 -> singular
np.linalg.inv(S)                    # raises LinAlgError: Singular matrix
```
