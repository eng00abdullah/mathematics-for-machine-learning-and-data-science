# 21 - Properties of the derivative - The chain rule

For a composition — apply $h$, then apply $g$ to the result — derivatives multiply:

$$\frac{d}{dt} g(h(t)) = \frac{dg}{dh} \cdot \frac{dh}{dt}$$

It is called the chain rule because you can keep composing: with a third function $f$ on top, $\frac{df}{dt} = \frac{df}{dg}\cdot\frac{dg}{dh}\cdot\frac{dh}{dt}$, one factor per link.

## The Lagrange-notation trap

In Leibniz notation the rule looks like cancelling fractions. In Lagrange notation you must track *where* each derivative is evaluated:

$$\frac{d}{dt} g(h(t)) = g'(h(t)) \cdot h'(t)$$

Note $g'$ is evaluated at $h(t)$, the input $g$ actually receives — not at $t$. With three functions: $f'(g(h(t))) \cdot g'(h(t)) \cdot h'(t)$.

## Intuition: driving up a mountain

Temperature $T$ depends on height $h$ (colder at the top), height depends on time $t$ as you drive up. Then temperature changes with time at rate

$$\frac{dT}{dt} = \frac{dT}{dh} \cdot \frac{dh}{dt}$$

A small $\Delta t$ causes a small $\Delta h$, which causes a small $\Delta T$; $\frac{\Delta T}{\Delta t} = \frac{\Delta T}{\Delta h}\cdot\frac{\Delta h}{\Delta t}$ with $\Delta h$ cancelling, and the limit gives the rule.

Example: $\left((x^2+1)^3\right)' = 3(x^2+1)^2 \cdot 2x$ — outer derivative $3(\cdot)^2$ evaluated at the inside $x^2+1$, times inner derivative $2x$. At $x = 1.3$: $\approx 56.4416$ (checked in `week01_code.py`). The chain rule is the workhorse behind backpropagation in neural networks: a network is just a long composition of functions.
