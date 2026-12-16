# Practice Questions - Week 01

Try each one before opening the answer.

**Q1.** Classify each system of sentences (complete / redundant / contradictory, and singular or non-singular): (a) "The dog is black." "The cat is orange." (b) "The dog is black." "The dog is black." (c) "The dog is black." "The dog is white."

<details>
<summary>Answer</summary>

(a) Complete, non-singular — 2 sentences, 2 pieces of information. (b) Redundant, singular — same information twice. (c) Contradictory, singular — one dog, one color.
</details>

**Q2.** Solve: $a + b = 7$, $a + 3b = 13$.

<details>
<summary>Answer</summary>

Subtracting: $2b = 6$, so $b = 3$ and $a = 4$. Unique solution, non-singular.
</details>

**Q3.** How many solutions? (a) $a + b = 7$, $3a + 3b = 21$. (b) $a + b = 7$, $3a + 3b = 25$.

<details>
<summary>Answer</summary>

(a) Infinitely many — the second equation is 3 times the first (redundant, singular); any pair with $a + b = 7$ works. (b) None — $a + b = 7$ forces $3a + 3b = 21 \ne 25$ (contradictory, singular).
</details>

**Q4.** Which of these are linear equations? (a) $2a - 5b = 1$ (b) $a^2 + b = 3$ (c) $ab = 4$ (d) $3.4a - 48.99b + 2c = 122.5$ (e) $\sin(a) + b = 0$

<details>
<summary>Answer</summary>

Linear: (a) and (d). Non-linear: (b) square, (c) product of variables, (e) trig function.
</details>

**Q5.** For the line $2a + 4b = 8$, find the slope and the $b$-intercept, and two points on it.

<details>
<summary>Answer</summary>

$b = -\tfrac{1}{2}a + 2$, so slope $-\tfrac{1}{2}$, intercept $2$. Points: $(0, 2)$ and $(4, 0)$ (any pair satisfying the equation works).
</details>

**Q6.** Solve $3a + 2b = 8$, $2a - b = 3$ and state whether the system is singular. Describe the picture.

<details>
<summary>Answer</summary>

$a = 2$, $b = 1$. Unique solution, so non-singular; the two lines cross at the single point $(2, 1)$. Determinant $3 \cdot (-1) - 2 \cdot 2 = -7 \ne 0$.
</details>

**Q7.** A system has equations $a + b = 10$ and $2a + 2b = 24$. Zero the constants and classify the result. What does this tell you, and what does it not tell you?

<details>
<summary>Answer</summary>

Zeroed: $a + b = 0$, $2a + 2b = 0$ — the same line twice, singular. It tells you the original system is singular (constants do not affect singularity). It does not tell you the number of solutions of the original: that is decided by the constants, and here the original is contradictory with no solution, while the zeroed version has infinitely many.
</details>

**Q8.** Write the coefficient matrix of $a + c - p = 6$, $a - c + 2p = 4$, $4a - 2c + p = 10$ (variables in order $a$, $c$, $p$).

<details>
<summary>Answer</summary>

$\begin{pmatrix} 1 & 1 & -1 \\ 1 & -1 & 2 \\ 4 & -2 & 1 \end{pmatrix}$ — rows are equations, columns are the coefficients of $a$, $c$, $p$. Note the $-1$ for $-p$ in the first row; missing variables get coefficient 0, variables with a minus sign keep it.
</details>

**Q9.** Are the rows of $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & 0 \end{pmatrix}$ linearly dependent? Is the matrix singular?

<details>
<summary>Answer</summary>

Yes and yes: row 3 = row 1 + row 2, so the rows are dependent and the matrix is singular (determinant 0, rank 2).
</details>

**Q10.** No row of $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 2 \\ 1 & 1 & 3 \end{pmatrix}$ is a multiple of another. Singular or not? Why?

<details>
<summary>Answer</summary>

Singular. Dependence is about combinations, not only multiples: row 2 is the average of rows 1 and 3, $\frac{(1,1,1) + (1,1,3)}{2} = (1,1,2)$. Determinant 0, rank 2.
</details>

**Q11.** Compute the determinants and classify: (a) $\begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$ (b) $\begin{pmatrix} 5 & 1 \\ -1 & 3 \end{pmatrix}$

<details>
<summary>Answer</summary>

(a) $4 \cdot 1 - 2 \cdot 2 = 0$ — singular (row 1 is twice row 2). (b) $5 \cdot 3 - 1 \cdot (-1) = 16$ — non-singular.
</details>

**Q12.** Compute $\det\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ with the Sarrus rule.

<details>
<summary>Answer</summary>

Down-right: $1 \cdot 2 \cdot 2 + 1 \cdot 1 \cdot 1 + 1 \cdot 1 \cdot 1 = 4 + 1 + 1 = 6$. Down-left: $1 \cdot 2 \cdot 1 + 1 \cdot 1 \cdot 1 + 1 \cdot 1 \cdot 2 = 2 + 1 + 2 = 5$. Determinant $= 6 - 5 = 1 \ne 0$, non-singular.
</details>

**Q13.** A triangular matrix has diagonal entries $2, -1, 4$. What is its determinant, and is it singular? What if the last entry were $0$ instead of $4$?

<details>
<summary>Answer</summary>

Determinant $= 2 \cdot (-1) \cdot 4 = -8 \ne 0$, non-singular. With a $0$ on the diagonal the determinant is $0$ and the matrix is singular.
</details>

**Q14.** In the wind-turbine regression $y = w_1 x_1 + w_2 x_2 + b$ fitted on many data rows: which quantities change from row to row, which stay the same, and what are the unknowns? Then solve the scores system $a + c - p = 6$, $a - c + 2p = 4$, $4a - 2c + p = 10$.

<details>
<summary>Answer</summary>

The features $x_1, x_2$ and target $y$ change per row; the weights $w_1, w_2$ and bias $b$ are the same in every row, and they are the unknowns. Scores: $a = 4$, $c = 4$, $p = 2$ (check: $4 + 4 - 2 = 6$, $4 - 4 + 4 = 4$, $16 - 8 + 2 = 10$). Determinant of the coefficient matrix is $8 \ne 0$, so this unique solution is the only one.
</details>
