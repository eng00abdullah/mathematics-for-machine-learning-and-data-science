# PCA - Overview

Now the pieces come together. Centre the data, build its covariance matrix, and take the eigenvectors of that matrix. Those eigenvectors are the principal components, and the one with the largest eigenvalue is the direction that preserves the most variance when you project onto it.

Lecture example: suppose the covariance matrix is

$$C = \begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$$

($x$-variance 9, $y$-variance 3, covariance 4, so an upward trend). This is the quiz matrix from the eigenvalues video, so we already know its pairs: $\lambda_1 = 11$ with eigenvector $(2,1)$, and $\lambda_2 = 1$ with eigenvector $(-1,2)$. The two eigenvectors are orthogonal (perpendicular), which is no coincidence: eigenvectors of a symmetric matrix can always be chosen orthogonal, and every covariance matrix is symmetric.

Project onto $(2,1)$, the eigenvector with the largest eigenvalue, and discard the other. Each observation becomes a single number $z$, its position along that direction. Dimension reduced from 2 to 1, with the maximum possible variance kept: $\frac{11}{11+1} = \frac{11}{12} \approx 91.7\%$ of the total variance.

This chart shows principal components on scattered data, PC1 along the greatest spread and PC2 perpendicular to it.

![](../Charts/chart-pca-principal-axes.png)

## Bigger datasets

Same recipe for, say, 9 features: the covariance matrix is $9 \times 9$, find its 9 eigenvalue/eigenvector pairs, sort by eigenvalue from largest to smallest, and keep as many top components as you want. To reduce to 2 features, keep the top 2 eigenvectors as columns of $V$ (each divided by its norm, so unit length) and project with $X_p = X_c V$, where $X_c$ is the centred data.

> Note: two details the lecture glosses over. First, "the eigenvectors of a symmetric matrix are always orthogonal" is exactly true for eigenvectors with different eigenvalues; if an eigenvalue repeats, you can still choose an orthogonal set inside its eigenspace, which is what numerical routines return. Second, project the centred data, not the raw data, otherwise the mean leaks into every component. And the columns of $V$ are eigenvectors divided by their norm, not multiplied by it.

In `week04_code.py` the demo data has eigenvalues about 4.18 and 0.34, so PC1 alone keeps about 92.4% of the variance, and scikit-learn's `PCA` gives the same components and ratios.
