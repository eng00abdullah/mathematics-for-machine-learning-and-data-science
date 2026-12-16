# 25 - Optimization of squared loss - The three powerline problem

Three power lines at positions $a$, $b$, $c$; house at $x$. Same reasoning, signs irrelevant after squaring:

$$C(x) = (x-a)^2 + (x-b)^2 + (x-c)^2$$

Guess first: by the two-line pattern, the answer should be the average $\frac{a+b+c}{3}$. The math confirms it. Derivative set to zero:

$$C'(x) = 2(x-a) + 2(x-b) + 2(x-c) = 0$$
$$3x - a - b - c = 0 \qquad\Longrightarrow\qquad x = \frac{a+b+c}{3}$$

Geometrically: each term is a parabola sitting over its power line, the height at $x$ being that connection's cost. Adding the three heights gives one bigger parabola (the black curve), whose minimum — horizontal tangent — sits at the average.

The chart below draws exactly that, with illustrative line positions $a=1$, $b=4$, $c=7$, so the optimum is $x = 4$ with total cost $9 + 0 + 9 = 18$ (verified in `week01_code.py`, including a grid search).

![](../Charts/chart-squared-loss.png)

## Generalization

With $n$ power lines at $a_1, \dots, a_n$, the same derivation gives $x = \frac{a_1 + \dots + a_n}{n}$: **the value minimizing the sum of squared distances is the average**. That is the squared loss in action — it will reappear when we fit models, where the "power lines" become data points and $x$ becomes a model parameter.

> Transcript slip: the quiz answer is read as "$(x-a)^2 + (x+b)^2 + (x-c)^2$" — the middle term should be $(x-b)^2$.
