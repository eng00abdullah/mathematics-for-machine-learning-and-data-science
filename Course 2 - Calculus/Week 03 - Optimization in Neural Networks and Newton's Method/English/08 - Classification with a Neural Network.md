# 08 - Classification with a Neural Network

A **neural network** is perceptrons organized in layers, outputs of one layer feeding the next. Training is still gradient descent on the log loss — just with many more derivatives, one per weight and bias.

## Why one perceptron is not enough

The alien perceptron draws one straight boundary between happy and sad. Real language is more complicated than that; it needs more complex boundaries. So use several perceptrons: two in a first layer (call them red and green), whose outputs feed a third perceptron (purple). Bigger networks stack many such layers; here we do two layers so the math stays manageable.

```text
x1 ──┬──► [red:   z1, a1] ──┐
     │                      ├──► [purple: z, y_hat]
x2 ──┴──► [green: z2, a2] ──┘
```

## The math, node by node

Red node, with weights $w_{11}, w_{21}$ and bias $b_1$:

$$z_1 = w_{11} x_1 + w_{21} x_2 + b_1, \qquad a_1 = \sigma(z_1)$$

Green node, with weights $w_{12}, w_{22}$ and bias $b_2$:

$$z_2 = w_{12} x_1 + w_{22} x_2 + b_2, \qquad a_2 = \sigma(z_2)$$

Purple node takes $a_1, a_2$ as its inputs, with weights $w_1, w_2$ and bias $b$:

$$z = w_1 a_1 + w_2 a_2 + b, \qquad \hat{y} = \sigma(z)$$

This is a network of depth 2: an input layer ($x_1, x_2$), one **hidden layer** ($a_1, a_2$ — "hidden" because we never observe what they should be), and an output layer ($\hat{y}$). Note the subscript convention: in $w_{11}$ the first index is the input, the second is which hidden unit it feeds. The output weights $w_1, w_2$ reuse the same letters as before, which is a little confusing — keep track of which layer you are in.

Since this is classification, the error is still the log loss:

$$L(y, \hat{y}) = -\big[\, y \log \hat{y} + (1-y) \log(1-\hat{y}) \,\big]$$

> Correction: the lecture speaks this formula as "negative logarithm of $\hat{y}$ minus $1$ minus $\hat{y}$ logarithm of one minus $\hat{y}$", which drops the $y$ and $(1-y)$ factors. The formula above is the correct one, as in video 06.

## What the extra layer buys

Each hidden unit draws its own straight boundary; the output unit combines them, so the overall boundary can bend. The chart below shows a 2-2-1 network (same shape as the lecture's) trained on XOR — $(0,0)$ and $(1,1)$ are class 0, $(0,1)$ and $(1,0)$ are class 1 — which no single straight line can separate. The trained boundary is a band between two lines, and the log loss falls from $0.86$ to $0.004$ over 3000 steps (`week03_code.py`, manual backpropagation, no libraries doing the derivatives).

![](../Charts/chart-neural-network.png)

Next: how to get the gradient with respect to every weight in this network.
