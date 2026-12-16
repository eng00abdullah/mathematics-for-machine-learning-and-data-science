# Eigenbases

Some bases are much more useful than others. The best one for a given transformation is its eigenbasis.

Take $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$. With the standard basis, $(1,0)$ goes to $(2,0)$ and $(0,1)$ goes to $(1,3)$: the square becomes a slanted parallelogram, hard to read.

Now choose a different basis: $(1,0)$ and $(1,1)$. Their images are $(2,0)$ and $(3,3)$. Notice the image parallelogram has sides parallel to the original parallelogram. The transformation is just a stretch by 2 in the horizontal direction and a stretch by 3 in the diagonal direction. Nothing rotates or shears.

This chart shows the eigenbasis parallelogram before and after the transformation, with sides staying parallel.

![](../Charts/chart-eigenbasis.png)

That is an eigenbasis: a basis where the transformation acts as separate stretches along each basis direction. The basis vectors are called eigenvectors, and the stretch factors (2 and 3 here) are called eigenvalues.

Why it helps: to find the image of a point like $(3,2)$, write it in the eigenbasis first, $(3,2) = 1 \cdot (1,0) + 2 \cdot (1,1)$. Then just stretch each piece: $2 \cdot (1,0) + 6 \cdot (1,1) = (8,6)$, which matches multiplying by the matrix directly. The complicated transformation becomes two simple stretchings.
