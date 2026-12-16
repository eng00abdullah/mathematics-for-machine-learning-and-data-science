# 10 - Optimization using Gradient Descent in one variable - Part 3

Two ways gradient descent can let you down: the learning rate, and local minima.

## Learning rate: too big, too small, just right

- Too large: steps overshoot, you may jump over the minimum again and again and never find it.
- Too small: steps crawl, and reaching the minimum takes forever, or never happens in the time you have.
- Just right: what you want, and finding it can be hard. It is an active research problem; there are good methods that adapt the learning rate as the run progresses, but no definite method that always finds a good one.

The chart below shows the effect on the simple parabola $f(x) = x^2$ starting at $x = 3$, where each step is $x \leftarrow x - \alpha \cdot 2x$. With $\alpha = 0.1$ it crawls ($3, 2.4, 1.92, \ldots$), with $\alpha = 0.4$ it lands quickly ($3, 0.6, 0.12, \ldots$), with $\alpha = 0.9$ it oscillates from side to side, and with $\alpha = 1.1$ it diverges ($3, -3.6, 4.32, \ldots$). These numbers are from `week02_code.py`, not from the lecture screen.

![](../Charts/chart-learning-rate-effects.png)

## Local minima

Gradient descent only walks downhill from where it starts. If the function has a local minimum (a dip that looks like the bottom but is not the global minimum), starting in the wrong place takes you into that dip and you stop there.

There is no sure way around this. The practical fix is to run gradient descent many times from many different starting points. Chances are one of the runs reaches the global minimum, or at least a pretty good point.
