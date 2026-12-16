# On the Number of Eigenvectors

A $3 \times 3$ matrix does not always have three eigenvector directions. It depends on repeated eigenvalues and on whether each repeated eigenvalue still gives enough independent directions.

## Repeated eigenvalue, still fine

$$A = \begin{pmatrix} 2 & 0 & 0 \\ -1 & 4 & -0.5 \\ 0 & 0 & 2 \end{pmatrix}$$

The characteristic polynomial is $(2-\lambda)^2 (4-\lambda)$, so the eigenvalues are 4, 2, 2. Solving $Av = \lambda v$:

- $\lambda = 4$: direction $(0,1,0)$.
- $\lambda = 2$: the only condition is $x_1 = 2x_2 - 0.5x_3$, with $x_2, x_3$ free. Choosing $(x_2, x_3) = (1,0)$ gives $(2,1,0)$, and $(1,2)$ gives $(1,1,2)$. Two genuinely different directions.

So there are three eigenvector directions in total and an eigenbasis exists, even with a repeated eigenvalue.

## Change one entry and it breaks

Change the bottom-left entry from 0 to 4:

$$A = \begin{pmatrix} 2 & 0 & 0 \\ -1 & 4 & -0.5 \\ 4 & 0 & 2 \end{pmatrix}$$

Same characteristic polynomial, same eigenvalues 4, 2, 2. But now $\lambda = 2$ forces $x_1 = 0$ and $x_3 = 4x_2$, so every eigenvector is a multiple of $(0,1,4)$: only one direction. Together with $(0,1,0)$ for $\lambda = 4$ that is just two directions, not enough to span 3D space, so there is no eigenbasis. Such a matrix is called defective.

> Note: the lecture phrases this as "eigenvalue 2 which doesn't have an associated eigenvector". More precisely, $\lambda = 2$ does have eigenvectors, but only one direction's worth, while it appears twice in the characteristic polynomial. The missing thing is a second independent direction.

## Summary of the possibilities

- $2 \times 2$: different eigenvalues always give 2 directions. Equal eigenvalues give either 1 or 2 directions.
- $3 \times 3$: three different eigenvalues always give 3 directions. One eigenvalue repeated twice gives 2 or 3 directions. One eigenvalue repeated three times gives anywhere from 1 to 3 directions.

In `week04_code.py` this is checked by counting the dimension of each eigenspace, $n - \text{rank}(A - \lambda I)$: for the first matrix $\lambda = 2$ has dimension 2, for the second only dimension 1.

Good news for PCA: covariance matrices are symmetric, and symmetric matrices always have a full set of orthogonal eigenvectors, so this problem never happens there.
