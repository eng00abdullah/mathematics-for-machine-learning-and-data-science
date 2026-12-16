# Determinants of Inverses

For an invertible matrix:

$$\det(A^{-1}) = \frac{1}{\det(A)}$$

Lecture examples: the usual matrix $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ has $\det A = 5$, and its inverse $A^{-1} = \begin{pmatrix} 0.4 & -0.2 \\ -0.2 & 0.6 \end{pmatrix}$ has determinant $0.2 = \frac{1}{5}$. Another example in the lecture has determinant 8, and its inverse has determinant $0.125 = \frac{1}{8}$. The singular matrix from before has determinant 0 and no inverse at all, which fits: 0 has no reciprocal.

## Proof in two lines

Use the product rule with $B = A^{-1}$:

$$\det(A)\,\det(A^{-1}) = \det(AA^{-1}) = \det(I) = 1$$

so $\det(A^{-1}) = 1/\det(A)$. The determinant of the identity is 1 because the identity does not change areas at all (for $2 \times 2$: $1 \cdot 1 - 0 \cdot 0 = 1$, and it is 1 in every size).

Geometrically it also makes sense: if $A$ stretches areas by 5, then undoing it with $A^{-1}$ must shrink areas by a factor of $\frac{1}{5}$.
