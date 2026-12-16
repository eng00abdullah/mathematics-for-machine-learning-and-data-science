# Span in Linear Algebra

The span of a set of vectors is the set of all points you can reach by walking in those directions, i.e. all their linear combinations:

$$\text{span}\{v_1, \dots, v_k\} = \{a_1 v_1 + \dots + a_k v_k\}$$

- One vector spans the line through it and the origin.
- Two vectors that are not parallel span the whole plane.
- Two parallel vectors (same or opposite direction) still span only their line.

This chart shows those three cases.

![](../Charts/chart-span.png)

## A basis is a minimal spanning set

Two parallel vectors span their line, but they are not a basis of that line, because one of them alone already spans it. A basis has no redundant vectors. Same in the plane: three vectors can span the plane, but any two non-parallel ones among them already do, so three is too many for a basis.

The number of vectors in a basis equals the dimension of the space (1 for a line, 2 for the plane, 3 for 3D space), and every basis of the same space has the same number of vectors.

## Linear independence

Vectors are linearly independent if none of them can be written as a linear combination of the others. If one can, the set is linearly dependent, and adding that vector does not grow the span.

Lecture example: $v_1 = (-1,1)$, $v_2 = (2,1)$, $v_3 = (-5,3)$. Try to write $v_3 = \alpha v_1 + \beta v_2$:

$$-\alpha + 2\beta = -5, \qquad \alpha + \beta = 3$$

Adding the equations gives $3\beta = -2$, so $\beta = -\frac{2}{3}$ and $\alpha = \frac{11}{3}$. A solution exists, so $v_3$ is a combination of the others and the set is dependent. In the plane this always happens with 3 or more vectors, and in 3D with 4 or more: more vectors than the dimension means dependence.

## Formal definition of a basis

A basis of a vector space is a set of vectors that:

1. spans the space, and
2. is linearly independent.

Careful: $n$ vectors in an $n$-dimensional space do not automatically form a basis. Two parallel vectors in the plane are the standard counterexample.
