# Solving singular system of linear equations

A singular system does not have a unique solution. The same elimination steps still work, but instead of ending with values, you end with a statement like $0 = 0$ or $0 = 2$, and that tells you which case you are in.

## Redundant system: infinitely many solutions

Take $a + b = 10$ and $2a + 2b = 20$. The second equation is just twice the first, so it adds no information.

Divide both by the coefficient of $a$: both become $a + b = 10$. Subtract one from the other and everything cancels:

$$0 = 0.$$

This is trivially true and says nothing about $b$. Trying to eliminate $a$ also eliminated $b$, because the equations carry the same information. So the system really is just $a + b = 10$.

Pick any value $x$ for $a$; then $b = 10 - x$. Every choice of $x$ gives a valid solution, so there are infinitely many. The system has one degree of freedom, and the solutions form a line.

## Contradictory system: no solutions

Take $a + b = 10$ and $2a + 2b = 24$. Divide by the coefficient of $a$: $a + b = 10$ and $a + b = 12$. Subtract:

$$0 = 2.$$

That is never true, so there are no solutions at all. The two lines are parallel and never meet.

The picture below puts the three cases side by side: one crossing point, the same line twice, and two parallel lines.

![](../Charts/chart-solution-types.png)

## Quiz from the video

$5a + b = 11$ and $10a + 2b = 22$: the second equation is exactly twice the first, so the system is singular with infinitely many solutions.

Note on the code: `week02_code.py` reports `infinite` for the redundant system (last reduced row $0\ 0\ |\ 0$) and `none` for the contradictory one. Its last row there is $0\ 0\ |\ 4$ instead of $0 = 2$, only because the code does not pre-divide the second equation by 2; a non-zero constant either way means contradiction.
