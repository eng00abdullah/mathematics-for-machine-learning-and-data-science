# Cheat Sheet - Week 04

Determinants, eigenvectors, and PCA in one page.

## Singularity, rank, determinant

- Image of a transformation = the part of the space it covers. Non-singular means the image is the whole space.
- Rank = dimension of the image. Plane to plane: rank 2. Plane to line: rank 1. Plane to point: rank 0.
- Determinant = signed area of the image of the unit square (volume in 3D). $|\det A|$ is the area scaling factor; the sign is orientation (negative = flipped).
- $\det A = 0$ exactly when $A$ is singular.
- $\det(AB) = \det(A)\det(B)$. One singular factor makes the whole product singular.
- $\det(A^{-1}) = 1/\det(A)$, and $\det(I) = 1$.
- For $2 \times 2$: $\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$.

## Basis and span

- Span = all linear combinations of the vectors. One vector: a line. Two non-parallel vectors: the plane.
- Linearly independent = no vector is a combination of the others. More vectors than the dimension always means dependent.
- Basis = spans the space and linearly independent (a minimal spanning set). Number of basis vectors = dimension.

## Eigenvalues and eigenvectors

- $Av = \lambda v$ with $v \ne 0$. Direction preserved, stretch factor $\lambda$. Any multiple of $v$ works too.
- Find eigenvalues from $\det(A - \lambda I) = 0$ (characteristic polynomial), then solve $Av = \lambda v$ for each.
- Only square matrices have eigenvalues. Real eigenvalues are not guaranteed in general (rotation), but symmetric matrices always have real eigenvalues and orthogonal eigenvectors.
- Repeated eigenvalue may give fewer independent directions than its multiplicity (defective matrix, no eigenbasis). Different eigenvalues always give independent directions.
- Eigenbasis: basis of eigenvectors; in that basis $A$ is just separate stretches. Written as a matrix with one eigenvector per column.

## Projection

- Project data $A$ onto unit directions in the columns of $V$: $A_p = AV$. Divide each direction by its norm first.
- Projected coordinate of a point on unit direction $u$ is the dot product with $u$.

## Variance, covariance, covariance matrix

- Mean $\mu_x = \frac{1}{n}\sum x_i$. Centre data by subtracting column means.
- Variance: $\text{var}(x) = \frac{1}{n-1}\sum (x_i - \mu_x)^2$ (spread, squared units).
- Covariance: $\text{cov}(x,y) = \frac{1}{n-1}\sum (x_i - \mu_x)(y_i - \mu_y)$. Positive = trend up together, negative = opposite, near zero = no linear trend.
- $|\text{cov}(x,y)| \le \sqrt{\text{var}(x)\,\text{var}(y)}$.
- Covariance matrix: variances on the diagonal, covariances off it, symmetric.
  $$C = \frac{1}{n-1}(X-\mu)^T (X-\mu)$$

## PCA

1. Centre the data: $X_c = X - \mu$.
2. Covariance matrix $C = \frac{1}{n-1} X_c^T X_c$.
3. Eigen-decompose $C$, sort eigenvalues largest to smallest.
4. Keep the top $k$ eigenvectors as unit columns of $V$.
5. Project: $X_{PCA} = X_c V$ (same rows, $k$ columns).

- Eigenvalue $\lambda_i$ = variance along component $i$. Explained variance ratio $= \lambda_i / \sum_j \lambda_j$.
- Variance of data projected on unit $u$ is $u^T C u$, maximised by the top eigenvector.
- Standardise features first if their scales differ a lot.

## Discrete dynamical systems

- $x_{k+1} = P x_k$. Markov matrix: entries non-negative, columns sum to 1.
- Equilibrium satisfies $Px = x$: eigenvector with eigenvalue 1.
- Convergence to one equilibrium from any start needs a regular chain (some power of $P$ all positive); other eigenvalues then have $|\lambda| < 1$ and die out.

## Lecture numbers to remember

- $\begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$: det 5, inverse det 0.2.
- $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$: $\lambda = 2$, $v = (1,0)$; $\lambda = 3$, $v = (1,1)$.
- $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$: $\lambda = 11$, $v = (2,1)$; $\lambda = 1$, $v = (-1,2)$. As a covariance matrix, PC1 keeps $11/12 \approx 91.7\%$ of variance.
- Weather Markov chain equilibrium: $(2/3,\ 2/9,\ 1/9)$.
