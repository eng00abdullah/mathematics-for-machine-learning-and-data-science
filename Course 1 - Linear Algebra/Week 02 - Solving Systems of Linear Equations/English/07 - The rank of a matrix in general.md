# The rank of a matrix in general

Same idea as $2 \times 2$, now for $3 \times 3$: rank is the number of equations that bring new information, where "no new information" means the equation is already a linear combination of the others.

## The four cases for 3x3

- Rank 3: all three equations are independent — none can be built from the other two. Three equations, three pieces of information. (The transcript says "linearly dependent" here, but that is a slip: if none can be obtained from the others, they are linearly *independent*.)
- Rank 2: one equation is redundant. In the video example the second equation is the average of the first and third, so the first and third are the new information and the second adds nothing. Whichever order you check in, you always count two independent equations.
- Rank 1: the second equation is twice the first and the third is three times the first. Three equations, one piece of information.
- Rank 0: no equation says anything about $a$, $b$, $c$. Zero pieces of information.

The rank of the matrix is defined the same way, through its system.

## Rank vs solution space, 3 unknowns

With three unknowns the pattern from the $2 \times 2$ case continues: rank 3 leaves a single point (dimension 0), rank 2 leaves a line (dimension 1), rank 1 leaves a plane (dimension 2), rank 0 leaves all of 3D space (dimension 3). The chart below shows the two counts always adding to 3.

![](../Charts/chart-rank-vs-solution-dimension.png)

$$\text{rank} + \dim(\text{solution space}) = \text{number of variables}.$$

Counting independent equations by eye gets hard for bigger matrices, which is why the next videos use row echelon form: reduce the matrix and just count the pivots.
