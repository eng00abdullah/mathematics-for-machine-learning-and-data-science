# Cheat Sheet - Week 01: Systems of Linear Equations

## Core idea

A system of linear equations is a set of statements. How much information they carry decides everything:

| Type | Meaning | Solutions (square system) | Lines picture |
|---|---|---|---|
| Complete / **non-singular** | as many pieces of information as equations | exactly one | lines cross at one point |
| Redundant / **singular** | an equation repeats information already given | infinitely many | same line twice (coincident) |
| Contradictory / **singular** | equations fight each other | none | parallel lines, never meet |

## Linear equation

$$c_1 x_1 + c_2 x_2 + \dots + c_n x_n = d$$

Variables only multiplied by scalars, terms added/subtracted, one constant allowed. Squares, trig, powers of variables, products of variables ($ab$), divisions by variables, logs → non-linear.

## Geometry

- 2 variables → line. Slope/intercept form: rewrite as $b = ma + k$.
- 3 variables → plane. Constant $= 0$ → plane passes through the origin.
- Solutions = points lying on all lines/planes at once.

## Singularity test (the constants do not matter)

Zero out the constants to classify: every line/plane then passes through the origin, and singular systems collapse to coincident lines/planes. But careful: constants still decide *which* singular case you are in (infinitely many solutions vs none) and what the actual solution is.

## Matrix of a system

Coefficients only, rows = equations, columns = variables:

$$a + b = 10,\ a + 2b = 12 \quad\longrightarrow\quad \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

## Linear dependence

Rows are **linearly dependent** if one row is a linear combination of the others (scaled copies added together) — multiples are just the simplest case; watch for sums and averages too.

$$\text{dependent rows} \iff \text{singular} \qquad \text{independent rows} \iff \text{non-singular}$$

Same for columns. In NumPy: dependent iff `np.linalg.matrix_rank(A) < number of rows`.

## Determinant

$2 \times 2$:

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

(main diagonal product minus anti-diagonal product; mind the signs.)

$3 \times 3$ (Sarrus rule — **only** works for $3 \times 3$): add the three down-right diagonal products (wrapping around), subtract the three down-left ones.

Triangular matrix: determinant = product of the diagonal entries.

$$\det = 0 \iff \text{singular} \qquad \det \ne 0 \iff \text{non-singular}$$

$|\det|$ is also the area (2D) / volume (3D) spanned by the rows; singular means that area collapses to 0.

## Regression connection

$y = w_1 x_1 + \dots + w_n x_n + b$ per data row; $x$'s and $y$ known, weights and bias unknown and shared across rows. In matrix form: $X\mathbf{w} + b = \mathbf{y}$.

## NumPy

```python
import numpy as np

A = np.array([[1, 1], [1, 2]], dtype=float)
y = np.array([10, 12], dtype=float)

np.linalg.solve(A, y)        # array([8., 2.]) - unique solution
np.linalg.det(A)             # 1.0 - non-zero, non-singular
np.linalg.matrix_rank(A)     # 2 - full rank, independent rows
# np.linalg.solve on a singular matrix raises LinAlgError: Singular matrix
```

## Numbers to remember from the lectures

- $a + b = 10$, $a + 2b = 12$ → $a = 8$, $b = 2$, det $= 1$.
- Fruit $3 \times 3$ system → $(a, b, c) = (3, 5, 2)$, det $= 1$.
- Scores system → $(a, c, p) = (4, 4, 2)$, det $= 8$.
- $\det\begin{pmatrix} 5 & 1 \\ -1 & 3 \end{pmatrix} = 16$; $\det\begin{pmatrix} 2 & -1 \\ -6 & 3 \end{pmatrix} = 0$.
