# Matrix row-reduction

Matrix row reduction (Gaussian elimination) is the same elimination you do on equations, but applied to the rows of the coefficient matrix. The point is to reach a simplified form that tells you a lot about the matrix.

## From equations to matrix

For $5a + b = 17$ and $4a - 3b = 6$, forget the constants 17 and 6 for now and keep only coefficients:

$$\begin{bmatrix} 5 & 1 \\ 4 & -3 \end{bmatrix}$$

Eliminating $a$ from the second equation corresponds to row operations on this matrix, giving the intermediate form

$$\begin{bmatrix} 1 & 0.2 \\ 0 & 1 \end{bmatrix}$$

Ones on the main diagonal, zeros underneath it. This is called row echelon form. A bit more manipulation clears the $0.2$ as well:

$$\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$$

This is the reduced row echelon form. It matches the solved system $a = 3$, $b = 2$, written as $1a + 0b = 3$ and $0a + 1b = 2$.

## Singular examples

For the redundant system ($a + b = 10$, $2a + 2b = 20$), reduction gives

$$\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$$

which is also row echelon form; the zero row is the matrix version of the equation $0 = 0$.

For the quiz system $5a + b = 11$, $10a + 2b = 22$, subtracting twice the first row from the second gives the row echelon form

$$\begin{bmatrix} 1 & 0.2 \\ 0 & 0 \end{bmatrix}$$

And the zero matrix $\begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$ cannot be reduced any further; it is already its own row echelon form.

## What row echelon form looks like (2x2 case)

On the diagonal there are some ones, then possibly some zeros. Below the diagonal everything is zero. To the right of a one, any number is allowed; to the right of a diagonal zero, everything must be zero. For $2 \times 2$ matrices only three things can happen: two ones on the diagonal, one one, or zero ones — exactly the three examples above. The count of ones will turn out to be the rank.
