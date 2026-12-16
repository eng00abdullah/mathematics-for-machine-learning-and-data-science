# 13 - The Determinant

The fastest singularity test: the **determinant**. It is a formula that returns 0 exactly when the matrix is singular, and a non-zero number when it is non-singular.

## Where $ad - bc$ comes from

Take a $2 \times 2$ matrix

$$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$

It is singular when one row is a multiple of the other: some $k$ with $ak = c$ and $bk = d$. That means $\frac{c}{a} = \frac{d}{b} = k$, which rearranges to $ad = bc$, i.e.

$$\det(A) = ad - bc = 0$$

So define the determinant as $\det(A) = ad - bc$: product of the main diagonal minus product of the anti-diagonal. By construction it is zero exactly for singular matrices.

> Small correction: the step $\frac{c}{a} = \frac{d}{b}$ quietly assumes $a$ and $b$ are non-zero. The conclusion still holds in every case — $ad - bc = 0$ is the right test even when entries are zero (e.g. a zero row gives determinant 0, and a zero row is certainly dependent). Just don't divide by entries that might be zero when you do this by hand.

Examples from the ongoing story:

$$\det\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} = 1 \cdot 2 - 1 \cdot 1 = 1 \ne 0 \quad \text{(non-singular)}$$

$$\det\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix} = 1 \cdot 2 - 2 \cdot 1 = 0 \quad \text{(singular)}$$

Non-singular determinants do not have to be 1 — just non-zero.

Geometrically, $|\det|$ is the area of the parallelogram spanned by the two rows. The chart below shows the two matrices above: area 1 for the non-singular one, and a collapsed parallelogram of area 0 for the singular one, whose rows lie on the same line.

![](../Charts/chart-determinant-area.png)

## Quiz

$$\det\begin{pmatrix} 5 & 1 \\ -1 & 3 \end{pmatrix} = 5 \cdot 3 - 1 \cdot (-1) = 15 + 1 = 16 \ne 0 \quad \text{(non-singular)}$$

$$\det\begin{pmatrix} 2 & -1 \\ -6 & 3 \end{pmatrix} = 2 \cdot 3 - (-1)(-6) = 6 - 6 = 0 \quad \text{(singular)}$$

Watch the signs: subtracting a product of two negatives is where mistakes happen.

## The $3 \times 3$ determinant (Sarrus rule)

Same idea with more diagonals. Add the products of the three diagonals running down-right (wrapping around the matrix when a diagonal runs off the edge), and subtract the products of the three diagonals running down-left.

For the fruit matrix:

$$\det\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}
= \underbrace{1 \cdot 2 \cdot 2}_{4} + \underbrace{1 \cdot 1 \cdot 1}_{1} + \underbrace{1 \cdot 1 \cdot 1}_{1}
- \underbrace{1 \cdot 2 \cdot 1}_{2} - \underbrace{1 \cdot 1 \cdot 1}_{1} - \underbrace{1 \cdot 1 \cdot 2}_{2}
= 4 + 1 + 1 - 2 - 1 - 2 = 1$$

Non-zero, so non-singular — matching everything we know about this system.

> Important correction: the wrap-around diagonal trick (Sarrus rule) works **only for $3 \times 3$** matrices. It does not generalize to $4 \times 4$ and bigger, even though the lecture makes it sound like "the same thing with more diagonals". For larger matrices, use row operations (coming later) or `np.linalg.det`.

The quiz reuses the four matrices from the dependence quiz: determinants $0$, $0$, $6$, $0$ — singular, singular, non-singular, singular, exactly matching the dependence answers.

## Shortcut: triangular matrices

The matrix with determinant 6 was upper triangular (everything below the main diagonal is zero), with diagonal $1, 2, 3$. Every Sarrus term except the main diagonal product contains a below-diagonal zero, so

$$\det = 1 \cdot 2 \cdot 3 = 6$$

In general, for a triangular matrix the determinant is just the product of the diagonal entries. And it can still be singular: if one diagonal entry is 0, e.g. diagonal $1, 2, 0$, the determinant is $1 \cdot 2 \cdot 0 = 0$.

## End of week

Two ungraded NumPy labs follow (NumPy basics/arrays, then representing and plotting systems of equations), then the graded quiz on the whole week. `week01_code.py` in this folder covers the same ground: solving systems, determinants, singularity and dependence checks.
