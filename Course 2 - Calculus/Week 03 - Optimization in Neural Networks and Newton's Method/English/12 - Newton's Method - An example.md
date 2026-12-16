# 12 - Newton's Method - An example

Put Newton's method to work on the function from Week 2's gradient descent example:

$$g(x) = e^x - \ln x, \qquad g'(x) = e^x - \frac{1}{x}, \qquad g''(x) = e^x + \frac{1}{x^2}$$

($g''$ because the derivative of $-\frac1x$ is $+\frac{1}{x^2}$.) The minimum is at the omega constant, $x \approx 0.5671$ — the point where $e^{-x} = x$. To find it with Newton, find the zero of $g'$ using $g''$:

$$x_{k+1} = x_k - \frac{g'(x_k)}{g''(x_k)} = x_k - \frac{e^{x_k} - 1/x_k}{e^{x_k} + 1/x_k^2}$$

## Iterating from $x_0 = 0.05$

| $k$ | $x_k$ | $g'(x_k)$ |
|---|---|---|
| 0 | 0.050000 | -18.9487 |
| 1 | 0.097248 | -9.1809 |
| 2 | 0.183177 | -4.2582 |
| 3 | 0.320520 | -1.7421 |
| 4 | 0.477298 | -0.4834 |
| 5 | 0.557850 | -0.0457 |
| 6 | 0.567060 | -0.0004 |

Six iterations from a starting point far away, and $x_6 = 0.567060$ against the true minimum $0.567143$ — agreement to about 4 decimal places, with $g'(x_6)$ nearly zero. One or two more steps would nail it completely. That speed is the point of Newton's method: near the answer, the error roughly squares each step.

> Corrections to the spoken numbers: the lecture says $x_1 = 0.97$ — it is $0.0972$ (a dropped zero; the later values $0.183$, $0.320$, $0.477$, $0.558$, $0.567$ match the table). It also says "$e$ to the $0.5$" in the first step where $e^{0.05}$ is meant.

The chart below shows the iterates on the curve $g(x)$ walking down toward the minimum. Notice the first steps are small — far from the minimum, $g''$ is huge (the $1/x^2$ term at $x = 0.05$ is $400$), so Newton steps cautiously — then they lengthen as the curve flattens out near the bottom.

![](../Charts/chart-newton-example.png)

The new ingredient was $g''$, the derivative of the derivative. It has a name and a lot of information in it: next video.
