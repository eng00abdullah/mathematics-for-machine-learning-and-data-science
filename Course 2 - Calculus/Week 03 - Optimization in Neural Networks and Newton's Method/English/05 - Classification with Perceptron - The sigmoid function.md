# 05 - Classification with Perceptron - The sigmoid function

The sigmoid

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

takes the whole number line (horizontal axis) into the interval $(0, 1)$ (vertical axis), with asymptotes at 0 and 1: it never quite touches them, every output is strictly between. Landmarks:

- $\sigma(0) = \frac{1}{1 + e^{0}} = \frac12$
- $\sigma(1000)$ is very close to 1
- $\sigma(-1000)$ is very close to 0
- $\sigma(2) \approx 0.8808$ and $\sigma(-2) \approx 0.1192$ (from the code)

## The derivative is the nice part

We will differentiate this function constantly, so it matters that its derivative is simple. Write $\sigma(z) = (1 + e^{-z})^{-1}$ and use the chain rule:

$$\sigma'(z) = -1 \cdot (1 + e^{-z})^{-2} \cdot \frac{d}{dz}\left(1 + e^{-z}\right) = -(1 + e^{-z})^{-2} \cdot \left(-e^{-z}\right) = \frac{e^{-z}}{(1 + e^{-z})^2}$$

Now the trick: add and subtract 1 in the numerator, $e^{-z} = (1 + e^{-z}) - 1$, and split:

$$\sigma'(z) = \frac{1 + e^{-z}}{(1 + e^{-z})^2} - \frac{1}{(1 + e^{-z})^2} = \frac{1}{1 + e^{-z}} - \left(\frac{1}{1 + e^{-z}}\right)^2$$

Factor out $\frac{1}{1+e^{-z}}$, which is exactly $\sigma(z)$:

$$\sigma'(z) = \sigma(z)\,\big(1 - \sigma(z)\big)$$

The derivative of the sigmoid is the sigmoid times one minus the sigmoid. No exponentials left — if you already computed $\sigma(z)$ in the forward pass, the derivative is one multiplication.

The chart below shows both curves. The derivative is a bump peaking at $z = 0$ with value $\sigma(0)(1-\sigma(0)) = 0.25$, and it fades to nearly 0 in the flat tails. That fading matters later: when $\hat{y}$ is saturated near 0 or 1, gradients through the sigmoid get tiny (the vanishing gradient problem).

![](../Charts/chart-sigmoid.png)
