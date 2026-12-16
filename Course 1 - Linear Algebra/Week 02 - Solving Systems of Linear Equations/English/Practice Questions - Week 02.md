# Practice Questions - Week 02

Try each one before opening the answer.

**Q1.** Solve $3a + b = 11$ and $a - b = 1$ by elimination.

<details><summary>Answer</summary>
Add the equations: $4a = 12$, so $a = 3$. Then $3 - b = 1$ gives $b = 2$. Check: $9 + 2 = 11$.
</details>

**Q2.** In the system $5a + b = 17$, $4a - 3b = 6$, after dividing each equation by the coefficient of $a$ and subtracting, what equation do you get for $b$ alone?

<details><summary>Answer</summary>
$a + 0.2b = 3.4$ and $a - 0.75b = 1.5$; subtracting gives $-0.95b = -1.9$, so $b = 2$ (and then $a = 3$).
</details>

**Q3.** Solve $2a + 5b = 46$, $8a + b = 32$.

<details><summary>Answer</summary>
$a = 3$, $b = 8$. Check: $6 + 40 = 46$, $24 + 8 = 32$.
</details>

**Q4.** What happens when you run elimination on $a + b = 10$, $2a + 2b = 20$? Describe all solutions.

<details><summary>Answer</summary>
Both equations become $a + b = 10$; subtracting gives $0 = 0$. Redundant system, infinitely many solutions: $a = x$, $b = 10 - x$ for any $x$. One degree of freedom, solutions form a line.
</details>

**Q5.** Same question for $a + b = 10$, $2a + 2b = 24$.

<details><summary>Answer</summary>
Dividing gives $a + b = 10$ and $a + b = 12$; subtracting gives $0 = 2$, a contradiction. No solutions; the lines are parallel.
</details>

**Q6.** Is $5a + b = 11$, $10a + 2b = 22$ singular? How many solutions?

<details><summary>Answer</summary>
Yes, singular: the second equation is twice the first. Infinitely many solutions.
</details>

**Q7.** A $3 \times 3$ elimination ends with $-\frac{11}{6}c = -\frac{11}{2}$, and back substitution gives $b = 2$, $a = 4$. What is $c$, and what is the full solution?

<details><summary>Answer</summary>
$c = 3$. Solution: $a = 4$, $b = 2$, $c = 3$.
</details>

**Q8.** $\begin{bmatrix}5&1\\4&3\end{bmatrix}$ has determinant 11. What is the determinant after (a) swapping rows, (b) multiplying row 1 by 10, (c) adding row 2 to row 1? Is the matrix singular in any of these?

<details><summary>Answer</summary>
(a) $-11$, (b) $110$, (c) $11$. Never singular — row operations preserve singularity, and the determinant never becomes 0.
</details>

**Q9.** Why must the scalar in "multiply a row by a scalar" be non-zero?

<details><summary>Answer</summary>
Multiplying by 0 wipes out the row's information and makes the determinant 0, which could turn a non-singular matrix singular. With $k \ne 0$ the determinant is just scaled by $k$, so zero stays zero and non-zero stays non-zero.
</details>

**Q10.** What are the ranks of $\begin{bmatrix}5&1\\4&-3\end{bmatrix}$, $\begin{bmatrix}1&1\\2&2\end{bmatrix}$ and $\begin{bmatrix}0&0\\0&0\end{bmatrix}$? What are the dimensions of their solution spaces?

<details><summary>Answer</summary>
Ranks 2, 1, 0. Solution-space dimensions 0 (a point), 1 (a line), 2 (the plane). Rank + dimension = 2 = number of variables.
</details>

**Q11.** A $3 \times 3$ matrix has rank 2. What does its solution space look like, and what does rank 2 say about its equations?

<details><summary>Answer</summary>
Solution space has dimension $3 - 2 = 1$: a line. Two equations bring new information; the third is a linear combination of the others (redundant). The matrix is singular.
</details>

**Q12.** Find the row echelon form and rank of $\begin{bmatrix}5&1\\10&2\end{bmatrix}$.

<details><summary>Answer</summary>
Divide rows by leftmost entries: $\begin{bmatrix}1&0.2\\1&0.2\end{bmatrix}$; subtract row 1 from row 2: $\begin{bmatrix}1&0.2\\0&0\end{bmatrix}$. One pivot, so rank 1, singular.
</details>

**Q13.** Which of these are in reduced row echelon form: (a) $\begin{bmatrix}1&0.2\\0&1\end{bmatrix}$, (b) $\begin{bmatrix}1&0\\0&1\end{bmatrix}$, (c) $\begin{bmatrix}1&0.2\\0&0\end{bmatrix}$?

<details><summary>Answer</summary>
(b) and (c). In (a) the $0.2$ sits above a pivot, so it is REF but not RREF. In (c) there is nothing non-zero above the single pivot, so it is RREF (rank 1).
</details>

**Q14.** Gaussian elimination on $[A \mid b]$ ends with the row $[0\ 0\ 0 \mid 4]$. What can you conclude? What if the row were $[0\ 0\ 0 \mid 0]$?

<details><summary>Answer</summary>
The matrix is singular. With constant 4 the row says $0 = 4$: no solutions. With constant 0 the row says $0 = 0$: infinitely many solutions (a free variable).
</details>
