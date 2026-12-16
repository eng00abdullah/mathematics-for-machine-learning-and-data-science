# 24 - Covariance Matrix

With several variables, collect all variances and pairwise covariances into one matrix. For variables $X_1, \ldots, X_n$ the **covariance matrix** $\Sigma$ has

$$\Sigma_{ij} = \mathrm{Cov}(X_i, X_j)$$

Variances on the diagonal ($\mathrm{Cov}(X_i, X_i) = \mathrm{Var}(X_i)$), covariances off the diagonal. It is always symmetric, since $\mathrm{Cov}(X_i, X_j) = \mathrm{Cov}(X_j, X_i)$. Five variables give a $5 \times 5$ matrix with $\binom{5}{2} = 10$ distinct covariance pairs.

Examples rebuilt from the numbers of the previous videos (the matrices themselves are screen-only in the lecture):

Age and height:
$$\Sigma = \begin{pmatrix} 9.17 & 17 \\ 17 & 39.56 \end{pmatrix}$$

Game 1 (both win/lose together) and game 2 (opposite), from video 23:
$$\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} \qquad \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$$

Waiting time and rating:
$$\Sigma = \begin{pmatrix} 8.526 & -7.878 \\ -7.878 & 10.163 \end{pmatrix}$$

How to read one: the diagonal tells you each variable's own spread; the off-diagonal sign tells you the direction of each pair's relationship, and its size relative to the diagonal entries tells you the strength (that ratio is correlation, next video). A diagonal covariance matrix means all pairs are uncorrelated — for Gaussian variables, that also means independent.

The covariance matrix is one of the central objects in ML: it defines the multivariate Gaussian (video 26), it is what PCA diagonalizes, and its inverse shows up in Mahalanobis distance and Gaussian naive Bayes variants. The linear algebra course already met it in the PCA week; here it gets its probability meaning.
