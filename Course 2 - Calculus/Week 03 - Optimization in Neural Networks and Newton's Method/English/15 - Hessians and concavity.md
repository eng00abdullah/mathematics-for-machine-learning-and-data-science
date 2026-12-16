# 15 - Hessians and concavity

One variable: $f''(x) > 0$ concave up, local minimum; $f''(x) < 0$ concave down, local maximum; $f''(x) = 0$ inconclusive. Several variables work the same way, except "positive" and "negative" now apply to a matrix — and for a matrix, you check its **eigenvalues**.

## Bowl: positive definite

$f(x,y) = 2x^2 + 3y^2 - xy$ from last video, minimum at $(0,0)$, Hessian $H = \begin{pmatrix} 4 & -1 \\ -1 & 6 \end{pmatrix}$. Eigenvalues come from $\det(H - \lambda I) = 0$:

$$(4-\lambda)(6-\lambda) - 1 = \lambda^2 - 10\lambda + 23 = 0 \;\Longrightarrow\; \lambda = 5 \pm \sqrt{2} \approx 6.41,\ 3.59$$

Both positive: the matrix is **positive definite**, the function is concave up (a bowl), and $(0,0)$ is a minimum.

## Dome: negative definite

$f(x,y) = -2x^2 - 3y^2 - xy + 15$, maximum at $(0,0)$. Gradient $(-4x - y,\ -x - 6y)$, Hessian $\begin{pmatrix} -4 & -1 \\ -1 & -6 \end{pmatrix}$, eigenvalues

$$\lambda = -5 \pm \sqrt{2} \approx -3.59,\ -6.41$$

Both negative: **negative definite**, concave down (a dome), $(0,0)$ is a maximum.

> Correction: the lecture says the eigenvalues are $-3.49$ and $-6.41$. The first is $-3.59$ ($-5 + \sqrt2$), mirroring the bowl case.

## Saddle

$f(x,y) = 2x^2 - 2y^2$, the saddle / potato chip. Gradient $(4x, -4y)$ — the lecture speaks it as "4x minus 4y", but it is a vector with those two components. Hessian $\begin{pmatrix} 4 & 0 \\ 0 & -4 \end{pmatrix}$, eigenvalues $4$ and $-4$: one positive, one negative. The point $(0,0)$ is a **saddle point** — minimum along the $x$ direction, maximum along $y$, neither overall.

## The test, all cases

At a critical point ($\nabla f = 0$), look at the Hessian's eigenvalues:

| Eigenvalues | Shape | Conclusion |
|---|---|---|
| all $> 0$ | bowl, concave up | local minimum |
| all $< 0$ | dome, concave down | local maximum |
| some $> 0$, some $< 0$ | saddle | saddle point — neither max nor min |
| some $= 0$ (rest same sign) | flat direction | inconclusive, need more work |

> Correction: the lecture's summary lumps the mixed-sign case in with "inconclusive", then correctly says a saddle is what you get. Mixed signs are actually conclusive: it is a saddle point. Only a zero eigenvalue makes the test inconclusive (like $f'' = 0$ in one variable).

The chart below shows the three functions as contour plots. Bowl and dome have closed elliptical contours around the center; the saddle's contours are hyperbolas opening in opposite directions.

![](../Charts/chart-hessian-shapes.png)

For $n$ variables nothing changes conceptually: $n$ eigenvalues, all positive for a minimum, all negative for a maximum.
