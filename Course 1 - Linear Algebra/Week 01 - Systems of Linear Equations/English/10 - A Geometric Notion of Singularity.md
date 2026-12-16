# 10 - A Geometric Notion of Singularity

A simpler way to see singularity. Recall the three systems: system 1 has a unique solution (complete, non-singular), system 2 has infinitely many (redundant, singular), system 3 has none (contradictory, singular).

Look at the pictures: the two singular systems are both pairs of parallel lines. In system 2 the lines coincide; in system 3 they are spaced apart. The non-singular system is the odd one out because its lines are not parallel. Can systems 2 and 3 be merged into one bucket?

Yes — by looking at the constants (the numbers not attached to a variable): 10 and 12 in system 1, 10 and 20 in system 2, 10 and 24 in system 3. Set all constants to zero:

$$
\begin{cases} a + b = 0 \\ a + 2b = 0 \end{cases}
\qquad
\begin{cases} a + b = 0 \\ 2a + 2b = 0 \end{cases}
\qquad
\begin{cases} a + b = 0 \\ 2a + 2b = 0 \end{cases}
$$

Every equation is now satisfied by $(0, 0)$, so every line passes through the origin. System 1 still crosses at one point only — still non-singular, unique solution $(0, 0)$. System 2 is still the same line twice — still singular. System 3 changed the most: the parallel lines became the same line, going from no solutions to infinitely many, from contradictory to redundant — but it stayed singular, and that is what matters.

The chart below shows the three systems after zeroing the constants; notice systems 2 and 3 are now identical.

![](../Charts/chart-zero-constants.png)

**Conclusion:** the constants do not matter for deciding singular vs non-singular. Only the coefficients do. So from now on, systems can be studied with all constants equal to zero, which geometrically means lines (or planes) through the origin. The words complete/redundant/contradictory will be used much less; singular/non-singular is the distinction that carries through the course.

> One clarification so this is not misread later: the constants do not affect *singularity*, but they absolutely affect the solutions. In a singular system, the constants decide whether there are infinitely many solutions or none at all (system 2 vs system 3 above). Zeroing them is a trick for classifying the system, not a way to solve the original one.
