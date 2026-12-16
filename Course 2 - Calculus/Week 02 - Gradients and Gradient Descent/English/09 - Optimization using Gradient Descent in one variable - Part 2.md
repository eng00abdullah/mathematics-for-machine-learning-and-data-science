# 09 - Optimization using Gradient Descent in one variable - Part 2

The smart version: let the slope tell you which way to step.

Left of the minimum the slope is negative and you should step right. Right of the minimum the slope is positive and you should step left. Both cases are covered by one rule: subtract the slope.

$$x_1 = x_0 - f'(x_0)$$

Subtracting a negative slope moves you right; subtracting a positive slope moves you left.

## The learning rate

One problem: on a steep part of the curve the derivative is huge, so subtracting it raw is a giant jump that can overshoot the minimum and get lost. Fix: multiply the slope by a small number, the learning rate $\alpha$ (for example $0.01$):

$$x_1 = x_0 - \alpha f'(x_0)$$

Picking a good learning rate is a whole science of its own.

A nice bonus is built in: far from the minimum the slope is steep, so steps are relatively big; close to the minimum the curve is flat, the slope is small, and steps shrink automatically. Like golf: hit hard from far away, tap gently near the hole.

## The algorithm

1. Choose a learning rate $\alpha$ and a starting point $x_0$.
2. Update: $x_k = x_{k-1} - \alpha f'(x_{k-1})$.
3. Repeat until you are close enough to the minimum. You can tell because the steps stop changing much.

It is fast, so iterating 20, 100 or thousands of times is fine, and it gets really close to the minimum. That is why it is everywhere in machine learning.

## On the example

$f(x) = e^x - \log x$, $f'(x) = e^x - \frac{1}{x}$, starting point $x_0 = 0.05$, learning rate $\alpha = 0.005$:

- $x_1 = 0.1447$
- $x_2 = 0.1735$
- then keep going, creeping towards the minimum at $0.5671$.

The chart below shows those steps on the curve, using the lecture's starting point and learning rate.

![](../Charts/chart-gradient-descent-1d.png)

Notice what never happened: nobody solved $e^x - \frac{1}{x} = 0$. You only need the derivative itself, evaluated at each step. That is the huge improvement. (`week02_code.py` reproduces $x_1$ and $x_2$ exactly, and reaches $0.5671$ after enough steps.)
