# Week 4 Introduction

This week keeps looking at matrices as linear transformations, and uses that picture to understand determinants, singularity, eigenvalues and eigenvectors. The end goal is PCA (principal component analysis), a dimensionality reduction method used a lot in machine learning.

The PCA idea in one picture: if your data points in the plane almost lie on one line, you can project them onto that line and describe each point with a single number instead of two, losing very little information. With many columns of data the same idea reduces the number of columns while keeping most of the useful information.

This chart shows that idea on scattered data: PCA finds the direction of greatest spread (PC1) and projecting onto it keeps most of the information.

![](../Charts/chart-pca-principal-axes.png)

The path for the week:

- Lesson 1: characterise a linear transformation. Is it singular or not? What does the determinant mean geometrically (how much areas are stretched or shrunk)? What happens to the determinant when you multiply matrices or take an inverse?
- Lesson 2: basis and span first, then eigenvalues and eigenvectors. An eigenvector is a special direction where multiplying by the matrix is the same as multiplying by a constant, so the transformation is just a stretch along that direction.
- Finally PCA, which combines projections, the covariance matrix, and eigenvectors to find the best lower-dimensional description of a dataset.
