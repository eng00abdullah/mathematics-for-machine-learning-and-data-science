# 05 - Linear Algebra Applied I

Week 1 is about systems of linear equations and their representations: as lines in the plane, and as a matrix. It also introduces singular vs non-singular systems. This first video motivates it with the most popular application: linear regression.

Note on the approach: in ML courses Andrew sometimes says "don't worry about the math". Here it is the opposite — don't worry about the ML details. The examples give context; the goal is the math foundation.

## Linear regression with one feature

Linear regression is supervised learning: you have data with inputs and an output, and you want the relationship between them. Example from the lecture: predict a wind turbine's power output from wind speed.

Plot wind speed on the $x$-axis and power on the $y$-axis, and the data points show a clear pattern. The model is the line of best fit, assuming the relationship is linear:

$$y = mx + b$$

In ML notation this is usually written with $w$ for weight and $b$ for bias:

$$y = wx + b$$

Here $y$ is power output and $x$ is wind speed. Finding the model means finding the best $w$ and $b$. In the lecture's model, wind at 5 m/s predicts 1500 kW. The points scatter around the line, so the model is not perfect, but it is a reasonable estimate.

The chart below shows the same idea — scattered measurements, one fitted line, and the prediction at 5 m/s (points are illustrative, drawn around power $= 300 \times$ wind speed so the 5 m/s prediction is exactly 1500 kW).

![](../Charts/chart-regression-line.png)

## More features

Add temperature as a second feature and the model becomes

$$y = w_1 \cdot \text{wind speed} + w_2 \cdot \text{temperature} + b$$

Graphing that gives a plane in 3D space instead of a line. More features (pressure, humidity, ...) just add more weights. With $n$ features:

$$y = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b$$

## From one row to a system

Think of that equation as one row of a dataset: the $x$'s and $y$ are known, and the unknowns are the weights $w_1, \dots, w_n$ and the bias $b$. A dataset has many rows, so you get one equation per record. Using a superscript in parentheses for the row number — $x^{(1)}$ for the first record, $x^{(2)}$ for the second, up to $x^{(m)}$ for $m$ records (these superscripts are labels, not exponents):

$$
\begin{cases}
w_1 x_1^{(1)} + w_2 x_2^{(1)} + \dots + w_n x_n^{(1)} + b = y^{(1)} \\
w_1 x_1^{(2)} + w_2 x_2^{(2)} + \dots + w_n x_n^{(2)} + b = y^{(2)} \\
\vdots \\
w_1 x_1^{(m)} + w_2 x_2^{(m)} + \dots + w_n x_n^{(m)} + b = y^{(m)}
\end{cases}
$$

Ideally one set of weights and bias satisfies all equations at once, or at least gets as close as possible. That collection of equations is a **system of linear equations** — the main topic of this week.
