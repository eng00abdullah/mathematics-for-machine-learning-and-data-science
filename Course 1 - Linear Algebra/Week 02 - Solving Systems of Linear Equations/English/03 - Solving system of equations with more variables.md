# Solving system of equations with more variables

Three equations, three unknowns works the same way as two by two, just with one more round of elimination. The idea is to peel off one variable at a time.

## The procedure

1. Normalise the first column: divide each equation by its coefficient of $a$ so every equation has $1a$ (skip any equation where that coefficient is already 0).
2. Use the first equation to eliminate $a$ from the second and third equations (subtract the first equation from each).
3. Now $a$ appears only in the first equation. What remains below is a system of two equations in $b$ and $c$, which you already know how to solve.
4. In those two equations, divide by the coefficient of $b$, then subtract to eliminate $b$ from the third equation. In the video example this leaves

$$-\frac{11}{6}c = -\frac{11}{2} \;\Rightarrow\; c = 3.$$

5. Propagate back up (back substitution): put $c = 3$ into the second equation to get $b = 2$, then put $b = 2$ and $c = 3$ into the first equation to get $a = 4$.

Final solution of the video example: $a = 4$, $b = 2$, $c = 3$.

So the shape after elimination is triangular: first equation has $a, b, c$; second has $b, c$; third has only $c$. Then you solve from the bottom up. That triangular shape is exactly what row echelon form looks like as a matrix.

## Geometric picture

Each equation in three variables is a plane in 3D space, and the solution is where the planes intersect. The chart below shows this for the system solved later in the Gaussian elimination video ($2a - b + c = 1$, $2a + 2b + 4c = -2$, $4a + b = -1$), where the three planes meet at the single point $(0, -1, 0)$.

![](../Charts/chart-planes-intersection.png)

The video ends by pointing to an interactive 3D tool for exploring these planes. Worth playing with: move one plane and watch the intersection point move, or make two planes parallel and watch the solution disappear.
