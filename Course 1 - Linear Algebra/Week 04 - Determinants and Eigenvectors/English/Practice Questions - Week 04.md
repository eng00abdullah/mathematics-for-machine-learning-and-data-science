# Practice Questions - Week 04

Try each one before opening the answer.

**Q1.** A transformation sends the whole plane onto a line. What is its rank, and is it singular?

<details>
<summary>Answer</summary>

Rank 1, because the image is a line, which has dimension 1. It is singular: the image is not the whole plane, and its determinant is 0.
</details>

**Q2.** For $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$, what is the area of the image of a region that originally has area 4?

<details>
<summary>Answer</summary>

$\det A = 5$, so all areas are multiplied by 5. The image has area $4 \cdot 5 = 20$.
</details>

**Q3.** What is $\det \begin{pmatrix} 1 & 3 \\ 2 & 1 \end{pmatrix}$, and what does the sign mean?

<details>
<summary>Answer</summary>

$1 \cdot 1 - 3 \cdot 2 = -5$. Areas scale by 5, and the negative sign means the orientation is flipped (the second column vector is clockwise from the first). The matrix is still non-singular since the determinant is not zero.
</details>

**Q4.** If $\det A = 5$ and $\det B = 3$, find $\det(AB)$ and $\det(A^{-1})$.

<details>
<summary>Answer</summary>

$\det(AB) = 5 \cdot 3 = 15$. $\det(A^{-1}) = 1/5 = 0.2$.
</details>

**Q5.** $A$ is non-singular and $B$ is singular. Can $AB$ or $BA$ be non-singular?

<details>
<summary>Answer</summary>

No. $\det(AB) = \det(A)\det(B) = \det(A) \cdot 0 = 0$, and the same for $BA$. One collapsing step cannot be undone.
</details>

**Q6.** Do the vectors $(1,1)$ and $(2,2)$ form a basis of the plane? What do they span? Are they a basis of what they span?

<details>
<summary>Answer</summary>

No basis of the plane: they are parallel, so they span only the line $y = x$. They are not a basis of that line either, because either one alone already spans it; a basis must be minimal (linearly independent).
</details>

**Q7.** With $v_1 = (-1,1)$, $v_2 = (2,1)$, $v_3 = (-5,3)$, show the set is linearly dependent.

<details>
<summary>Answer</summary>

Solve $v_3 = \alpha v_1 + \beta v_2$: $-\alpha + 2\beta = -5$ and $\alpha + \beta = 3$, giving $\beta = -2/3$ and $\alpha = 11/3$. Since $v_3$ is a combination of the others, the set is dependent. This always happens with 3 vectors in the plane.
</details>

**Q8.** For $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$, check whether $(1,1)$ and $(-1,2)$ are eigenvectors.

<details>
<summary>Answer</summary>

$A(1,1) = (3,3) = 3(1,1)$, so yes, eigenvalue 3. $A(-1,2) = (0,6)$, not a multiple of $(-1,2)$, so no.
</details>

**Q9.** Find the eigenvalues of $\begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$ using the characteristic polynomial.

<details>
<summary>Answer</summary>

$\det \begin{pmatrix} 9-\lambda & 4 \\ 4 & 3-\lambda \end{pmatrix} = \lambda^2 - 12\lambda + 11 = (\lambda-11)(\lambda-1)$, so $\lambda = 11$ and $\lambda = 1$ (eigenvectors $(2,1)$ and $(-1,2)$).
</details>

**Q10.** A $3 \times 3$ matrix has eigenvalues 4, 2, 2 but only one eigenvector direction for $\lambda = 2$. Does it have an eigenbasis? What is such a matrix called?

<details>
<summary>Answer</summary>

No. It has only 2 independent eigenvector directions in total, not enough to span 3D space. It is called defective. (This cannot happen for symmetric matrices.)
</details>

**Q11.** Project the point $(1.2, 1.6)$ onto the line $y = x$. Give its coordinate along the line.

<details>
<summary>Answer</summary>

Unit direction $u = (1,1)/\sqrt{2}$. Coordinate $= (1.2 + 1.6)/\sqrt{2} = 2.8/\sqrt{2} \approx 1.9799$.
</details>

**Q12.** A dataset has $\text{var}(x) = 3$ and $\text{var}(y) = 1$. A classmate says $\text{cov}(x,y) = 2$. Is that possible?

<details>
<summary>Answer</summary>

No. $|\text{cov}(x,y)| \le \sqrt{\text{var}(x)\,\text{var}(y)} = \sqrt{3} \approx 1.73$, so a covariance of 2 is impossible with those variances.
</details>

**Q13.** A covariance matrix has eigenvalues 11 and 1. If you run PCA and keep only PC1, what fraction of the total variance do you keep? Which eigenvector do you project onto if $C = \begin{pmatrix} 9 & 4 \\ 4 & 3 \end{pmatrix}$?

<details>
<summary>Answer</summary>

$11/(11+1) = 11/12 \approx 91.7\%$. Project onto the eigenvector for $\lambda = 11$, which is the direction $(2,1)$ (normalised to unit length).
</details>

**Q14.** For the weather Markov matrix $P = \begin{pmatrix} 0.80 & 0.45 & 0.30 \\ 0.15 & 0.35 & 0.40 \\ 0.05 & 0.20 & 0.30 \end{pmatrix}$, today is cloudy. What are tomorrow's probabilities, and what is the long-run equilibrium?

<details>
<summary>Answer</summary>

Tomorrow is the second column: sunny 0.45, cloudy 0.35, rainy 0.20. The equilibrium is the eigenvector with eigenvalue 1: $(2/3,\ 2/9,\ 1/9) \approx (0.667,\ 0.222,\ 0.111)$.
</details>
