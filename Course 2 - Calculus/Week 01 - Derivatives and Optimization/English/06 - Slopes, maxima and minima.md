# 06 - Slopes, maxima and minima

A very useful property of derivatives. Look at the car data between 19 and 20 s: distance is 265 m at both times. Assuming the car simply did not move, the line between those points is horizontal, and its slope is

$$\frac{\Delta x}{\Delta t} = \frac{265 - 265}{1} = 0 \text{ m/s}$$

Now plot a full trajectory: the car goes forward, stops, goes backward, stops, forward, backward, forward. Quiz: where was the velocity zero? At every point where the tangent is horizontal (slope 0) — the stopped points. There are five of them in the lecture's plot.

Second quiz: when was the car farthest from the start? At the highest point of the graph, where the distance was 50 (units as shown on screen). Notice: that farthest point is also one of the stopped points. That is no coincidence — if the car were still moving forward there, it could go farther.

The general rule, and the reason derivatives matter for optimization:

> The maximum or minimum of a function occurs at a point where the derivative is zero — where the tangent line is horizontal.

The chart below shows a trajectory like the lecture's, with the horizontal-tangent points marked.

![](../Charts/chart-maxima-minima.png)
