# The Gaussian Elimination Algorithm

Gaussian elimination is the elimination method formalised into an algorithm you can do by hand or code. The new ingredient: this time keep the constants, because you actually want the solution.

## The augmented matrix

For the video system
$$2a - b + c = 1, \qquad 2a + 2b + 4c = -2, \qquad 4a + b = -1,$$
write the coefficients and add the constants as an extra column on the right, separated by a vertical line:

$$\left[\begin{array}{ccc|c} 2 & -1 & 1 & 1 \\ 2 & 2 & 4 & -2 \\ 4 & 1 & 0 & -1 \end{array}\right]$$

Every row operation is applied to the whole row, constants included.

## Forward phase: row echelon form

Work pivot by pivot down the diagonal. For each pivot: make it 1, then clear everything below it.

- Pivot $2$ in row 1: multiply row 1 by $\tfrac12$ → $[1,\ -0.5,\ 0.5\ |\ 0.5]$.
- Clear below: row 2 minus $2 \times$ row 1 → $[0,\ 3,\ 3\ |\ -3]$; row 3 minus $4 \times$ row 1 → $[0,\ 3,\ -2\ |\ -3]$.
- Pivot $3$ in row 2: multiply by $\tfrac13$ → $[0,\ 1,\ 1\ |\ -1]$.
- Clear below: row 3 minus $3 \times$ row 2 → $[0,\ 0,\ -5\ |\ 0]$.
- Pivot $-5$ in row 3: divide by $-5$ → $[0,\ 0,\ 1\ |\ 0]$.

Now the matrix is in row echelon form: ones on the diagonal, zeros below.

## Back substitution: reduced form

Use each pivot to clear the entries above it, bottom to top:

- Row 2 minus row 3 → $[0,\ 1,\ 0\ |\ -1]$.
- Row 1 minus $0.5 \times$ row 3 → $[1,\ -0.5,\ 0\ |\ 0.5]$.
- Row 1 plus $0.5 \times$ row 2 → $[1,\ 0,\ 0\ |\ 0]$.

The left side is now the identity matrix, so the constants column is the solution: $a = 0$, $b = -1$, $c = 0$.

The chart below shows the three stages: augmented matrix, row echelon form, and the reduced form where you read the answer off.

![](../Charts/chart-gaussian-stages.png)

## The singular case

If during reduction you get a row that is all zeros on the coefficient side, the matrix is singular and there is no unique solution. Look at the constant in that row:

- Constant also 0: the row says $0a + 0b + 0c = 0$, always true → infinitely many solutions.
- Constant non-zero (the video shows a row ending in $4$): the row says $0 = 4$, never true → no solutions.

(The video briefly says a zero row means "there is no solution" and then corrects itself with the two cases above — the two-case version is the right one. Also, back substitution is the step that takes you from row echelon form to reduced form; it is not a separate step after reaching RREF.)

## Recap

1. Build the augmented matrix $[A \mid b]$.
2. Forward elimination to row echelon form (pivot to 1, clear below, repeat).
3. Back substitution to reduced row echelon form (clear above each pivot).
4. Read the solution from the constants column. A zero coefficient row means singular: constant 0 → infinitely many solutions, constant non-zero → none.

`week02_code.py` implements exactly this in `gaussian_elimination` and returns `unique` with $[0, -1, 0]$ for this system, matching `np.linalg.solve`. The week ends with a graded quiz and a programming assignment implementing Gaussian elimination in NumPy.
