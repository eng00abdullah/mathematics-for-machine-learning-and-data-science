# Row echelon form in general

For bigger matrices the triangular shape from solving three equations becomes the row echelon form: ones on the diagonal (where they exist), zeros underneath.

## Definition

A matrix is in row echelon form when:

- Any all-zero rows are at the bottom.
- In each non-zero row, the leftmost non-zero entry is called a pivot.
- Each pivot is strictly to the right of the pivot in the row above. So the pivots form a staircase going down and to the right, with zeros everywhere below-left of the staircase.

Entries marked $*$ below can be anything, zero or not. The chart shows two staircase patterns: a rank 3 form with a zero row at the bottom, and a rank 5 form.

![](../Charts/chart-echelon-staircase.png)

## Rank is the number of pivots

$$\text{rank} = \text{number of pivots in the row echelon form}.$$

The two examples in the video have ranks 5 and 3, matching the pivot counts in the chart above.

## Notation in this course

In most textbooks the pivots do not have to be 1 — a row echelon form might have pivots 3, 1, $-4$. In this course we take the extra step of dividing each row by its pivot so every pivot is exactly 1. Dividing a row never turns a zero into a non-zero or the other way round, so the staircase and the rank are unchanged; it just matches how we solved systems by dividing by the leading coefficient.

## Examples from the video

- A non-singular $3 \times 3$ system reduces by subtracting the first row from the second and third, and so on, ending with three pivot ones: rank 3.
- A singular example: subtract the first row from the second and third, then subtract twice the new second row from the third. The last row becomes zero, leaving two pivots: rank 2.
- Another singular example: second row minus twice the first, third row minus three times the first, leaving one pivot and two zero rows: rank 1. And the zero matrix has rank 0.

So the recipe for rank is mechanical: row-reduce, count the pivot ones.
