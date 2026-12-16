# 06 - Classification with Perceptron - Gradient Descent

Back to the alien perceptron. Take the sentence "aack beep beep beep": $x_1 = 1$, $x_2 = 3$, true label $y = 0$ (sad). Suppose mid-training the weights are $w_1 = 4.5$, $w_2 = 1.5$, $b = 2$. Then

$$z = 4.5 \cdot 1 + 1.5 \cdot 3 + 2 = 11, \qquad \hat{y} = \sigma(11) \approx 0.99998$$

The model is almost certain the sentence is happy, and it is wrong. We need a loss that says so, loudly, and gradients to fix the weights.

## Log loss

Squared error would work after a fashion, but for classification the right loss is the **log loss** (the formula is only shown on screen in the lecture; here it is):

$$L(y, \hat{y}) = -\Big[\, y \log \hat{y} + (1 - y) \log (1 - \hat{y}) \,\Big]$$

Only one term survives for each label:

- If $y = 1$: $L = -\log \hat{y}$, small when $\hat{y}$ is near 1, huge when $\hat{y}$ is near 0.
- If $y = 0$: $L = -\log(1 - \hat{y})$, small when $\hat{y}$ is near 0, huge when $\hat{y}$ is near 1.

For the example above, $L = -\log(1 - 0.99998) \approx 11.0$ — a big loss for a confident wrong answer, exactly what we want. (Nice coincidence: for very wrong predictions the log loss is roughly $|z|$.)

You have seen this function before: it is the loss from the coin example earlier in the course (find the coin that best explains 7 heads and 3 tails in 10 flips). That is not an accident. Classification is probabilistic — $\hat{y} = 0.8$ means "80% probability happy" — and log loss is the loss that probability gives you.

The chart below plots log loss against $\hat{y}$ for both labels. Note how it explodes at the wrong end and is gentle at the right end, and that guessing $\hat{y} = 0.5$ costs $\log 2 \approx 0.69$ either way.

![](../Charts/chart-log-loss.png)

## Gradient descent, same as before

The goal is unchanged: find $w_1, w_2, b$ minimizing $L$, by gradient descent:

$$w_1 \leftarrow w_1 - \alpha \frac{\partial L}{\partial w_1}, \qquad w_2 \leftarrow w_2 - \alpha \frac{\partial L}{\partial w_2}, \qquad b \leftarrow b - \alpha \frac{\partial L}{\partial b}$$

Start from arbitrary (random) weights, compute the partial derivatives, update, repeat. The next video computes those derivatives — and the sigmoid and log loss turn out to conspire to make them very simple.
