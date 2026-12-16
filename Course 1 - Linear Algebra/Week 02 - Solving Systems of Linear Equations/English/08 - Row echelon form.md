# Row echelon form

Row echelon form can be reached using only row operations, no need to go through the system of equations. Since row operations preserve singularity (and rank), the reduced form tells you about the original matrix.

## Non-singular example

Start with $\begin{bmatrix} 5 & 1 \\ 4 & -3 \end{bmatrix}$. The goal is a zero in the bottom-left corner.

Divide each row by its leftmost non-zero entry:

$$\begin{bmatrix} 1 & 0.2 \\ 1 & -0.75 \end{bmatrix}$$

Subtract the first row from the second:

$$\begin{bmatrix} 1 & 0.2 \\ 0 & -0.95 \end{bmatrix}$$

Divide the second row by $-0.95$ to make the bottom-right entry 1:

$$\begin{bmatrix} 1 & 0.2 \\ 0 & 1 \end{bmatrix}$$

That is the row echelon form: ones on the diagonal, zero below.

## Singular example

Start with $\begin{bmatrix} 5 & 1 \\ 10 & 2 \end{bmatrix}$. Divide each row by its leftmost entry:

$$\begin{bmatrix} 1 & 0.2 \\ 1 & 0.2 \end{bmatrix}$$

Subtract the first row from the second:

$$\begin{bmatrix} 1 & 0.2 \\ 0 & 0 \end{bmatrix}$$

Now the second row is all zeros, so there is nothing to divide by — and that is fine. This is already the row echelon form. The zero row is the signature of singularity.

## Zero matrix

For $\begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$ there is nothing to do; it is its own row echelon form.

## Rank from row echelon form

Look at the diagonal ones: the first matrix has two ones and rank 2, the second has one one and rank 1, the zero matrix has zero ones and rank 0. That is the connection:

$$\text{rank} = \text{number of ones on the diagonal of the row echelon form}.$$

And a (square) matrix is non-singular if and only if its row echelon form has only ones on the diagonal and no zeros — full rank again.
