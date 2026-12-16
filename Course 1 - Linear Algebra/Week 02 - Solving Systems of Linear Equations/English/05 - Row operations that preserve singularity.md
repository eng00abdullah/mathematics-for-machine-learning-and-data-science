# Row operations that preserve singularity

The manipulations used on equations become row operations on a matrix. There are three of them, and the key property is that they preserve singularity: a singular matrix stays singular, a non-singular matrix stays non-singular. That is what makes row reduction safe — the reduced matrix tells the truth about the original.

Work with $\begin{bmatrix} 5 & 1 \\ 4 & 3 \end{bmatrix}$, whose determinant is $5 \cdot 3 - 1 \cdot 4 = 11 \ne 0$, so it is non-singular.

## 1. Swap two rows

$$\begin{bmatrix} 4 & 3 \\ 5 & 1 \end{bmatrix}, \qquad \det = 4 \cdot 1 - 3 \cdot 5 = -11.$$

Swapping rows negates the determinant. Zero stays zero, non-zero stays non-zero.

## 2. Multiply a row by a non-zero scalar

Multiply the first row by 10:

$$\begin{bmatrix} 50 & 10 \\ 4 & 3 \end{bmatrix}, \qquad \det = 50 \cdot 3 - 10 \cdot 4 = 110 = 10 \times 11.$$

The determinant gets multiplied by the same scalar, because each diagonal product contains exactly one entry from that row. The scalar must be non-zero — multiplying by 0 would destroy information and could turn a non-singular matrix singular.

## 3. Add a multiple of one row to another row

Add the first row to the second and put the result in the first row ($5+4=9$, $1+3=4$):

$$\begin{bmatrix} 9 & 4 \\ 4 & 3 \end{bmatrix}, \qquad \det = 9 \cdot 3 - 4 \cdot 4 = 11.$$

The determinant does not change at all. (The proof is in the course resources; for $2 \times 2$ you can just expand it and watch the extra terms cancel.)

The chart below collects the four determinants: $11$, $-11$, $110$, $11$. The value changes, but it never crosses between zero and non-zero.

![](../Charts/chart-row-operations-determinant.png)

Summary of effects on the determinant: swap $\Rightarrow$ sign flips; scale a row by $k \ne 0$ $\Rightarrow$ determinant scales by $k$; add a multiple of one row to another $\Rightarrow$ determinant unchanged. In all three cases, singular stays singular and non-singular stays non-singular.
