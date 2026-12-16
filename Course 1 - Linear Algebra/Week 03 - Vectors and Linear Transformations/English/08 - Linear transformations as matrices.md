# Linear transformations as matrices

Last video went from a matrix to a transformation. This one goes the other way: given the transformation, find the matrix. It is easier than it sounds.

## Only two points matter

Suppose a transformation sends:

- $(0, 0) \to (0, 0)$ — always true, no information.
- $(1, 0) \to (3, -1)$
- $(0, 1) \to (2, 3)$
- $(1, 1) \to (5, 2)$

You do not need all of that. The two basis vectors $(1, 0)$ and $(0, 1)$ are enough, because every other point is a combination of them. Note $(1,1)$ landing on $(5,2)$ is just $(3,-1) + (2,3)$.

## The columns are the images

The matrix is built by putting those two landing points as its columns:

$$A = \begin{bmatrix} 3 & 2 \\ -1 & 3 \end{bmatrix}$$

First column: where $(1,0)$ goes. Second column: where $(0,1)$ goes. That is the whole rule, and it works because multiplying $A$ by $(1,0)$ picks out the first column, and multiplying by $(0,1)$ picks out the second.

The picture shows the unit square before and after, with the two column vectors marked.

![](../Charts/chart-transformation-to-matrix.png)

This is also the fastest way to build a transformation matrix yourself: decide where you want $(1,0)$ and $(0,1)$ to land (a rotation, a shear, a stretch), write those as columns, and you are done.

```python
import numpy as np
B = np.column_stack([[3, -1], [2, 3]])  # columns are the images of e1, e2
print(B)
# [[ 3  2]
#  [-1  3]]
B @ [1, 1]   # [5 2]
```
