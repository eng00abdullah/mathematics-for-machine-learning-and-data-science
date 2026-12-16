# 18 - Joint Distribution (Discrete) - Part 2

Two dice examples, one independent and one not.

## Independent dice

$X$ = first die, $Y$ = second die, both uniform on 1 to 6. Independence means the joint PMF factors:

$$p_{XY}(x, y) = p_X(x)\, p_Y(y) = \frac16 \cdot \frac16 = \frac{1}{36}$$

for every pair — for example $P(X=2, Y=5) = 1/36$. The joint table is completely flat: 36 cells of $1/36$.

## First die and the sum

Now $X$ = first die and $Y$ = sum of both dice, so $Y$ ranges from 2 to 12 with the triangular PMF $1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$ over 36 (7 is most likely at $6/36$, 2 and 12 least at $1/36$).

The joint table is no longer flat. Each cell $(x, y)$ with $y - x$ between 1 and 6 (the second die showing $y - x$) has probability $1/36$, and every other cell is 0. For example:

- $P(X=3, Y=7) = 1/36$: first die 3, second die 4.
- $P(X=1, Y=1) = 0$: impossible, the second die cannot show 0.

So dependence shows up in the joint table as structure: allowed combinations form a diagonal band, impossible ones are exactly zero. In the independent case there is no structure at all. Comparing a joint table against the product of its marginals is precisely how you test independence — which is where the next videos go.
