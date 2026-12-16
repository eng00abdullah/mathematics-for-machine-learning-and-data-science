# Matrices as linear transformations

A matrix is not only a system of equations. It is also a linear transformation: a structured way of sending every point in the plane to another point in the plane.

## The example matrix

Take

$$A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$$

To find where a point goes, write it as a column vector and multiply by $A$:

- $(0, 0) \to (0, 0)$ — the origin always stays at the origin.
- $(1, 0) \to (3, 1)$
- $(0, 1) \to (1, 2)$
- $(1, 1) \to (4, 3)$

So the unit square becomes a parallelogram. The square and the parallelogram are both called a basis, and both tile the whole plane, which is why the transformation can be read as a change of coordinates: to find where $(-2, 3)$ goes, walk 2 steps in the negative first basis direction and 3 steps in the second, in the new coordinates. That lands on $(-3, 4)$, and indeed $A(-2, 3) = (-3, 4)$.

The picture shows the grid and unit square before and after applying $A$.

![](../Charts/chart-linear-transformation.png)

## The shopping reading

The same matrix can be read as shopping: day 1 you buy 3 apples and 1 banana, day 2 you buy 1 apple and 2 bananas. If an apple costs $a$ and a banana costs $b$, then $A(a, b)$ gives what you paid on each day. If both cost \$1, you pay \$4 on day 1 and \$3 on day 2 — that is the point $(1,1)$ going to $(4,3)$. The transformation changes coordinates from "prices" to "amounts paid per day".

## Why this view helps

Once a matrix is a transformation, things like composition (next videos), the identity, and the inverse become pictures instead of algebra: stretching, rotating, and shearing the plane, and undoing those moves.

```python
import numpy as np
A = np.array([[3.0, 1.0], [1.0, 2.0]])
for p in [(0, 0), (1, 0), (0, 1), (1, 1), (-2, 3)]:
    print(p, "->", tuple((A @ np.array(p, dtype=float)).astype(int)))
# (0,0)->(0,0)  (1,0)->(3,1)  (0,1)->(1,2)  (1,1)->(4,3)  (-2,3)->(-3,4)
```
