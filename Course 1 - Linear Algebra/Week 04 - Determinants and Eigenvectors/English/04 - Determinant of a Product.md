# Determinant of a Product

The rule is as simple as it could be:

$$\det(AB) = \det(A)\,\det(B)$$

Lecture example: $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ has $\det A = 5$, and $B = \begin{pmatrix} 1 & 1 \\ -2 & 1 \end{pmatrix}$ has $\det B = 1 \cdot 1 - 1 \cdot (-2) = 3$. Their product is

$$AB = \begin{pmatrix} 1 & 4 \\ -3 & 3 \end{pmatrix}, \qquad \det(AB) = 1 \cdot 3 - 4 \cdot (-3) = 15 = 5 \cdot 3$$

## Why it makes sense geometrically

A determinant is an area scaling factor. $A$ multiplies every area by 5 and $B$ multiplies every area by 3, so doing one after the other multiplies areas by $5 \cdot 3 = 15$. The unit square (area 1) ends up as a parallelogram of area 15, which is exactly $\det(AB)$.

This is much easier to remember than expanding the product algebraically, and it works for square matrices of any size.

## A singular factor kills the product

Quiz from the lecture: what about the product of a singular and a non-singular matrix, in any order? Since the singular one has determinant 0,

$$\det(AB) = \det(A) \cdot 0 = 0$$

so the product is always singular. Geometrically, one of the steps collapses the plane onto a line (area multiplied by 0), and no later step can un-collapse it. It is the same as numbers: anything times zero is zero.
