# Reduced row echelon form

Reduced row echelon form (RREF) is one step beyond row echelon form: clear the entries above the pivots as well as below them.

## The 2x2 example again

For $5a + b = 17$, $4a - 3b = 6$, row echelon form was $\begin{bmatrix} 1 & 0.2 \\ 0 & 1 \end{bmatrix}$. The only entry above a pivot is the $0.2$. Subtract $0.2$ times the second row from the first row:

$$\begin{bmatrix} 1 & 0.2 \\ 0 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$$

That identity matrix is the reduced row echelon form, and it matches the solved system $1a + 0b = 3$, $0a + 1b = 2$.

## Definition

A matrix is in reduced row echelon form when:

- It is in row echelon form (staircase of pivots, zero rows at the bottom).
- Every pivot is 1.
- Every entry above a pivot is 0. This is the new part — in plain row echelon form those entries can be anything.

The chart below contrasts the two forms for the same staircase: stars above the pivots on the left, forced zeros on the right.

![](../Charts/chart-ref-vs-rref.png)

Rank is still just the number of pivots: the video examples have rank 5 and rank 3 in both forms.

## Going from REF to RREF

If the pivots are not 1 yet (say 3, 2, $-4$), divide each row by its pivot first. Then use each pivot to clear the entries above it: if there is a 5 above a pivot 1, subtract 5 times the pivot's row from the row containing the 5. Work through the pivots (bottom-up is cleanest, since clearing above a lower pivot does not disturb the zeros you already made below the upper ones... in practice, clearing in any order works as long as you use pivot rows that already have zeros in the other pivot columns).

In the video's small example, a 2 above the second pivot is cleared by subtracting twice the second row from the first, and entries $-5$ and $4$ above the third pivot are cleared using the third row, ending in RREF.

One nice fact: unlike row echelon form, the reduced row echelon form of a matrix is unique — every sequence of row operations leads to the same final matrix. That is why it is the standard "fully simplified" form, and why `is_rref` in `week02_code.py` can check it directly: pivots are 1, staircase shape, zeros above each pivot.
