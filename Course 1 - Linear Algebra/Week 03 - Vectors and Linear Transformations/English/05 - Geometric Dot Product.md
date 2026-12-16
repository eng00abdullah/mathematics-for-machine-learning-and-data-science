# Geometric Dot Product

The dot product also has a geometric meaning: it measures how much two vectors point in the same direction.

## Orthogonal vectors

Take $(-1, 3)$ and $(6, 2)$. They are perpendicular, and their dot product is

$$(-1)(6) + (3)(2) = -6 + 6 = 0$$

This always works both ways: two vectors are orthogonal (perpendicular) if and only if their dot product is $0$.

## The angle formula

If $\theta$ is the angle between $u$ and $v$, then

$$u \cdot v = \|u\| \, \|v\| \cos\theta$$

You can see it through projection: project $v$ perpendicularly onto $u$ (the shadow $v$ leaves on $u$), then the dot product is the signed length of that projection times $\|u\|$. Projecting $u$ onto $v$ instead gives the same number.

Special cases worth remembering:

- Same direction: $\cos\theta = 1$, so $u \cdot v = \|u\|\|v\|$. In particular $u \cdot u = \|u\|^2$.
- Perpendicular: $\cos\theta = 0$, so $u \cdot v = 0$.
- Opposite directions: the dot product is negative.

## Sign of the dot product

Fix $u = (6, 2)$ and compare three vectors:

- $(-1, 3)$ is perpendicular: dot product $0$.
- $(2, 4)$ is on the same side, angle $45^\circ$: dot product $6\cdot2 + 2\cdot4 = 20$, positive.
- $(-4, 1)$ is on the other side, angle about $147.53^\circ$: dot product $6\cdot(-4) + 2\cdot1 = -22$, negative, because its projection onto $u$ points backwards.

> Small correction: the transcript says "the sine of the dot product" here. It means the **sign** (positive, negative, or zero).

The picture shows $u$, the projection of $(2,4)$ onto it, and one vector from each region.

![](../Charts/chart-dot-projection.png)

So the plane splits into three parts relative to $u$: the perpendicular line where the dot product is $0$, the half-plane where it is positive, and the half-plane where it is negative. This is exactly the idea behind a linear classifier later in the week.

```python
import numpy as np
u = np.array([6.0, 2.0])
for other in [[-1, 3], [2, 4], [-4, 1]]:
    other = np.array(other, dtype=float)
    cos_theta = (u @ other) / (np.linalg.norm(u) * np.linalg.norm(other))
    print(u @ other, np.degrees(np.arccos(cos_theta)))
# 0.0 90.0 / 20.0 45.0 / -22.0 147.53
```
