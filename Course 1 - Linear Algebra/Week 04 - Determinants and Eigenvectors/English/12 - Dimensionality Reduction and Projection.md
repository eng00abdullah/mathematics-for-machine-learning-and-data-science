# Dimensionality Reduction and Projection

PCA reduces the number of columns (features) of a dataset while keeping the same number of rows (observations) and losing as little information as possible. Just deleting columns also reduces dimensions, but throws away everything those columns knew. Projection is the smarter way: move the data points into a lower-dimensional space.

## Projecting onto a line

Project points onto the line $y = x$, which is the span of $(1,1)$. Points move perpendicularly onto the line, and after that each point needs only one number: its distance along the line from the origin.

For the point $(1,1)$, already on the line, that distance is $\sqrt{2} \approx 1.4142$. Notice $\sqrt{2} = \frac{1+1}{\sqrt{2}}$: the numerator is the dot product with $(1,1)$, and dividing by $\sqrt{2} = \|(1,1)\|$ corrects the overshoot. In other words, use the unit vector $u = \frac{(1,1)}{\sqrt{2}}$ and the projected coordinate is just the dot product with $u$.

For the second lecture point $(1.2, 1.6)$: $\frac{1.2 + 1.6}{\sqrt{2}} \approx 1.9799$. The four lecture points end up as the single column $1.4142,\ 1.9799,\ -0.2121,\ -1.344$ instead of a two-column table.

This chart shows the first two points projecting perpendicularly onto the line $y = x$.

![](../Charts/chart-projection-line.png)

## The general formula

To project a data matrix $A$ ($r$ rows, $c$ columns) onto directions $v_1, \dots, v_k$, build the matrix $V$ whose columns are those directions scaled to unit length, $v_i / \|v_i\|$. Then

$$A_p = A V$$

$A_p$ has $r$ rows and $k$ columns: same observations, fewer features. Projecting onto two vectors is projecting onto the plane they span.

> Note: the lecture says the columns of $V$ are the vectors "scaled by their norm". It should be divided by their norm, so each column has length 1. Multiplying by the norm would stretch instead of normalising.

The remaining question is which directions to project onto. That is what PCA answers.
