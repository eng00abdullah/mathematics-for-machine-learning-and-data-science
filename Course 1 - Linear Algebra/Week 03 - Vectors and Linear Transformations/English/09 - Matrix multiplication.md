# Matrix multiplication

Matrix multiplication is composition of linear transformations: do one transformation, then the other, and the product matrix does both at once.

## The example

First transformation:

$$A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}, \qquad (1,0) \to (3,1), \quad (0,1) \to (1,2)$$

Second transformation:

$$B = \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$$

Apply $B$ to where the basis vectors landed: $B(3,1) = (5,2)$ and $B(1,2) = (0,4)$. So overall $(1,0) \to (5,2)$ and $(0,1) \to (0,4)$, which means the combined matrix has columns $(5,2)$ and $(0,4)$:

$$BA = \begin{bmatrix} 5 & 0 \\ 2 & 4 \end{bmatrix}$$

> Small correction: midway, the transcript says $(3,1)$ goes to $(2,5)$. That is a slip — $B(3,1) = (2\cdot3 - 1,\ 0\cdot3 + 2\cdot1) = (5,2)$, which is also the final answer the lecture gives.

The three panels show the square at the start, after $A$, and after $B$.

![](../Charts/chart-matrix-multiplication.png)

## Watch the order

The product is written $BA$ even though $A$ acts first. That is because transformations act on a vector from the left: $B(Ax) = (BA)x$. Order matters in general: here $AB = \begin{bmatrix} 6 & -1 \\ 2 & 3 \end{bmatrix}$, which is not the same as $BA$.

## Computing it with dot products

Entry $(i, j)$ of the product is the dot product of row $i$ of the left matrix with column $j$ of the right matrix. For $BA$ above: top-left is $(2,-1)\cdot(3,1) = 5$, top-right is $(2,-1)\cdot(1,2) = 0$, bottom-left is $(0,2)\cdot(3,1) = 2$, bottom-right is $(0,2)\cdot(1,2) = 4$.

## Rectangular matrices

It also works when matrices are not square. A $2 \times 3$ times a $3 \times 4$ gives a $2 \times 4$. The rules:

- Columns of the first must match rows of the second (the inner numbers).
- The result takes its rows from the first matrix and its columns from the second.

$$(m \times n)(n \times p) = (m \times p)$$

The lecture checks a few entries of such a product: row $(3,1,4)$ dotted with column $(3,1,-2)$ is $9 + 1 - 8 = 2$; row $(3,1,4)$ with column $(0,5,1)$ is $0 + 5 + 4 = 9$; and the bottom-left entry, row $(2,-1,2)$ with column $(3,1,-2)$, is $6 - 1 - 4 = 1$. The full matrices are only shown on screen, not read out, so those three entries are what can be checked from the transcript.

```python
import numpy as np
A = np.array([[3.0, 1.0], [1.0, 2.0]])
B = np.array([[2.0, -1.0], [0.0, 2.0]])
B @ A   # [[5. 0.] [2. 4.]]  apply A first, then B
A @ B   # [[6. -1.] [2. 3.]] different order, different result
```
