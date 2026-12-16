# 09 - Classification with a Neural Network - Minimizing log-loss

Training the network means computing $\partial L / \partial(\text{every weight and bias})$ and stepping each one against its gradient. The partial derivative tells you exactly which direction to move that parameter to reduce the loss. It is all chain rule — just longer chains. (The final formulas in this video are shown on screen rather than spoken; they are derived in full below.)

Notation from last video: $z_1 = w_{11}x_1 + w_{21}x_2 + b_1$, $a_1 = \sigma(z_1)$, similarly $z_2, a_2$, then $z = w_1 a_1 + w_2 a_2 + b$, $\hat{y} = \sigma(z)$, $L$ log loss.

## A hidden-layer weight: $w_{11}$

Trace how $w_{11}$ reaches $L$: $w_{11} \to z_1 \to a_1 \to z \to \hat{y} \to L$. One long chain rule:

$$\frac{\partial L}{\partial w_{11}} = \frac{\partial L}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial z} \cdot \frac{\partial z}{\partial a_1} \cdot \frac{\partial a_1}{\partial z_1} \cdot \frac{\partial z_1}{\partial w_{11}}$$

Each factor is easy on its own:

- $\dfrac{\partial z_1}{\partial w_{11}} = x_1$ (linear, $x_1$ is the constant next to $w_{11}$)
- $\dfrac{\partial a_1}{\partial z_1} = a_1(1-a_1)$ (sigmoid derivative)
- $\dfrac{\partial z}{\partial a_1} = w_1$ (linear)
- $\dfrac{\partial \hat{y}}{\partial z} = \hat{y}(1-\hat{y})$ (sigmoid derivative)
- $\dfrac{\partial L}{\partial \hat{y}} = -\dfrac{y-\hat{y}}{\hat{y}(1-\hat{y})}$ (from video 07)

The $\hat{y}(1-\hat{y})$ cancels again, leaving

$$\frac{\partial L}{\partial w_{11}} = -(y-\hat{y}) \cdot w_1 \cdot a_1(1-a_1) \cdot x_1$$

Read it: error signal $(y-\hat{y})$, passed back through the output weight $w_1$, scaled by how sensitive the hidden unit currently is, $a_1(1-a_1)$, times the input $x_1$.

## The hidden bias $b_1$, and the rest of layer 1

Same chain, last factor $\partial z_1 / \partial b_1 = 1$ instead of $x_1$:

$$\frac{\partial L}{\partial b_1} = -(y-\hat{y}) \cdot w_1 \cdot a_1(1-a_1)$$

The other hidden unit is symmetric — swap subscripts $1 \leftrightarrow 2$ (and $w_1 \to w_2$ for the output weight it feeds):

$$\frac{\partial L}{\partial w_{12}} = -(y-\hat{y}) \cdot w_2 \cdot a_2(1-a_2) \cdot x_1, \qquad \frac{\partial L}{\partial w_{21}} = -(y-\hat{y}) \cdot w_1 \cdot a_1(1-a_1) \cdot x_2$$

$$\frac{\partial L}{\partial w_{22}} = -(y-\hat{y}) \cdot w_2 \cdot a_2(1-a_2) \cdot x_2, \qquad \frac{\partial L}{\partial b_2} = -(y-\hat{y}) \cdot w_2 \cdot a_2(1-a_2)$$

## The output layer

Shorter chains — this is just the perceptron calculation from video 07 with inputs $a_1, a_2$ instead of $x_1, x_2$:

$$\frac{\partial L}{\partial w_1} = -(y-\hat{y})\,a_1, \qquad \frac{\partial L}{\partial w_2} = -(y-\hat{y})\,a_2, \qquad \frac{\partial L}{\partial b} = -(y-\hat{y})$$

## Update everything

Every parameter steps the same way, e.g.

$$w_{11} \leftarrow w_{11} - \alpha \frac{\partial L}{\partial w_{11}} = w_{11} + \alpha\,(y-\hat{y})\,w_1\,a_1(1-a_1)\,x_1$$

Do this for all nine parameters, repeat over the data, and the network trains. `week03_code.py` implements exactly these gradients in matrix form for the XOR network and checks $\partial L / \partial w_{11}$ against a finite-difference estimate: analytic $0.04010666$, numeric $0.04010666$ — the chain rule above is right.

One practical point the lecture skips: the hidden units must start with **different** random weights. If $w_{11} = w_{12}$, $w_{21} = w_{22}$ and $b_1 = b_2$, both units compute the same thing, get the same gradients, and stay identical forever — effectively one hidden unit. Random initialization breaks that symmetry.
