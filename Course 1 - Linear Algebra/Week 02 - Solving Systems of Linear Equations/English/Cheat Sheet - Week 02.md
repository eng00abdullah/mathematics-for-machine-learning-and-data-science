# Cheat Sheet - Week 02

## Solving by elimination
- Allowed moves: multiply an equation by a constant, add/subtract equations, swap equations. Information is preserved.
- $2 \times 2$: divide by the coefficient of $a$, subtract to eliminate $a$, solve for $b$, substitute back.
- $3 \times 3$: eliminate $a$ from rows 2–3, then $b$ from row 3 (triangular shape), then back-substitute from the bottom.
- Ending $0 = 0$ → redundant, infinitely many solutions (one degree of freedom per missing pivot). Ending $0 = \text{non-zero}$ → contradictory, no solutions.

## Row operations (preserve singularity)
| Operation | Effect on determinant |
|---|---|
| Swap two rows | sign flips |
| Multiply a row by $k \ne 0$ | determinant $\times k$ |
| Add a multiple of one row to another | unchanged |

Zero determinant stays zero, non-zero stays non-zero.

## Rank
- Rank = number of independent equations = pieces of new information.
- Rank = number of pivots in row echelon form (or RREF).
- $\text{rank} + \dim(\text{solution space}) = \text{number of variables}$.
- Square matrix non-singular $\iff$ full rank $\iff$ $\det \ne 0$ $\iff$ REF has only ones on the diagonal.
- In code: `np.linalg.matrix_rank(A)`.

## Row echelon form (REF)
- Zero rows at the bottom. Pivot = leftmost non-zero entry of a row. Each pivot strictly right of the one above (staircase). Zeros below the staircase.
- This course: pivots are made equal to 1 by dividing the row.

## Reduced row echelon form (RREF)
- REF + every entry above a pivot is also 0. Pivots are 1.
- Unique for a given matrix. For a non-singular square matrix, RREF is the identity.

## Gaussian elimination
1. Augmented matrix $[A \mid b]$ — constants ride along with every row operation.
2. Forward: each pivot → 1, clear below it. Result: REF.
3. Back substitution: clear above each pivot, bottom to top. Result: RREF.
4. Read solution from the constants column.
5. Zero coefficient row → singular: constant $0$ → infinitely many solutions; constant $\ne 0$ → no solutions.

## Examples to remember
- $5a + b = 17$, $4a - 3b = 6$ → $a = 3$, $b = 2$; REF $\begin{bmatrix}1&0.2\\0&1\end{bmatrix}$, rank 2.
- $a + b = 10$, $2a + 2b = 20$ → $0 = 0$, infinitely many, rank 1. With $24$ instead of $20$ → $0 = 2$, no solutions.
- $\begin{bmatrix}5&1\\4&3\end{bmatrix}$: $\det = 11$; swap → $-11$; row $\times 10$ → $110$; row + row → $11$.
- Video $3 \times 3$: $2a - b + c = 1$, $2a + 2b + 4c = -2$, $4a + b = -1$ → $a = 0$, $b = -1$, $c = 0$.
