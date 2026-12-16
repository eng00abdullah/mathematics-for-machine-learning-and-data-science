# 11 - Newton's Method

An alternative to gradient descent: **Newton's method**. Very fast, very powerful. In its original form it finds the **zeros** (roots) of a function; with a small adaptation it does optimization, and it works in many variables too. Start with one variable.

## Finding a zero with tangents

Given $f$, find where $f(x) = 0$. Start at some guess $x_0$ (not the root, that is fine). Draw the tangent line to $f$ at $x_0$ and see where it crosses the $x$-axis: that crossing is $x_1$, much closer to the root. Repeat from $x_1$ to get $x_2$, and so on. After a few steps you are extremely close — not exactly at the root, but as close as you need.

The chart below does this for $f(x) = x^2 - 2$ starting at $x_0 = 2$: the iterates are $x_1 = 1.5$, $x_2 \approx 1.4167$, $x_3 \approx 1.41422$, $x_4 \approx 1.41421356$, against $\sqrt{2} \approx 1.41421356$. Four steps and it has converged to 8 decimal places (numbers from `week03_code.py`).

![](../Charts/chart-newton-tangents.png)

## Deriving the step

The tangent at $x_0$ has slope $f'(x_0)$. In the triangle between $(x_0, f(x_0))$ and $(x_1, 0)$, the rise is $f(x_0)$ and the run is $x_0 - x_1$, so

$$f'(x_0) = \frac{f(x_0)}{x_0 - x_1} \qquad \Longrightarrow \qquad x_1 = x_0 - \frac{f(x_0)}{f'(x_0)}$$

> Correction: the lecture says the slope is "$f(x_0)$ divided by $0$ minus $x_1$" — that "0" should be $x_0$. The run is $x_0 - x_1$.

In general, after $k$ steps:

$$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$$

You know $x_k$, so you can compute $f$ and $f'$ there, and get $x_{k+1}$. Iterate until close enough.

## From zeros to minima

Gradient descent finds minima; Newton's method finds zeros. The bridge: to minimize $g(x)$, find the zeros of $g'(x)$ — the critical points are the candidates for the minimum (then check which ones actually are minima). So set $f = g'$. Then $f' = g''$, the second derivative, and the update becomes

$$x_{k+1} = x_k - \frac{g'(x_k)}{g''(x_k)}$$

> Correction: the lecture says "by finding the zeros of $f$ I am minimizing $g'(x)$" — it should be minimizing $g(x)$ itself. Zeros of $g'$ are where $g$ can have its minimum or maximum.

Two warnings the lecture does not dwell on. First, the step divides by $f'(x_k)$ (or $g''(x_k)$): if that is zero or tiny, the step explodes or is undefined. Second, Newton converges to *a* critical point, which might be a maximum or a saddle, and from a bad starting point it can diverge entirely. Fast when it works, no guarantees.

Next video: Newton's method on a concrete function.
