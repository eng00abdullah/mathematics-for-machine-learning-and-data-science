# PCA - Mathematical Formulation

The full recipe, for data with $n$ observations and (in the lecture example) 5 features, reducing from 5 dimensions to 2. It works the same for any numbers.

1. Build the data matrix $X$: $n$ rows (observations), 5 columns (features $x_1, \dots, x_5$).
2. Centre it: subtract each column's mean, giving $X - \mu$.
3. Covariance matrix: $C = \frac{1}{n-1}(X-\mu)^T (X-\mu)$, a $5 \times 5$ symmetric matrix.
4. Find the eigenvalues and eigenvectors of $C$ and sort them by eigenvalue, largest first.
5. Build the projection matrix $V$ from the top 2 eigenvectors, each divided by its norm so it has unit length. $V$ is $5 \times 2$.
6. Project: $X_{PCA} = (X - \mu) V$, an $n \times 2$ dataset. Same rows, 2 columns instead of 5.

> Note: the lecture says "sort them from smallest to largest" and then keep "the first and second" pairs. That would keep the two smallest-variance directions, the exact opposite of PCA. Sort largest to smallest and keep the top pairs, as in step 4 above. It also repeats "scaled by its norm" where divided by its norm is meant.

How many components to keep is your choice. A common guide is the explained variance ratio, $\lambda_i / \sum_j \lambda_j$: keep enough components to reach, say, 90% or 95% of the total variance.

This chart shows the explained variance for the lecture covariance matrix $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$, where PC1 alone keeps 91.7%.

![](../Charts/chart-explained-variance.png)

One practical point the lecture does not cover: PCA is sensitive to the scale of the features. If one feature is measured in thousands and another in fractions, the big one dominates the covariance. In real work you usually standardise features (subtract mean, divide by standard deviation) before PCA, unless the original scales are meaningful.
