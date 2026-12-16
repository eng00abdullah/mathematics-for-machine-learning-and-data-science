# Multiplying a matrix by a vector

Multiplying a matrix by a vector is really several dot products stacked on top of each other. It is also exactly how a system of linear equations is written.

## From equations to dot products

One equation, say $2a + 4b + c = 28$, is a dot product of the row $(2, 4, 1)$ with the column $(a, b, c)$.

Now take a system of three equations:

$$a + b + c = 10, \qquad a + 2b + c = 15, \qquad a + b + 2c = 12$$

Each equation is a dot product with the same vector $(a, b, c)$: the coefficient rows are $(1,1,1)$, $(1,2,1)$, and $(1,1,2)$.

> Note: the transcript garbles the third equation ("$a + b = c$ ... equal to 12"), but the coefficient row it gives is $(1, 1, 2)$ and the right-hand side is $12$, so the equation is $a + b + 2c = 12$ as written above.

## Stacking them into a matrix

Since the vector is the same in all three, stack the rows into a matrix:

$$\begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} \begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 10 \\ 15 \\ 12 \end{bmatrix}$$

Each entry of the result is the dot product of one row of the matrix with the vector. Solving this system gives $(a, b, c) = (3, 5, 2)$, and you can check: $3+5+2=10$, $3+10+2=15$, $3+5+4=12$.

This diagram shows the layout: rows of $A$ on the left, the vector in the middle, one result per row on the right.

![](../Charts/chart-matrix-vector.png)

## Shapes must match

The number of columns of the matrix must equal the length of the vector, otherwise you would be taking dot products of different-length vectors. The matrix does not need to be square: adding a fourth equation makes it $4 \times 3$, and multiplying by a length-3 vector gives a length-4 result. In general:

$$(m \times n) \text{ matrix} \times (n \text{-vector}) = (m \text{-vector})$$

```python
import numpy as np
A = np.array([[1, 1, 1], [1, 2, 1], [1, 1, 2]], dtype=float)
rhs = np.array([10, 15, 12], dtype=float)
x = np.linalg.solve(A, rhs)   # [3. 5. 2.]
A @ x                          # [10. 15. 12.]
```
