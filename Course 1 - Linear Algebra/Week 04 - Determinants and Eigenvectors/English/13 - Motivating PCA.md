# Motivating PCA

Reducing 2D data to 1D means choosing a line and projecting onto it. First centre the data (subtract the mean) so it sits around the origin. Then compare candidate lines: the $x$-axis, the $y$-axis, the line $y + x = 0$ (direction $(1,-1)$), the line $2x - y = 0$ (direction $(1,2)$), and so on.

The projections are not equally good. After projecting, the points are more or less spread out along the line, and more spread means more of the original information survived. If all points land on top of each other, you have kept almost nothing.

This chart projects the same centred data in four directions and shows the spread (variance) kept each time.

![](../Charts/chart-projection-spread.png)

So the goal of PCA is precise: find the projection direction that preserves the maximum possible spread, i.e. the maximum variance, while reducing the dimension.

Why bother: smaller datasets are easier to store, compute with, and especially to visualise. With hundreds of features you cannot plot the data at all; after PCA down to 2 or 3 components, you can, and patterns often become visible.
