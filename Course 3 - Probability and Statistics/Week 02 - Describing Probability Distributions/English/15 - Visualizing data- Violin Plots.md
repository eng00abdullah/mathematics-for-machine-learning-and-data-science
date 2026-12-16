# 15 - Visualizing data: Violin Plots

A **violin plot** combines the last two tools: it is a KDE drawn sideways (mirrored on both sides, which gives the violin shape) with summary marks inside — typically the median or mean, the quartiles, and whisker-like extremes. The width at each height is the estimated density there, so you see the shape of the distribution and the box-plot numbers at the same time.

The chart below shows two synthetic groups: a symmetric one and a right-skewed one. In group B the fat part sits low with a long thin tail upward, and the median mark sits below the mean mark — the skew is visible before you compute anything.

![](../Charts/chart-violin.png)

Violin plots shine when comparing several groups side by side (for example a measurement across categories), where a row of box plots would hide bimodality: two humps in the violin mean two subgroups, something a box can never show.

> Note: the lecture's violin shows the mean inside; many libraries (matplotlib included) draw the median and quartiles by default. Check which mark is which before reading values off a violin plot. The shape is a KDE, so it inherits the bandwidth caveats from the previous video.
