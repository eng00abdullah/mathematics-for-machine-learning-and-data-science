# Conclusion

Week 2 in one paragraph: you can now solve a system of linear equations by turning it into a matrix and applying row operations — swap rows, scale a row by a non-zero number, add a multiple of one row to another. Those operations preserve singularity, so the simplified matrix tells the truth about the original. Reducing to row echelon form shows the rank (count the pivots) and whether the system is singular; going one step further to reduced row echelon form, with the constants carried along in the augmented matrix, is Gaussian elimination, and the solution is read off at the end. A zero row during reduction means singular: constant 0 gives infinitely many solutions, a non-zero constant gives none.

Things to be comfortable with before Week 3:

- Eliminate by hand for $2 \times 2$ and $3 \times 3$ systems, including the singular cases ($0 = 0$ vs $0 = \text{non-zero}$).
- Rank as independent pieces of information, and $\text{rank} + \dim(\text{solution space}) = \text{number of variables}$.
- REF vs RREF: staircase of pivot ones, plus zeros above the pivots for RREF.
- The augmented matrix and back substitution.

Week 3 moves to vectors, the dot product, matrix multiplication and linear transformations.
