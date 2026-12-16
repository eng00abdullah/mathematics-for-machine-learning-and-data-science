# Determinant as an Area

The determinant has a clean geometric meaning: it is the area of the image of the unit square (in 3D, the volume of the image of the unit cube). If that area is 0, the square collapsed and the matrix is singular.

For $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$:

$$\det A = 3 \cdot 2 - 1 \cdot 1 = 5$$

The unit square has area 1, and its image is a parallelogram with area 5. So this transformation multiplies all areas by 5, not just the unit square's area.

This chart shows the unit square and its image parallelogram with area 5.

![](../Charts/chart-determinant-area.png)

For the singular matrix $\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$, the determinant is $1 \cdot 2 - 2 \cdot 1 = 0$, and sure enough the square collapses to a line segment, which has area 0. The zero matrix sends the square to a point, area 0, determinant 0.

## Negative determinants and orientation

Swap the two columns of $A$ and you get $\begin{pmatrix} 1 & 3 \\ 2 & 1 \end{pmatrix}$ with determinant $1 \cdot 1 - 3 \cdot 2 = -5$. It is the same parallelogram, just with the two edge vectors taken in the opposite order. The sign records orientation: whether the transformation flips the plane over (like a mirror) or not. The size $|\det A|$ is the area scaling factor.

> Note: the lecture states the orientation sign the wrong way round. With columns taken in order, a positive determinant means the second vector is counterclockwise from the first (orientation preserved), and a negative determinant means it is clockwise (orientation flipped). In the example above, $(3,1)$ is clockwise from $(1,2)$, which is why the determinant is $-5$.

For singularity the sign does not matter at all. All that matters is $\det A \ne 0$.
