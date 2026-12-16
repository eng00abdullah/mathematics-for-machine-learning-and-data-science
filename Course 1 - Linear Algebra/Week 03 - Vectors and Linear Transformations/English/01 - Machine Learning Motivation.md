# Machine Learning Motivation

Week 3 is about vectors and matrices and what you can do with them: size and direction of a vector, adding and multiplying them, and the inverse of a matrix. The big new idea is the linear transformation, which is a way to *see* a matrix as something that moves points around in the plane.

Before the definitions, the lecture shows where this shows up in machine learning.

## Linear regression is a system of equations

A dataset has features $x_1, x_2, \dots, x_n$ and many examples, so the features form a matrix $X$ (one row per example) and the targets form a vector $y$. Linear regression picks weights $w_1, \dots, w_n$ and a bias $b$ so that, roughly,

$$\hat{y} = Xw + b$$

That is the same shape as the equation of a line, just with matrices and vectors instead of single numbers. Real datasets usually cannot be solved exactly like the systems from Week 2, so ML solves it iteratively and then predicts $\hat{y}$ for new $x$ values.

> Small note: the transcript says "linear aggression" a few times. That is just the captions mishearing **linear regression**. Also, whether it is $Xw$ or $w^TX$ depends on how you lay out the vectors — the lecturer says not to worry about the transpose yet, and he is right, the idea is what matters here.

## A neural network is layers of linear models

Linear models are not enough when the relationship between features and target is nonlinear. A neural network handles that, and under the hood it is mostly a big collection of linear models.

Each neuron in a layer takes all the inputs, multiplies them by its own weights, adds its own bias, and passes the result through an activation function:

$$a = \text{activation}(Wx + b)$$

The outputs $a$ of one layer become the inputs of the next layer, and the same thing repeats with new weights and biases. The superscript in $W^{[1]}, a^{[1]}, W^{[2]}, a^{[2]}$ just says which layer we are in.

This picture shows the layers: every neuron receives all outputs of the layer before it.

![](../Charts/chart-neural-layers.png)

So the whole network is: multiply by a matrix, add a bias, apply an activation, repeat. That is why vectors, matrices, and later tensors (higher-dimensional matrices) are everywhere in ML — they are how we write down a whole layer in one line instead of writing thousands of separate equations.

## What to take from this video

- A dataset is a matrix, targets and weights are vectors.
- A neural network layer is $Wx + b$ plus an activation function.
- This week gives the operations behind that: dot product, matrix multiplication, inverse, and linear transformations.
