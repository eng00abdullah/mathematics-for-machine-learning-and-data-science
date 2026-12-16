# 02 - Regression with a perceptron - Loss function

We need a way to score the model: how well is the line doing, and how do we improve it?

## Errors

The model line from the last video predicts $15,000, $30,000 and $45,000 for the three houses (actual: $20,000, $30,000, $50,000). It nails the second house and is close on the other two. The **error** is actual minus predicted, $y - \hat{y}$ — the vertical dashed segments in the chart in the previous note. Shorter segments mean a better model.

In scaled units ($y$ in tens of thousands of dollars):

| $y$ | $\hat{y}$ | $y - \hat{y}$ |
|---|---|---|
| 2 | 1.5 | 0.5 |
| 3 | 3.0 | 0 |
| 5 | 4.5 | 0.5 |

## Why square it

Raw errors have a sign problem: a point above the line gives a positive error, below gives negative, and adding them up can cancel to zero even for a bad model. So square the error. In machine learning we also multiply by $\tfrac12$:

$$L(y, \hat{y}) = \frac{1}{2}(y - \hat{y})^2$$

The $\tfrac12$ is cosmetic: differentiating $(y-\hat{y})^2$ brings down a factor 2, and the $\tfrac12$ cancels it, so there are fewer numbers to track. Multiplying a loss by a constant does not change where its minimum is.

> Small correction: at one point the lecture says the loss is "$\tfrac12$ times $1$ minus $\hat{y}$ squared". That "1" is a slip — it is $y$ minus $\hat{y}$, as everywhere else in the video.

For the three houses the per-point losses are $\tfrac12(0.5)^2 = 0.125$, $0$ and $0.125$, a mean loss of about $0.0833$ (in scaled units; `week03_code.py` prints these).

One thing the lecture leaves implicit: this $L$ is the loss for **one** data point. Over a dataset you add the per-point losses up or average them — same minimum either way, just a different scale for the gradient. The code in this folder uses the mean.

## The goal

Find $w_1$, $w_2$ and $b$ that minimize $L$. Last week gave us the tool for exactly this: gradient descent. Next video applies it.
