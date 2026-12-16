# 19 - Joint Distribution (Continuous)

Continuous variables get a joint **density** $f_{XY}(x, y)$ instead of a table: a surface over the plane, where probability is volume under the surface over a region, just as it was area under the curve for one variable.

The lecture's example: 1000 customers, $X$ = waiting time before the call is picked up (0 to 10 minutes), $Y$ = satisfaction rating (0 to 10, continuous). The joint picture — scatter, heatmap, or 3D surface, three views of the same thing — has its mass in two corners: short wait with high rating, and long wait (or no answer) with low rating. That corner pattern is the relationship between the variables, visible before any number is computed.

The mean of each variable is computed from its own distribution:

$$E[X] = 4.903 \text{ minutes}, \qquad E[Y] = 5.280$$

The point $(4.903, 5.280)$ is the balance point of the whole 2D dataset. Variances via $\mathrm{Var} = E[X^2] - E[X]^2$:

$$\mathrm{Var}(X) = 32.561 - 4.903^2 \approx 8.526, \qquad \mathrm{Var}(Y) = 38.037 - 5.280^2 \approx 10.163$$

so $\sigma_X \approx 2.92$ minutes and $\sigma_Y \approx 3.19$ rating points.

What these numbers still do not capture is the corner pattern — that long waits go with low ratings. Measuring that relationship is the job of covariance, coming in videos 22-23.

> Small corrections: the variance formula is spoken once as "$E(X)^2 - E(X)^2$"; it is $E[X^2] - E[X]^2$. Also, plugging the read-out rounded inputs into the formula gives 8.522 and 10.159 rather than 8.526 and 10.163 — the difference is rounding in the inputs, verified in `week02_code.py`.
