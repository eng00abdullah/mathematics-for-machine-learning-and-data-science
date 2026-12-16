# 13 - The second derivative

The derivative of the derivative is the **second derivative**. Notation: Leibniz $\frac{d^2 f}{dx^2}$, or Lagrange $f''(x)$ if $f'$ is the first derivative. It appeared naturally in Newton's method; now its meaning and its use in optimization.

## Distance, velocity, acceleration

Think of a car. If $x(t)$ is distance travelled, velocity is the rate of change of distance, $v = \frac{dx}{dt}$. The rate of change of velocity is acceleration:

$$a = \frac{dv}{dt} = \frac{d^2 x}{dt^2}$$

Positive acceleration: velocity increasing. Negative: velocity decreasing. Zero: constant velocity.

## A car trip in four pieces

Time $t$ in hours, distance in km. The car accelerates, cruises, brakes and turns around, then cruises back.

**0–2 min, speeding up:** $d(t) = 750t^2$, so $v(t) = 1500t$ and $a = 1500$ km/h². At $t = 2$ min $= \frac{2}{60}$ h: distance $0.833$ km, velocity $50$ km/h.

**2–5 min, cruising:** $d(t) = 50t - \frac56$, a line, so $v = 50$ km/h constant and $a = 0$. At 5 min: distance $3.333$ km.

**5–7 min, braking and turning:** $d(t) = -1500t^2 + 300t - 11.25$, so $v(t) = 300 - 3000t$ and $a = -3000$ km/h². Velocity falls from $50$ through $0$ at 6 min (the farthest point, $3.75$ km — maximum distance) to $-50$ at 7 min, now heading back.

**7–11 min, cruising back:** $d(t) = \frac{55}{6} - 50t$, so $v = -50$ km/h, $a = 0$, arriving home (distance $0$) at 11 min.

> Correction: the lecture gives the braking piece's constant as $-11.26$. The value that makes the pieces join up exactly (distance $3.333$ km at both 5 and 7 min) is $-11.25$; $-11.26$ is rounding. The huge accelerations ($1500$, $-3000$) are because $t$ is in hours — in km/h², reaching 50 km/h in 2 minutes really is that.

The chart below stacks the three graphs. Each row is the derivative of the one above: slope of distance is velocity, slope of velocity is acceleration.

![](../Charts/chart-second-derivative.png)

## Curvature: concave up and down

The second derivative measures how much a curve deviates from a straight line — its **curvature**:

- $f''(x) > 0$: **concave up** (also called convex), like a happy face. The function increases at an increasing rate.
- $f''(x) < 0$: **concave down**, like a sad face.
- $f''(x) = 0$: no curvature there (a straight piece), inconclusive for classification.

## The second derivative test

Points with $f'(x) = 0$ are candidates for max/min; the second derivative decides:

| At a point with $f'(x) = 0$ | Conclusion |
|---|---|
| $f''(x) > 0$ (concave up) | local minimum |
| $f''(x) < 0$ (concave down) | local maximum |
| $f''(x) = 0$ | inconclusive — could be either, or neither |

Keep the two derivatives' jobs separate: $f'$ tells you increasing vs decreasing; $f''$ tells you concave up vs down. In the car trip, at the farthest point the velocity was $0$ and acceleration negative — a maximum, exactly as the test says.

Next: the second derivative in several variables, where it becomes a matrix.
