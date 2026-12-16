# 20 - Properties of the derivative - The product rule

If $f = g \cdot h$, the derivative is **not** $g'h'$ — each factor takes a turn being differentiated while the other stays put (Serrano's image: hit $f$ with the derivative hammer, but you can only hit one factor at a time):

$$f' = g'h + gh'$$

## Why: the house-area picture

Two crews build walls: side wall length $g(t)$, front wall length $h(t)$, so the house area is $f(t) = g(t)h(t)$. In a small time $\Delta t$ the walls grow by $\Delta g$ and $\Delta h$, and the new area is three rectangles:

$$\Delta f = \Delta g \cdot h + g \cdot \Delta h + \Delta g \cdot \Delta h$$

Divide by $\Delta t$:

$$\frac{\Delta f}{\Delta t} = \frac{\Delta g}{\Delta t} h + g \frac{\Delta h}{\Delta t} + \frac{\Delta g \Delta h}{\Delta t}$$

As $\Delta t \to 0$ the last term vanishes (it is a product of two tiny things over one tiny thing — too small to matter), leaving $f' = g'h + gh'$.

Example: $(x^2 e^x)' = 2x e^x + x^2 e^x$. At $x = 1.3$ that is $\approx 15.7413$, confirmed numerically in `week01_code.py`.

> Transcript slip: "leave me alone" should be "leave $g$ alone".
