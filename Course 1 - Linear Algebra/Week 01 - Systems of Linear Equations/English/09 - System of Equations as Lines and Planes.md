# 09 - System of Equations as Lines and Planes

Time to visualize. A linear equation in two variables is a line in the plane; in three variables it is a plane in space; with more variables it is a higher-dimensional version of the same thing. A system is then an arrangement of lines (or planes), and its solutions are where they all meet.

## One equation = one line

Take $a + b = 10$, with $a$ (apple price) on the horizontal axis and $b$ (banana price) on the vertical axis. Solutions are pairs adding to 10: $(10, 0)$, $(0, 10)$, $(4, 6)$, $(8, 2)$, and also negative ones like $(-4, 14)$ and $(12, -2)$ — meaningless as prices, but perfectly good solutions of the equation. All these points form a line, and every point on the line is a solution.

Same for $a + 2b = 12$: solutions include $(0, 6)$, $(12, 0)$, $(8, 2)$, $(-4, 8)$, again forming a line.

Slope and intercept, quickly: slope is rise over run. For $a + b = 10$ the slope is $-1$ (one step right, one step down) and the $b$-intercept is 10. For $a + 2b = 12$ the slope is $-\tfrac{1}{2}$ and the intercept is 6. In general, rewriting $a + 2b = 12$ as $b = -\tfrac{1}{2}a + 6$ shows both numbers directly.

## Two equations = two lines

Put both lines in the same plane. Where they cross is the solution of the system. The three systems from the last video look like this:

The chart below shows all three cases side by side: crossing once, the same line twice, and parallel lines that never meet.

![](../Charts/chart-lines-three-cases.png)

- **System 1** ($a + b = 10$, $a + 2b = 12$): the lines cross at the single point $(8, 2)$ — the unique solution, found geometrically this time. Complete, non-singular.
- **System 2** ($a + b = 10$, $2a + 2b = 20$): the second line passes through the same points $(0, 10)$ and $(10, 0)$, so it is exactly the same line. Every point on it solves both equations: infinitely many solutions. Redundant, singular. This is the visual confirmation that the two equations carry the same information.
- **System 3** ($a + b = 10$, $2a + 2b = 24$): the second line goes through $(0, 12)$ and $(12, 0)$ — same slope, shifted up. Parallel lines never meet, so no point satisfies both: no solution. Contradictory, singular.

> Transcript slip: checking $(0, 12)$ in $2a + 2b = 24$ is read as "0 times 0 plus 2 times 12"; it should be $2 \cdot 0 + 2 \cdot 12 = 24$.

## Quiz

Which plot matches $3a + 2b = 8$ and $2a - b = 3$, and is the system singular?

The first line goes through $(0, 4)$ and $(\tfrac{8}{3}, 0)$; the second through $(0, -3)$ and $(\tfrac{3}{2}, 0)$. They cross at $(2, 1)$, so $a = 2$, $b = 1$ is the unique solution and the system is non-singular. (`week01_code.py` confirms: solution $[2, 1]$, determinant $-7 \ne 0$.)

## Three variables = planes

A linear equation in three variables is a plane in 3D space. For $a + b + c = 1$, the points $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$ all satisfy it, three points define a plane, and the whole plane through them is the solution set.

The chart below shows that plane with the three intercept points marked.

![](../Charts/chart-plane.png)

If the constant is zero, e.g. $3a - 5b + 2c = 0$, the plane passes through the origin $(0, 0, 0)$, since plugging in zeros satisfies the equation.

Intersecting planes works like intersecting lines:

- Three planes through the origin can meet at a single point. Example: $a + b + c = 0$, $a + 2b + c = 0$, $a + b + 2c = 0$ meet only at $(0, 0, 0)$ — a unique solution, non-singular.
- Or all three planes can pass through one common line, giving infinitely many solutions — singular. (The lecture shows this case visually without reading out its equations.)
- Or all three can be the same plane: $a + b + c = 0$, $2a + 2b + 2c = 0$, $3a + 3b + 3c = 0$. Every point of the plane is a solution — singular.

After this video there are two interactive tools: one for building and manipulating $2 \times 2$ systems as lines, and one for rotating $3 \times 3$ systems of planes in 3D.
