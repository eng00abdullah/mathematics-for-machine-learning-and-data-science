# 16 - Newton's Method for two variables

Last piece: Newton's method for functions of many variables, with the Hessian in the starring role.

## Generalizing the formula

One variable: $x_{k+1} = x_k - \dfrac{f'(x_k)}{f''(x_k)}$, which is $x_k - \big(f''(x_k)\big)^{-1} f'(x_k)$ — dividing by the second derivative is multiplying by its inverse.

Two variables: the point is now a vector $\mathbf{p}_k = (x_k, y_k)$, the first derivative becomes the gradient $\nabla f$, and the second derivative becomes the Hessian $H$. Dividing by it becomes multiplying by the inverse Hessian:

$$\mathbf{p}_{k+1} = \mathbf{p}_k - H(\mathbf{p}_k)^{-1} \nabla f(\mathbf{p}_k)$$

Same formula in $n$ variables: an $n$-vector minus an $n \times n$ matrix (the inverse Hessian) times an $n$-vector (the gradient).

> Corrections: the lecture says "an $m$ by $n$ matrix" — the Hessian is $n \times n$, square, which is why inverting it even makes sense. And order matters: $H^{-1} \nabla f$ works ($2\times2$ times $2\times1$), but $\nabla f$ on the left of the matrix does not — the dimensions do not fit.

The proof is skipped in the lecture; take the formula as the sensible generalization of the one-variable case. In code, do not literally invert $H$: solve $H\mathbf{d} = \nabla f$ for the step $\mathbf{d}$ with `np.linalg.solve`, which is faster and more stable.

## The lecture's example — and a gap

The lecture runs Newton on a concave-up function (shown only on screen; the transcript never states it, so it cannot be reproduced exactly) starting at $(4, 4)$:

$$(4, 4) \;\to\; (2.58, 2.62) \;\to\; (1.59, 1.67) \;\to\; \cdots \;\to\; \text{after 8 steps} \approx (4.15 \times 10^{-17},\ -2.05 \times 10^{-17})$$

Essentially $(0,0)$, the minimum. Eight steps to machine precision — very fast, as in one variable.

> Wording correction: the lecture calls $(0,0)$ "the root of the function" and "the zero". For optimization what Newton finds is where the **gradient** is zero — the critical point — not where $f$ itself is zero.

## A reproducible version

`week03_code.py` runs the same procedure from $(4,4)$ on a similar bowl with minimum at $(0,0)$,

$$f(x,y) = 2x^2 + 3y^2 - xy + 0.1(x^4 + y^4), \quad \nabla f = \begin{pmatrix} 4x - y + 0.4x^3 \\ 6y - x + 0.4y^3 \end{pmatrix}, \quad H = \begin{pmatrix} 4 + 1.2x^2 & -1 \\ -1 & 6 + 1.2y^2 \end{pmatrix}$$

| Step | Point | $f$ |
|---|---|---|
| 0 | $(4.000000,\ 4.000000)$ | $115.2$ |
| 1 | $(2.298403,\ 2.122953)$ | $24.03$ |
| 2 | $(1.012950,\ 0.759739)$ | $3.153$ |
| 3 | $(0.173933,\ 0.078407)$ | $0.0654$ |
| 4 | $(0.001104,\ 0.000248)$ | $2.35 \times 10^{-6}$ |
| 5 | $\approx (0, 0)$ | $\approx 10^{-19}$ |

The chart below shows these steps on the contour plot, homing in on the minimum.

![](../Charts/chart-newton-2var.png)

Caveats, same as one variable but sharper: each step needs the Hessian and a linear solve, which is expensive when $n$ is huge (that is why deep learning uses gradient descent variants, not Newton). And if $H$ is not positive definite, the step can head toward a maximum or saddle instead of a minimum.
