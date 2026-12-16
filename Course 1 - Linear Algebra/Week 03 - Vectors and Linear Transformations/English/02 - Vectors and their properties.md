# Vectors and their properties

A vector is just a tuple of numbers, like $(4, 3)$ or $(4, 3, 1)$. The number of coordinates is the dimension of the space it lives in. It also helps to see a vector as an arrow from the origin to that point. Two things describe it: its magnitude (size) and its direction.

## Magnitude: L1 and L2 norms

Take the vector $(4, 3)$. Imagine going from home to a store that is 4 blocks across and 3 blocks up.

- **L1 norm (taxicab distance):** you must follow the streets, so the distance is $4 + 3 = 7$.
- **L2 norm (helicopter distance):** you fly straight, so by Pythagoras the distance is $\sqrt{4^2 + 3^2} = \sqrt{25} = 5$.

The picture shows both ways of measuring the same vector, plus its angle.

![](../Charts/chart-vector-norms.png)

In general, for $x = (x_1, \dots, x_n)$:

$$\|x\|_1 = |x_1| + |x_2| + \dots + |x_n|$$

$$\|x\|_2 = \sqrt{x_1^2 + x_2^2 + \dots + x_n^2}$$

The absolute values in L1 are there because coordinates can be negative but a distance is always positive. If nobody says which norm, they mean L2, because that is the actual length of the arrow.

## Direction

For $(4, 3)$, if $\theta$ is the angle with the horizontal axis, then $\tan\theta = 3/4$, so

$$\theta = \arctan\left(\frac{3}{4}\right) \approx 0.64 \text{ rad} \approx 36.87^\circ$$

Different vectors can point the same way with different sizes. For example $(2, 1.5)$ is exactly half of $(4, 3)$, so same direction, norm $2.5$ instead of $5$.

## Notation

All of these mean the same vector $x$: written horizontally as a row, vertically as a column, with parentheses or square brackets, sometimes bold or with a small arrow in other books. Components are numbered with subscripts, so $x_2$ is the second component. In this course it is just plain $x$, and brackets are a reminder that a vector is like a skinny matrix.

```python
import numpy as np
v = np.array([4.0, 3.0])
np.linalg.norm(v, ord=1)   # 7.0  (L1)
np.linalg.norm(v)          # 5.0  (L2, the default)
np.degrees(np.arctan2(3, 4))  # 36.87
```
