# 11 - Singular vs Non-Singular Matrices

Since the constants do not decide singularity, forget them and keep only the coefficients. Put the coefficients in a box — an array, a **matrix** — and that is the matrix of the system.

For system 1, $a + b = 0$ and $a + 2b = 0$ (writing $a$ as $1a$):

$$A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

Each row is one equation; each column holds the coefficients of one variable (first column for $a$, second for $b$). For the singular system, $a + b = 0$ and $2a + 2b = 0$:

$$S = \begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$$

A matrix is just an array of numbers in a rectangle — $2 \times 2$ here, larger later. And matrices inherit the terminology: a matrix is **non-singular** if its system has a unique solution, **singular** if it does not. So $A$ above is non-singular and $S$ is singular. There are faster tests than solving the system, coming in the next videos.

## The $3 \times 3$ systems again

The four $3 \times 3$ systems from lecture 08: the first is complete/non-singular, the other three are singular (redundant, contradictory, redundant). Zero the constants and look at the solutions:

1. **Fruit system** $a + b + c = 0$, $a + 2b + c = 0$, $a + b + 2c = 0$: non-singular, so the unique solution is the one we already know, $(0, 0, 0)$.
2. **Systems 2 and 3 become the same system** once constants are zeroed: $a + b + c = 0$, $a + b + 2c = 0$, $a + b + 3c = 0$. Comparing equations 1 and 2, the extra $c$ changes nothing, so $c = 0$; then $a + b = 0$, i.e. $a = -b$. Solutions: all points $(-b, b, 0)$. Redundant, singular.
3. **System 4**: $a + b + c = 0$, $2a + 2b + 2c = 0$, $3a + 3b + 3c = 0$. Solutions are all points with $a + b + c = 0$ — pick $a$ and $b$ freely, then $c = -a - b$. Redundant, singular.

Their coefficient matrices (rows = equations, columns = coefficients of $a$, $b$, $c$):

$$\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}
\qquad
\begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 2 \\ 1 & 1 & 3 \end{pmatrix}
\qquad
\begin{pmatrix} 1 & 1 & 1 \\ 2 & 2 & 2 \\ 3 & 3 & 3 \end{pmatrix}$$

Non-singular, singular, singular respectively — same verdict as their systems. `week01_code.py` checks these: determinants $1$, $0$, $0$ and ranks $3$, $2$, $1$.
