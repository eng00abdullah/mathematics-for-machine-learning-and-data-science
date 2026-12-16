# 12 - Linear Dependence and Independence

How to tell if a matrix is singular without solving the system? Look for relations between the rows. This is **linear dependence**.

## The $2 \times 2$ case

In the singular system $a + b = 0$, $2a + 2b = 0$, the second equation is twice the first — same information. In the matrix

$$\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$$

the second row is a multiple of the first: multiply every entry of row 1 by 2 and you get row 2. Row 2 can be obtained from row 1, so it depends on it. (Equally, row 1 is half of row 2.) The rows are **linearly dependent**, and the matrix is singular.

In the non-singular matrix

$$\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

no constant turns one row into the other. Each equation says something different. The rows are **linearly independent**, and the matrix is non-singular.

The chart below draws the rows as arrows: dependent rows lie on the same line through the origin, independent rows point in genuinely different directions.

![](../Charts/chart-linear-dependence.png)

The same definitions apply to columns, and both determine singularity.

## Bigger matrices: combinations, not just multiples

With more rows, a row can depend on several others at once. A **linear combination** of rows means scaling each row by some number and adding them up.

**Example 1.** System $a = 1$, $b = 2$, $a + b = 3$ (note $c$ never appears). The third equation is the sum of the first two: $(a + 0b + 0c) + (0a + b + 0c) = a + b + 0c$. Same for the matrix:

$$\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & 0 \end{pmatrix}
\qquad \text{row 3} = \text{row 1} + \text{row 2}$$

Rows linearly dependent → singular.

**Example 2.** The matrix with rows $(1,1,1)$, $(2,2,2)$, $(3,3,3)$. Many relations: row 1 + row 2 = row 3, row 2 = 2 × row 1, row 3 = 3 × row 1. Highly dependent → singular.

**Example 3 (subtler).** The matrix with rows $(1,1,1)$, $(1,1,2)$, $(1,1,3)$. No row is a multiple of another, but row 2 is the average of rows 1 and 3:

$$\frac{\text{row 1} + \text{row 3}}{2} = \frac{(2, 2, 4)}{2} = (1, 1, 2) = \text{row 2}$$

So the rows are still linearly dependent → singular. Dependence is about combinations, not only multiples — that is the trap to watch for.

**Contrast.** The fruit matrix with rows $(1,1,1)$, $(1,2,1)$, $(1,1,2)$ has no relations at all: no row is a linear combination of the other two. Rows independent → non-singular. Verifying "no relation exists" by eye is hard; methods for that come soon (the determinant next video, row operations later).

## Quiz answers

The transcript gives the relations found, not the matrices themselves:

1. $3 \times \text{row 1} + 2 \times \text{row 2} = \text{row 3}$ → dependent, singular.
2. $\text{row 1} - \text{row 2} = \text{row 3}$ → dependent, singular.
3. No relations (e.g. the leftmost 1 in row 1 cannot be built from rows 2 and 3) → independent, non-singular.
4. $2 \times \text{row 1} = \text{row 3}$ → dependent, singular.

Rule of thumb for a square matrix: rows linearly dependent $\iff$ singular; rows linearly independent $\iff$ non-singular. In code, `np.linalg.matrix_rank` counts the independent rows — if the rank is less than the number of rows, they are dependent. `week01_code.py` runs this check on every matrix in this note.
