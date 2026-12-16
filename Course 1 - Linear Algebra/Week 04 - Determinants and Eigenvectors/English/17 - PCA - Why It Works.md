# PCA - Why It Works

Why do the covariance matrix's eigenvectors give the best projection directions? Here is the intuition, using the same $C = \begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$.

Think of $C$ as a linear transformation. It sends $(1,0)$ to $(9,4)$ and $(0,1)$ to $(4,3)$. Apply it to every point on the unit circle and the circle becomes an ellipse: each direction is stretched by a different amount. The longest axis of the ellipse is the direction of greatest stretch, and that direction is the eigenvector $(2,1)$ with eigenvalue 11. The shortest axis is $(-1,2)$ with eigenvalue 1.

This chart shows the unit circle, its image ellipse under $C$, and the two eigenvector axes.

![](../Charts/chart-covariance-ellipse.png)

In the eigenbasis, $C$ is just two stretches: by 11 along $(2,1)$ and by 1 along $(-1,2)$. Every other direction is stretched by something in between. Two checks from the lecture: $(0,1)$ goes to $(4,3)$, norm 5, so stretched by 5. And $(1,0)$ goes to $(9,4)$, norm $\sqrt{97} \approx 9.85$, stretched by about 9.85, close to but less than the maximum 11.

> Note: the lecture calls the second of these "vector (0,1) in orange" again, but $(9,4)$ is the image of $(1,0)$. A small naming slip; the numbers are right.

Since $C$ summarises how spread out the data is, its direction of greatest stretch is the direction of greatest variance in the data. That is why projecting onto the top eigenvector preserves the most spread. More precisely, for a unit vector $u$, the variance of the data projected onto $u$ is $u^T C u$, and this is maximised exactly by the top eigenvector, where it equals the largest eigenvalue. The lecture gives the picture; that formula is the one-line version of the proof.
