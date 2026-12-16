# The dot product

The dot product is a compact way to write a sum of pairwise products. It comes up constantly, so it is worth being fluent with it.

## The fruit example

You buy 2 apples, 4 bananas, and 1 cherry. Apples cost \$3, bananas \$5, cherries \$2. The total is

$$2 \cdot 3 + 4 \cdot 5 + 1 \cdot 2 = 6 + 20 + 2 = 28$$

If amounts are the vector $(2, 4, 1)$ and prices are $(3, 5, 2)$, that total is exactly their dot product. Usually it is written with the first vector as a row and the second as a column.

## Definition

For two vectors $x$ and $y$ with the same number of components:

$$x \cdot y = x_1 y_1 + x_2 y_2 + \dots + x_n y_n$$

The result is a single number, not a vector. You may also see it written with angle brackets, $\langle x, y \rangle$.

## Dot product with itself gives the norm

For $v = (4, 3)$:

$$v \cdot v = 4 \cdot 4 + 3 \cdot 3 = 25 = \|v\|^2$$

This is always true: $\|x\|_2 = \sqrt{x \cdot x}$.

## Transpose

The transpose turns a column vector into a row vector and back. It is written with a superscript $T$. It also works on matrices: each column of the original becomes a row of the transpose, so the dimensions swap. A $3 \times 2$ matrix transposes to a $2 \times 3$ matrix.

$$A = \begin{bmatrix} 2 & 1 \\ 4 & 0 \\ 1 & 5 \end{bmatrix}, \qquad A^T = \begin{bmatrix} 2 & 4 & 1 \\ 1 & 0 & 5 \end{bmatrix}$$

The transpose is often used to line vectors up for a dot product, writing it as $x^T y$.

```python
import numpy as np
amounts = np.array([2, 4, 1]); prices = np.array([3, 5, 2])
amounts @ prices   # 28
v = np.array([4.0, 3.0])
v @ v              # 25.0, which is ||v||^2
M = np.array([[2, 1], [4, 0], [1, 5]])
M.T                # shape (2, 3)
```
