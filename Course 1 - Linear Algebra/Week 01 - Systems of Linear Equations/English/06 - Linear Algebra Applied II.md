# 06 - Linear Algebra Applied II

Continuing the wind turbine example: features $x_1, \dots, x_n$ (wind speed, temperature, pressure, humidity, ...), weights $w_1, \dots, w_n$, bias $b$, target $y$ (power output). A superscript marks which row of data a set of features belongs to.

Key observation: the $x$'s and $y$ change from row to row, but the weights and bias are the same in every row. The model claims there is one set of $w$'s and a $b$ that turns any row of features into a good estimate of $y$.

## The compact form

Writing it longhand gets messy. With a vector of weights $\mathbf{w}$, a matrix of features $X$ (one row per record), a bias $b$ and a vector of targets $\mathbf{y}$, the whole system collapses to something that looks like the equation of a line again:

$$X\mathbf{w} + b = \mathbf{y}$$

For now, a vector is just a list of numbers and a matrix is a grid of numbers. Linear algebra is about manipulating them to do powerful calculations. (The lecture admits the notation is slightly imprecise here — depending on how you define the vectors, a transpose might be needed. That gets sorted out later in the course.)

## Solving exactly vs fitting

If some $w$ and $b$ predicted $y$ perfectly for every row, this would be a system you could solve analytically with pencil and paper, as long as you have at least as many records as unknowns. Linear regression instead solves it empirically: iteratively and approximately, finding the best-fit linear solution.

## Check yourself: the scores problem

The lecture poses a test to see if you can skip the week. Your scores in the three specialization courses are hidden, but you are told:

- linear algebra + calculus − probability & statistics $= 6$
- linear algebra − calculus + twice probability & statistics $= 4$
- four times linear algebra − twice calculus + probability & statistics $= 10$

With $a$, $c$, $p$ for the three scores:

$$
\begin{cases}
a + c - p = 6 \\
a - c + 2p = 4 \\
4a - 2c + p = 10
\end{cases}
$$

Mapping it back to regression language: the scores $a, c, p$ play the role of the weights (the unknowns, same across all statements), the numbers next to them are the features, and the numbers on the right are the targets $y$.

The questions to answer by the end of the week: Is this system singular or non-singular (do the equations contradict each other, or is some information redundant)? Can you solve it? Can you write it as a matrix and a vector? Can you compute the determinant?

The solution, which `week01_code.py` verifies: $a = 4$, $c = 4$, $p = 2$, and the determinant of the coefficient matrix is 8 — non-zero, so the system is non-singular and has exactly this one solution.

The week builds up step by step: systems of sentences first, then equations, then solving them and properties like singularity and the determinant.
