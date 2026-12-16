# Calculating Eigenvalues and Eigenvectors

## The key idea

If $\lambda$ is an eigenvalue, then $A$ and the pure scaling $\lambda I$ agree on infinitely many vectors (the whole eigenvector line). So their difference sends infinitely many vectors to zero, which means $A - \lambda I$ is singular, which means its determinant is zero:

$$\det(A - \lambda I) = 0$$

That determinant, as a function of $\lambda$, is the characteristic polynomial. Its roots are the eigenvalues.

For $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$:

$$\det \begin{pmatrix} 2-\lambda & 1 \\ 0 & 3-\lambda \end{pmatrix} = (2-\lambda)(3-\lambda) = 0$$

so $\lambda = 2$ or $\lambda = 3$. Then for each eigenvalue solve $Av = \lambda v$: $\lambda = 2$ gives direction $(1,0)$, and $\lambda = 3$ gives $(1,1)$ (or any multiple).

This chart plots the characteristic polynomial and its two roots.

![](../Charts/chart-characteristic-polynomial.png)

## Quiz example

For $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$ the characteristic polynomial is

$$\det \begin{pmatrix} 9-\lambda & 4 \\ 4 & 3-\lambda \end{pmatrix} = \lambda^2 - 12\lambda + 11 = (\lambda - 11)(\lambda - 1)$$

so $\lambda = 11$ with eigenvector $(2,1)$, and $\lambda = 1$ with eigenvector $(-1,2)$. Check: $A(2,1) = (22,11) = 11(2,1)$ and $A(-1,2) = (-1,2) = 1 \cdot (-1,2)$. Remember this matrix, it comes back as the PCA covariance matrix.

> Note: the lecture says the polynomial is $\lambda^2 - 2\lambda + 11$, which does not factor as $(\lambda-11)(\lambda-1)$. The middle coefficient should be $-12$ (it is minus the trace, $9+3$). The eigenvalues 11 and 1 themselves are correct.

## A 3x3 example

For $A = \begin{pmatrix} 2 & 1 & -1 \\ 1 & 0 & -3 \\ -1 & -3 & 0 \end{pmatrix}$, the characteristic polynomial is $-\lambda^3 + 2\lambda^2 + 11\lambda - 12 = 0$, with roots $\lambda = 4, 1, -3$. Solving $Av = \lambda v$ for each:

- $\lambda = 4$: $v = (1,1,-1)$, check $Av = (4,4,-4) = 4v$.
- $\lambda = 1$: $v = (2,-1,1)$, check $Av = (2,-1,1) = 1v$.
- $\lambda = -3$: $v = (0,1,1)$, check $Av = (0,-3,-3) = -3v$.

> Note: the lecture pairs these the other way round, saying $\lambda = 1$ goes with $(0,1,1)$ and $\lambda = -3$ with $(2,-1,1)$. Multiplying it out (as above, and in `week04_code.py`) shows the pairing in this note is the correct one. Its intermediate step "$2x_1 = -x_3$" for $\lambda = 4$ is also off; the solutions satisfy $x_1 = x_2 = -x_3$.

Eigenvalues and eigenvectors only exist for square matrices, because the determinant in $\det(A - \lambda I)$ needs a square matrix, and $Av$ and $\lambda v$ must live in the same space to be compared.

> Note: "for any square matrix you can find eigenvalues" needs a small qualification. Over the real numbers some matrices have none, for example a 90-degree rotation $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ turns every vector, so no real direction is preserved. Its eigenvalues are complex ($\pm i$). Symmetric matrices like covariance matrices always have real eigenvalues, which is why PCA is safe.
