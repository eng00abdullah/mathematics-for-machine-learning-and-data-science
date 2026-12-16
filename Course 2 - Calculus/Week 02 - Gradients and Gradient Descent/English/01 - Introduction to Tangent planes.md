# 01 - Introduction to Tangent planes

Week 1 was functions of one variable. This week is functions of two or more variables, and everything generalises: the tangent line becomes a tangent plane, the derivative becomes several partial derivatives, and optimization still works the same way, just with more directions to move in. The new tool for when exact solving gets too complicated is gradient descent, which comes later in the week.

## From tangent line to tangent plane

For $f(x) = x^2$, the derivative at a point is the slope of the tangent line there. At $(2, 4)$ the slope is $4$.

Now take two variables: $f(x, y) = x^2 + y^2$. Two inputs and one output, so the graph lives in 3D: $x$ and $y$ are the floor, and the height is $z = f(x, y)$. The graph is a bowl. At a point on the bowl there is no single tangent line any more; instead a flat plane touches the surface. That is the tangent plane.

The chart below shows the bowl $f(x, y) = x^2 + y^2$ with its tangent plane at $(2, 4)$, where $f = 20$.

![](../Charts/chart-tangent-plane.png)

## How you get the plane: two slices

Cut the surface with two vertical planes:

- Fix $y = 4$. The slice is the parabola $f(x, 4) = x^2 + 4^2 = x^2 + 16$, a function of $x$ only. Its derivative is $2x$, so at $x = 2$ the tangent line in this slice has slope $4$.
- Fix $x = 2$. The slice is the parabola $f(2, y) = 2^2 + y^2 = 4 + y^2$, a function of $y$ only. Its derivative is $2y$, so at $y = 4$ the tangent line in this slice has slope $8$.

Two crossing tangent lines define one plane, and that plane is the tangent plane. In equation form, at $(2, 4)$:

$$z = 20 + 4(x - 2) + 8(y - 4)$$

The two slopes $4$ and $8$ are exactly the partial derivatives at that point, which is the next video. (`week02_code.py` checks these numbers.)

> Transcript note: the point on $f(x) = x^2$ is garbled as "0.2 comma four"; from the slope of 4 it is the point $(2, 4)$.
