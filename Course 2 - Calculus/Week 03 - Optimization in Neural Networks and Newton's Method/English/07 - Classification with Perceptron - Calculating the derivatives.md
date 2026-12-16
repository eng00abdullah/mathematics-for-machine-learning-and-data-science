# 07 - Classification with Perceptron - Calculating the derivatives

We need $\partial L / \partial w_1$, $\partial L / \partial w_2$ and $\partial L / \partial b$ for the classification perceptron: $z = w_1 x_1 + w_2 x_2 + b$, $\hat{y} = \sigma(z)$, $L$ the log loss.

## Chain rule setup

$w_1$ affects $L$ only through $\hat{y}$, so

$$\frac{\partial L}{\partial w_1} = \frac{\partial L}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial w_1}$$

and likewise for $w_2$ and $b$. Again only four pieces: $\partial L / \partial \hat{y}$ (shared) and the three $\partial \hat{y} / \partial(\cdot)$.

## Piece 1: derivative of log loss

$$L = -\big[\, y \log \hat{y} + (1-y) \log(1-\hat{y}) \,\big]$$

Since $\frac{d}{d\hat{y}} \log \hat{y} = \frac{1}{\hat{y}}$ and $\frac{d}{d\hat{y}} \log(1-\hat{y}) = \frac{-1}{1-\hat{y}}$:

$$\frac{\partial L}{\partial \hat{y}} = -\frac{y}{\hat{y}} + \frac{1-y}{1-\hat{y}} = \frac{\hat{y} - y}{\hat{y}(1-\hat{y})} = -\frac{y - \hat{y}}{\hat{y}(1-\hat{y})}$$

(The lecture's spoken algebra here is garbled — "that $y$ minus $\hat{y}$ in the denominator" — but this is the correct simplification; the two terms combine over the common denominator $\hat{y}(1-\hat{y})$.)

## Pieces 2–4: derivative through the sigmoid

Using $\sigma'(z) = \sigma(z)(1-\sigma(z)) = \hat{y}(1-\hat{y})$ and $\partial z / \partial w_1 = x_1$:

$$\frac{\partial \hat{y}}{\partial w_1} = \hat{y}(1-\hat{y})\,x_1, \qquad \frac{\partial \hat{y}}{\partial w_2} = \hat{y}(1-\hat{y})\,x_2, \qquad \frac{\partial \hat{y}}{\partial b} = \hat{y}(1-\hat{y})$$

## The cancellation

Multiply the pieces. The $\hat{y}(1-\hat{y})$ in the numerator cancels the one in the denominator:

$$\frac{\partial L}{\partial w_1} = -(y - \hat{y})\,x_1, \qquad \frac{\partial L}{\partial w_2} = -(y - \hat{y})\,x_2, \qquad \frac{\partial L}{\partial b} = -(y - \hat{y})$$

Exactly the same form as regression with squared loss. That is the conspiracy the lecture promised: log loss plus sigmoid gives the cleanest possible gradient. It also reads well: if $y$ and $\hat{y}$ are close, the gradient is small and little changes; if the prediction is badly wrong, the gradient is large and the weights move a lot.

## Update step

$$w_1 \leftarrow w_1 + \alpha\,(y - \hat{y})\,x_1, \qquad w_2 \leftarrow w_2 + \alpha\,(y - \hat{y})\,x_2, \qquad b \leftarrow b + \alpha\,(y - \hat{y})$$

Iterate and you get good weights. In `week03_code.py`, starting from $w = 0$, $b = 0$ with $\alpha = 0.5$ on the four alien sentences, the log loss falls from $0.693$ (all predictions $0.5$) to $0.00186$ after 1000 steps, with $w \approx (4.36, -3.61)$, $b \approx 0.373$ and all four sentences classified correctly. The positive $w_1$ says "aack" pushes toward happy; the negative $w_2$ says "beep" pushes toward sad, as expected.
