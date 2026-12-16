# Singularity and Rank of Linear Transformations

A matrix is a linear transformation, so a transformation can be singular or non-singular too. The nice thing is that you can see it: look at what part of the plane the transformation covers. That covered part is called the image of the transformation.

Take $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$. It sends the unit square to a parallelogram, and the transformed grid covers every point of the plane. That is exactly what non-singular means: the image is the whole plane.

Now take the singular matrix $S = \begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$:

- $S(0,0) = (0,0)$
- $S(1,0) = (1,2)$
- $S(0,1) = (1,2)$ again
- $S(1,1) = (2,4)$

The square does not become a real parallelogram, it collapses to a line segment. The whole plane gets sent onto one line, so most of the plane is never covered. That is singularity.

Even more extreme is the zero matrix, which sends every vector to $(0,0)$. The image is just a point.

This chart shows the three cases side by side: image is a plane, a line, or a point.

![](../Charts/chart-singularity-rank.png)

## Rank = dimension of the image

The rank is simply the dimension of the image:

- $A$ above: image is the plane, dimension 2, rank 2 (non-singular).
- $S$: image is a line, dimension 1, rank 1 (singular).
- Zero matrix: image is a point, dimension 0, rank 0.

So rank is not just an algebraic count from row reduction, it tells you how many dimensions survive the transformation. A square matrix is non-singular exactly when its rank equals its size, i.e. nothing collapses.
