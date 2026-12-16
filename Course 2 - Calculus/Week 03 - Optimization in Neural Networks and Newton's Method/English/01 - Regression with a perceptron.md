# 01 - Regression with a perceptron

Week 3 is about neural networks: what they are, how to train them with gradient descent, and an alternative optimizer, Newton's method. The fundamental unit is the **perceptron** — and you have already seen one, because linear regression is a perceptron.

## House prices

The running example: predict a house price from its size. Three houses:

| Size (sq ft) | Price |
|---|---|
| 1000 | $20,000 |
| 2000 | $30,000 |
| 3000 | $50,000 |

With more houses plotted, the points roughly form a line, and the goal is the best line through them to predict prices. That is the one-feature version. Add a second feature, the number of rooms (2, 4 and 7 for the three houses), and now both features affect the output. With 10 or 100 features it gets worse — this is where the perceptron comes in.

## The perceptron

Inputs $x_1$ (size) and $x_2$ (rooms) go into a summation, and out comes the prediction $\hat{y}$. With 100 inputs it would just be $x_1$ to $x_{100}$.

```text
x1 ──(w1)──┐
           ├──► sum + b ──► y_hat
x2 ──(w2)──┘
```

Inside the sum, each feature is multiplied by a **weight** that says how important it is: if size matters much more than rooms, $w_1$ is bigger than $w_2$. Then a **bias** $b$ is added:

$$\hat{y} = w_1 x_1 + w_2 x_2 + b$$

There is no activation function in this model (that comes with classification), so the output is just this sum. The whole job is to find the best $w_1$, $w_2$ and $b$ — the ones whose predictions land closest to the actual prices over the whole dataset.

The chart below shows the three houses (size in thousands of square feet, price in tens of thousands of dollars) and a model line through them. The dashed segments are the errors, which the next video turns into a loss function.

![](../Charts/chart-regression-fit.png)

To find the best weights, we need a number that says how far the predictions are from the real prices, and then minimize it. That number is the **loss function**, next video.
