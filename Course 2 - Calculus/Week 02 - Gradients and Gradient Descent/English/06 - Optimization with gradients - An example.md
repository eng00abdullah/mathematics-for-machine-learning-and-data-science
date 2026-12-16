# 06 - Optimization with gradients: An example

The sauna example from Week 1, now in two dimensions. In Week 1 you could only move left or right along a bench. Now you are standing anywhere in a $5 \times 5$ room and can walk in any direction. Red points are hot, blue points are cold, and the temperature at position $(x, y)$ is the height of a surface. Goal: find the coldest place in the room.

## The naive way, and how you recognise the answer

Probe a few nearby directions, step towards whichever is colder, repeat. That believably gets you to the coldest place eventually.

How do you recognise it? At the coldest place, walking in any direction makes it hotter. Equivalently, the tangent plane to the temperature function is parallel to the floor, so both partial derivatives are zero:

$$\frac{\partial T}{\partial x} = 0, \qquad \frac{\partial T}{\partial y} = 0$$

## With numbers

The temperature function is

$$T(x, y) = 85 - \frac{1}{90} x^2 (x - 6) \, y^2 (y - 6)$$

Exercise: calculate the partial derivatives. Treating $y$ as constant for the first, and $x$ as constant for the second:

$$\frac{\partial T}{\partial x} = -\frac{1}{90} \, x (3x - 12) \, y^2 (y - 6)$$

$$\frac{\partial T}{\partial y} = -\frac{1}{90} \, x^2 (x - 6) \, y (3y - 12)$$

(Each one comes from differentiating $x^2(x-6) = x^3 - 6x^2$ to $3x^2 - 12x = x(3x - 12)$, and the same in $y$.)

## Solving: candidates first, then check them

Set both partial derivatives to $0$. Each is a product, so one factor must be $0$:

- $\frac{\partial T}{\partial x} = 0$ needs $x = 0$, or $3x - 12 = 0$ so $x = 4$, or $y = 0$, or $y = 6$.
- $\frac{\partial T}{\partial y} = 0$ needs $x = 0$, or $x = 6$, or $y = 0$, or $3y - 12 = 0$ so $y = 4$.

That gives a bunch of candidate points. Some are outside the $5 \times 5$ room (anything with a coordinate of $6$), so ignore those. Where $x = 0$ or $y = 0$, the temperature is $85$, the hot value, so those are not the minimum. The only minimum is

$$(x, y) = (4, 4), \qquad T(4, 4) = 73.62$$

(the lecture rounds it to $73.6$; `week02_code.py` gives $73.6222$).

The chart below shows the temperature over the room, with the coldest point marked.

![](../Charts/chart-sauna-temperature.png)

Same pattern as one variable: set the derivative (here both partial derivatives) to zero, collect the candidates, then check them one by one.

> Careful with the candidates: where $x = 0$ or $y = 0$ it is not just single points, the whole line is flat at $T = 85$ with zero gradient, so those are flat hot edges rather than isolated maxima. The lecture calls them maximum points; either way they are not the minimum you are looking for.
