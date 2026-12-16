# Cheat Sheet - Week 03: Optimization in Neural Networks and Newton's Method

## Perceptron

$$z = w_1 x_1 + w_2 x_2 + b$$

| Task | Output | Loss |
|---|---|---|
| Regression | $\hat{y} = z$ | $L = \frac12 (y-\hat{y})^2$ |
| Classification | $\hat{y} = \sigma(z)$ | $L = -\big[y\log\hat{y} + (1-y)\log(1-\hat{y})\big]$ |

Weights = importance of each feature (negative = inverse correlation), $b$ = bias. Dataset loss = sum or mean of per-point losses.

## Sigmoid

$$\sigma(z) = \frac{1}{1+e^{-z}}, \qquad \sigma'(z) = \sigma(z)\big(1-\sigma(z)\big)$$

$\sigma(0) = 0.5$, $\sigma(2) \approx 0.8808$, $\sigma(-2) \approx 0.1192$, max derivative $0.25$ at $z=0$, derivative $\approx 0$ in the tails (vanishing gradient).

## Gradients (the clean form, both tasks)

$$\frac{\partial L}{\partial w_i} = -(y-\hat{y})\,x_i, \qquad \frac{\partial L}{\partial b} = -(y-\hat{y})$$

Update: $w_i \leftarrow w_i + \alpha\,(y-\hat{y})\,x_i$, $b \leftarrow b + \alpha\,(y-\hat{y})$. For classification this comes from $\frac{\partial L}{\partial \hat{y}} = -\frac{y-\hat{y}}{\hat{y}(1-\hat{y})}$ cancelling $\hat{y}(1-\hat{y})$ from the sigmoid derivative.

## Neural network (2-2-1)

$$z_i = w_{1i}x_1 + w_{2i}x_2 + b_i, \quad a_i = \sigma(z_i) \ (i=1,2), \qquad z = w_1a_1 + w_2a_2 + b, \quad \hat{y} = \sigma(z)$$

$$\frac{\partial L}{\partial w_1} = -(y-\hat{y})a_1, \quad \frac{\partial L}{\partial b} = -(y-\hat{y}), \quad \frac{\partial L}{\partial w_{11}} = -(y-\hat{y})\,w_1\,a_1(1-a_1)\,x_1, \quad \frac{\partial L}{\partial b_1} = -(y-\hat{y})\,w_1\,a_1(1-a_1)$$

(others by swapping subscripts). **Backpropagation** = chain rule from the output backwards, reusing stored derivatives. Initialize hidden units with different random weights or they stay identical forever.

## Newton's method

Root of $f$: $\;x_{k+1} = x_k - \dfrac{f(x_k)}{f'(x_k)}$. Minimum of $g$: $\;x_{k+1} = x_k - \dfrac{g'(x_k)}{g''(x_k)}$ (zeros of $g'$ are the candidates).

Many variables: $\;\mathbf{p}_{k+1} = \mathbf{p}_k - H(\mathbf{p}_k)^{-1}\nabla f(\mathbf{p}_k)$ — in code solve $H\mathbf{d} = \nabla f$, do not invert. Fast (error roughly squares near the answer; exact in one step on a quadratic) but can diverge, explode if the derivative/Hessian is near-singular, and land on a max or saddle. Expensive for huge $n$, which is why deep learning uses gradient descent.

## Second derivative and Hessian

$f'$: increasing/decreasing. $f''$: concave up ($>0$, convex) / concave down ($<0$). At $f'(x)=0$: $f''>0$ local min, $f''<0$ local max, $f''=0$ inconclusive.

$$H = \begin{pmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{pmatrix}, \qquad f_{xy} = f_{yx} \text{ (symmetric)}$$

At $\nabla f = 0$, by eigenvalues of $H$: all $>0$ positive definite, bowl, local min; all $<0$ negative definite, dome, local max; mixed signs saddle point; any $=0$ inconclusive.

## Numbers to remember from the lectures

- Houses: $(1000, \$20k), (2000, \$30k), (3000, \$50k)$, rooms $2,4,7$; model predicts $\$15k, \$30k, \$45k$. Best one-feature line (scaled): $w = 1.5$, $b = \frac13$.
- Alien data: $(3,0)$ happy, $(0,2)$ sad, $(1,3)$ sad, $(2,1)$ happy. Trained: $w \approx (4.36, -3.61)$, $b \approx 0.373$, log loss $0.00186$.
- Mid-training example: $w_1=4.5, w_2=1.5, b=2$, $x=(1,3)$, $y=0$ gives $z=11$, $\hat{y} \approx 0.99998$, log loss $\approx 11.0$.
- Newton on $g(x) = e^x - \ln x$ from $x_0 = 0.05$: $0.0972, 0.1832, 0.3205, 0.4773, 0.5578, 0.5671$ (omega constant $0.567143$).
- Hessian example $f = 2x^2+3y^2-xy$: $H = \begin{pmatrix}4&-1\\-1&6\end{pmatrix}$, eigenvalues $5\pm\sqrt2 \approx 6.41, 3.59$.
- Car: farthest $3.75$ km at 6 min, home at 11 min; accelerations $1500$, $0$, $-3000$, $0$ km/h².
