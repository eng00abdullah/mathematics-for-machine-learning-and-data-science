# Eigenvalues and Eigenvectors

An eigenvector of a matrix $A$ is a non-zero vector $v$ whose direction does not change under the transformation. It only gets stretched (or shrunk, or flipped) by a constant $\lambda$, the eigenvalue:

$$A v = \lambda v$$

With $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$:

- $A(1,0) = (2,0) = 2(1,0)$, so $(1,0)$ is an eigenvector with $\lambda = 2$.
- $A(1,1) = (3,3) = 3(1,1)$, so $(1,1)$ is an eigenvector with $\lambda = 3$.
- $A(-1,2) = (0,6)$, which is not a multiple of $(-1,2)$, so $(-1,2)$ is not an eigenvector.

Eigenvalues and eigenvectors come in pairs: each eigenvector has its own eigenvalue. Any multiple of an eigenvector is also an eigenvector with the same eigenvalue, since only the direction matters.

This chart shows the two eigenvectors staying on their own lines while $(-1,2)$ changes direction.

![](../Charts/chart-eigenvector-stretch.png)

## Why they are useful

On the left of $Av = \lambda v$ there is a matrix multiplication; on the right just a scalar multiplication, which is much less work, especially for big matrices. And if the eigenvectors form a basis (the eigenbasis), you can use the shortcut for any vector by writing it as a combination of eigenvectors first. Example from the lecture: $(-1,2) = -3(1,0) + 2(1,1)$, so

$$A(-1,2) = -3 \cdot 2 (1,0) + 2 \cdot 3 (1,1) = (0,6)$$

with only scalar multiplications. The honest catch, which the lecture admits: finding the coordinates of a vector in the eigenbasis is itself work (it needs the inverse of the eigenbasis matrix). So eigenvectors do not remove the work, they let you choose when to do it. In machine learning it is often worth computing them once up front.

> Note: two small slips in the lecture. A $2 \times 2$ matrix times a vector takes 4 multiplications, not 8. And near the end it says "even though the red vector is an eigenvector" where it means "is not an eigenvector" — $(-1,2)$ is the non-eigenvector example.

Takeaways: eigenvectors are the directions where the transformation is a pure stretch, eigenvalues say how much, and together they can form an eigenbasis (often written as a matrix with one eigenvector per column) from whose point of view $A$ is just a collection of stretches.
