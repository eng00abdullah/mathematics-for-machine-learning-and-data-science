# Practice Questions - Week 03

Try each one before opening the answer.

**1.** For $v = (4, 3)$, find the L1 norm, the L2 norm, and the angle with the horizontal axis.

<details><summary>Answer</summary>

L1 $= |4| + |3| = 7$. L2 $= \sqrt{4^2 + 3^2} = 5$. $\theta = \arctan(3/4) \approx 36.87^\circ$.

</details>

**2.** Compute $(4, 1) + (1, 3)$ and $(4, 1) - (1, 3)$. What is the geometric picture of the sum?

<details><summary>Answer</summary>

Sum $= (5, 4)$, difference $= (3, -2)$. The sum is the diagonal of the parallelogram formed by the two vectors.

</details>

**3.** How far apart are $(1, 5)$ and $(6, 2)$ in L1 and in L2?

<details><summary>Answer</summary>

Difference $(-5, 3)$. L1 $= 5 + 3 = 8$. L2 $= \sqrt{25 + 9} = \sqrt{34} \approx 5.83$.

</details>

**4.** What do $3 \cdot (1, 2)$ and $-2 \cdot (1, 2)$ look like geometrically?

<details><summary>Answer</summary>

$(3, 6)$: same direction, stretched by 3. $(-2, -4)$: stretched by 2 and flipped through the origin.

</details>

**5.** Compute the dot product of $(2, 4, 1)$ and $(3, 5, 2)$.

<details><summary>Answer</summary>

$2\cdot3 + 4\cdot5 + 1\cdot2 = 6 + 20 + 2 = 28$.

</details>

**6.** Show that $(-1, 3)$ and $(6, 2)$ are orthogonal. What is $(6,2) \cdot (2,4)$ and what does its sign tell you?

<details><summary>Answer</summary>

$(-1)(6) + (3)(2) = 0$, so they are perpendicular. $(6,2)\cdot(2,4) = 20 > 0$, so the angle between them is acute (it is $45^\circ$) and they are on the same side.

</details>

**7.** If $\|u\| = 5$, $\|v\| = 2$, and the angle between them is $60^\circ$, what is $u \cdot v$?

<details><summary>Answer</summary>

$u \cdot v = \|u\|\|v\|\cos\theta = 5 \cdot 2 \cdot 0.5 = 5$.

</details>

**8.** Write the system $a + b + c = 10$, $a + 2b + c = 15$, $a + b + 2c = 12$ as a matrix times a vector, and give the solution.

<details><summary>Answer</summary>

$\begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}\begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 10 \\ 15 \\ 12 \end{bmatrix}$, solution $(a,b,c) = (3,5,2)$.

</details>

**9.** A $4 \times 3$ matrix multiplies a vector. What length must the vector have, and what length is the result?

<details><summary>Answer</summary>

The vector must have length 3 (columns of the matrix), and the result has length 4 (rows of the matrix).

</details>

**10.** For $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$, where do $(1,0)$, $(0,1)$, $(1,1)$, and $(-2,3)$ go?

<details><summary>Answer</summary>

$(3,1)$, $(1,2)$, $(4,3)$, and $(-3,4)$. The first two are the columns of $A$.

</details>

**11.** A transformation sends $(1,0) \to (3,-1)$ and $(0,1) \to (2,3)$. What is its matrix, and where does $(1,1)$ go?

<details><summary>Answer</summary>

Columns are the images: $A = \begin{bmatrix} 3 & 2 \\ -1 & 3 \end{bmatrix}$. $(1,1) \to (3,-1) + (2,3) = (5,2)$.

</details>

**12.** With $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$, compute $BA$ and $AB$. Which one means "apply $A$ first, then $B$"?

<details><summary>Answer</summary>

$BA = \begin{bmatrix} 5 & 0 \\ 2 & 4 \end{bmatrix}$, $AB = \begin{bmatrix} 6 & -1 \\ 2 & 3 \end{bmatrix}$. $BA$ means $A$ first, because $(BA)x = B(Ax)$. They are different, so order matters.

</details>

**13.** Find $A^{-1}$ for $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ and check it. Does $S = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ have an inverse?

<details><summary>Answer</summary>

$A^{-1} = \frac{1}{5}\begin{bmatrix} 2 & -1 \\ -1 & 3 \end{bmatrix}$, and $AA^{-1} = I$. $\det(S) = 4 - 4 = 0$, so $S$ is singular and has no inverse.

</details>

**14.** A spam classifier uses weights $(1,1)$ for the words lottery and win, with bias $b = -1.5$. Classify the emails $(2,1)$ and $(0,1)$, and explain why the same setup computes AND.

<details><summary>Answer</summary>

Scores with bias: $2 + 1 - 1.5 = 1.5 > 0$, so spam. $0 + 1 - 1.5 = -0.5 < 0$, so not spam. For AND inputs $(0,0), (0,1), (1,0), (1,1)$ the scores are $-1.5, -0.5, -0.5, 0.5$, so only $(1,1)$ is positive, which is exactly AND.

</details>
