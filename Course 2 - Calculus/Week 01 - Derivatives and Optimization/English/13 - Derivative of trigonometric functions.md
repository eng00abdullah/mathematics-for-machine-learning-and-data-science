# 13 - Derivative of trigonometric functions

Compare slopes of $\sin x$ with values of $\cos x$ at a few points:

| $x$ | slope of $\sin x$ | $\cos x$ |
|---|---|---|
| $-\pi$ | $-1$ | $-1$ |
| $-\pi/2$ | $0$ | $0$ |
| $0$ | $1$ | $1$ |
| $\pi/2$ | $0$ | $0$ |

Not a coincidence:

$$(\sin x)' = \cos x$$

Same game for cosine — slopes of $\cos x$ vs values of $\sin x$ match up to a sign:

| $x$ | slope of $\cos x$ | $-\sin x$ |
|---|---|---|
| $-\pi$ | $0$ | $0$ |
| $-\pi/2$ | $1$ | $1$ |
| $0$ | $0$ | $0$ |
| $\pi/2$ | $-1$ | $-1$ |

$$(\cos x)' = -\sin x$$

The chart below plots each function with its derivative dashed.

![](../Charts/chart-trig-derivatives.png)

## Why (geometric sketch)

On the unit circle, a radial line at angle $x$ has projections $\cos x$ (horizontal) and $\sin x$ (vertical). Nudge the angle by $\Delta x$: the projections change by $\Delta \cos x$ and $\Delta \sin x$, forming a small right triangle with hypotenuse $h \approx \Delta x$ (the arc) and top angle $\phi \to x$. From that triangle, $\Delta \sin x = h\cos\phi$ and $-\Delta \cos x = h\sin\phi$. In the limit:

$$\Delta \sin x \approx \Delta x \cos x, \qquad \Delta \cos x \approx -\Delta x \sin x$$

Divide by $\Delta x$ and the two derivative rules drop out. (Angles here are in radians — that is what makes $h \approx \Delta x$ work.)

> Transcript slips: the angle is called both $\Phi$ and Theta in consecutive sentences, and "negative cos x equals Delta x sine x" should be $-\Delta\cos x \approx \Delta x \sin x$.
