# 03 - Regression with a perceptron - Gradient Descent

Now minimize the loss with gradient descent. With learning rate $\alpha$, each parameter steps against its partial derivative:

$$w_1 \leftarrow w_1 - \alpha \frac{\partial L}{\partial w_1}, \qquad w_2 \leftarrow w_2 - \alpha \frac{\partial L}{\partial w_2}, \qquad b \leftarrow b - \alpha \frac{\partial L}{\partial b}$$

Start from some values, compute the three gradients, update, repeat. Each step gives a model with smaller loss; do it long enough and the weights get very good.

## The derivatives, by chain rule

Recall $\hat{y} = w_1 x_1 + w_2 x_2 + b$ and $L = \tfrac12 (y - \hat{y})^2$. $L$ depends on $w_1$ only through $\hat{y}$, so

$$\frac{\partial L}{\partial w_1} = \frac{\partial L}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial w_1}$$

and the same shape for $w_2$ and $b$. Only four pieces are needed, since $\partial L / \partial \hat{y}$ repeats three times. Breaking it up like this is much easier than differentiating the whole thing at once.

First piece, using the chain rule (the $\tfrac12$ cancels the 2, and the derivative of the inside $y - \hat{y}$ with respect to $\hat{y}$ is $-1$):

$$\frac{\partial L}{\partial \hat{y}} = -(y - \hat{y})$$

The other three are easy, because everything not containing the variable is a constant:

$$\frac{\partial \hat{y}}{\partial b} = 1, \qquad \frac{\partial \hat{y}}{\partial w_1} = x_1, \qquad \frac{\partial \hat{y}}{\partial w_2} = x_2$$

Multiply them together:

$$\frac{\partial L}{\partial b} = -(y - \hat{y}), \qquad \frac{\partial L}{\partial w_1} = -(y - \hat{y})\,x_1, \qquad \frac{\partial L}{\partial w_2} = -(y - \hat{y})\,x_2$$

## The update step

Plugging into gradient descent, the minus signs cancel:

$$w_1 \leftarrow w_1 + \alpha\,(y - \hat{y})\,x_1, \qquad w_2 \leftarrow w_2 + \alpha\,(y - \hat{y})\,x_2, \qquad b \leftarrow b + \alpha\,(y - \hat{y})$$

Read it plainly: if the prediction is too low ($y > \hat{y}$), push the weights up, more for bigger features; if too high, push them down. If the prediction is already right, nothing changes.

The chart below runs this on the three houses with the one-feature model $\hat{y} = wx + b$ (scaled units, starting at $w = b = 0$, $\alpha = 0.1$, gradients averaged over the three points). The line swings toward the data and the mean loss falls from $6.33$ to $0.0278$ in 500 steps, landing at $w \approx 1.4997$, $b \approx 0.3340$ — essentially the least-squares optimum $w = 1.5$, $b = \tfrac13$.

![](../Charts/chart-loss-descent.png)

That is regression training done: perceptron, loss, chain rule, gradient descent. Classification next, with one extra ingredient.
