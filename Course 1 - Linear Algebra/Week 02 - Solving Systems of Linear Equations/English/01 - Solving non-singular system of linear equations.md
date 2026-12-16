# Solving non-singular system of linear equations

The goal is to turn a system into a "solved system" where each equation just says the value of one variable, like $a = 8$ and $b = 2$. A non-singular system has exactly one solution, so this is always possible for it.

## Manipulations that keep the same information

Two moves are allowed because they produce equations that are still true:

- Multiply an equation by a constant (both sides). If $a + b = 10$, then $7a + 7b = 70$. Same information.
- Add (or subtract) two equations. If $a + b = 10$ and $2a + 3b = 26$, adding gives $3a + 4b = 32$.

Swapping the order of equations obviously changes nothing either.

## Worked example

Solve
$$5a + b = 17, \qquad 4a - 3b = 6.$$

First divide each equation by the coefficient of $a$, so both have coefficient 1 next to $a$:

$$a + 0.2b = 3.4, \qquad a - 0.75b = 1.5.$$

Now subtract the first equation from the second to eliminate $a$:

$$(a - a) + (-0.75b - 0.2b) = 1.5 - 3.4 \;\Rightarrow\; -0.95b = -1.9 \;\Rightarrow\; b = 2.$$

Put $b = 2$ back into the first equation: $a + 0.2(2) = 3.4$, so $a + 0.4 = 3.4$ and $a = 3$.

Solution: $a = 3$, $b = 2$. Check in the original: $5(3) + 2 = 17$ and $4(3) - 3(2) = 6$. Good.

The pattern to remember: eliminate one variable from the second equation, solve for the other, then substitute back. This is the whole idea that Gaussian elimination later formalises.

## A small caveat: coefficient of zero

If the second equation is $3b = 6$ (system: $5a + b = 17$, $3b = 6$), you cannot divide by the coefficient of $a$ because it is 0. But that is good luck, not a problem: $a$ is already eliminated, and $b = 2$ directly. Substitute into the first equation to get $a = 3$ as before.

## Quiz from the video

$2a + 5b = 46$ and $8a + b = 32$ has solution $a = 3$, $b = 8$. Check: $2(3) + 5(8) = 46$ and $8(3) + 8 = 32$.
