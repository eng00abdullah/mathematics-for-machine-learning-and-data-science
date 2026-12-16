# Vector operations

Vectors can be added, subtracted, and multiplied by a scalar, component by component.

## Addition and subtraction

With $u = (4, 1)$ and $v = (1, 3)$:

$$u + v = (4 + 1,\ 1 + 3) = (5, 4)$$

Geometrically the sum is the diagonal of the parallelogram formed by $u$ and $v$. Subtraction is the other diagonal:

$$u - v = (4 - 1,\ 1 - 3) = (3, -2)$$

> Careful with the order: the transcript's wording is a bit loose here, but $(3, -2)$ is $(4,1) - (1,3)$. If you subtract the other way you get $(-3, 2)$, the same arrow pointing opposite.

In general, for vectors $x$ and $y$ with the same number of components, $x + y$ and $x - y$ are formed component by component. The sizes must match, otherwise the operation is not defined.

## Distance between vectors

The difference tells you how far apart two vectors are. For $(1, 5)$ and $(6, 2)$, the difference is $(-5, 3)$, so:

- L1 distance: $|-5| + |3| = 8$
- L2 distance: $\sqrt{(-5)^2 + 3^2} = \sqrt{34} \approx 5.83$

In ML this is used all the time to measure how similar two data points are.

## Multiplying by a scalar

Multiplying a vector by a number $\lambda$ multiplies every component:

$$\lambda x = (\lambda x_1, \lambda x_2, \dots, \lambda x_n)$$

For example $3 \cdot (1, 2) = (3, 6)$, which stretches the arrow by a factor of 3. A negative scalar also flips it through the origin: $-2 \cdot (1, 2) = (-2, -4)$.

The left panel shows the parallelogram rule for addition, and the right panel shows stretching and flipping by a scalar.

![](../Charts/chart-vector-addition-scaling.png)

```python
import numpy as np
u = np.array([4.0, 1.0]); v = np.array([1.0, 3.0])
u + v        # [5. 4.]
u - v        # [3. -2.]
np.linalg.norm(np.array([1., 5.]) - np.array([6., 2.]))  # 5.83
3 * np.array([1., 2.])    # [3. 6.]
-2 * np.array([1., 2.])   # [-2. -4.]
```
