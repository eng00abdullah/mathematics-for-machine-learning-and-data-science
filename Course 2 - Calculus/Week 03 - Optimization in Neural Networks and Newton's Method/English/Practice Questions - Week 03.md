# Practice Questions - Week 03

Try each one before opening the answer.

**Q1.** A regression perceptron has $w_1 = 2$, $w_2 = -1$, $b = 3$. What does it predict for $x_1 = 4$, $x_2 = 5$? What does the negative weight mean?

<details>
<summary>Answer</summary>

$\hat{y} = 2\cdot4 + (-1)\cdot5 + 3 = 6$. The negative $w_2$ means increasing $x_2$ decreases the prediction — feature 2 is inversely correlated with the output.
</details>

**Q2.** Compute the regression loss $\frac12(y-\hat{y})^2$ for (a) $y = 10$, $\hat{y} = 7$ and (b) $y = 10$, $\hat{y} = 13$. Why are they equal, and why do we not just use $y - \hat{y}$ as the loss?

<details>
<summary>Answer</summary>

Both are $\frac12(3)^2 = 4.5$. Squaring removes the sign: over- and under-predicting by 3 are equally bad. Raw errors $+3$ and $-3$ would cancel if added over a dataset, making a bad model look perfect.
</details>

**Q3.** Regression perceptron, one data point $x_1 = 2$, $x_2 = -1$, $y = 5$. Current parameters $w_1 = w_2 = 1$, $b = 2$. Compute $\hat{y}$, the three gradients, and one gradient descent step with $\alpha = 0.1$. Check the new prediction.

<details>
<summary>Answer</summary>

$\hat{y} = 2 - 1 + 2 = 3$, so $y - \hat{y} = 2$. Gradients: $\partial L/\partial w_1 = -2\cdot2 = -4$, $\partial L/\partial w_2 = -2\cdot(-1) = 2$, $\partial L/\partial b = -2$. Updates $w_i \leftarrow w_i + \alpha(y-\hat{y})x_i$: $w_1 = 1.4$, $w_2 = 0.8$, $b = 2.2$. New prediction: $1.4\cdot2 + 0.8\cdot(-1) + 2.2 = 4.2$, closer to $5$.
</details>

**Q4.** Compute $\sigma(0)$, $\sigma(\ln 3)$, and $\sigma'(\ln 3)$.

<details>
<summary>Answer</summary>

$\sigma(0) = \frac{1}{1+1} = 0.5$. $\sigma(\ln 3) = \frac{1}{1+e^{-\ln 3}} = \frac{1}{1+1/3} = 0.75$. $\sigma'(\ln 3) = 0.75 \times 0.25 = 0.1875$.
</details>

**Q5.** Compute the log loss when $\hat{y} = 0.8$ and (a) $y = 1$, (b) $y = 0$. Which is the confident wrong answer?

<details>
<summary>Answer</summary>

(a) $-\log 0.8 \approx 0.223$. (b) $-\log(1-0.8) = -\log 0.2 \approx 1.609$. Case (b): the model said 80% happy but the label is sad, so it is punished much more.
</details>

**Q6.** Classification perceptron, $y = 0$, $\hat{y} = 0.9$, $x_1 = 1$, $x_2 = 3$. Compute the gradients and say how $w_1, w_2, b$ move in a gradient descent step.

<details>
<summary>Answer</summary>

$y - \hat{y} = -0.9$. $\partial L/\partial w_1 = 0.9$, $\partial L/\partial w_2 = 2.7$, $\partial L/\partial b = 0.9$. Gradient descent subtracts $\alpha$ times these, so all three decrease — $w_2$ most, since $x_2$ is biggest — pushing $z$ and $\hat{y}$ down toward the true label 0.
</details>

**Q7.** In video 07 the gradient ended up identical in form to regression, $-(y-\hat{y})x_i$, even though the loss and output are completely different. Where did the extra factors go?

<details>
<summary>Answer</summary>

$\partial L/\partial\hat{y} = -(y-\hat{y})/\big(\hat{y}(1-\hat{y})\big)$ has $\hat{y}(1-\hat{y})$ in the denominator, and differentiating through the sigmoid multiplies by $\sigma'(z) = \hat{y}(1-\hat{y})$. They cancel exactly. Log loss and sigmoid are a matched pair.
</details>

**Q8.** A 2-2-1 network: $x_1 = 1$, $x_2 = 0$; hidden weights $w_{11}=1$, $w_{21}=-1$, $b_1=-1$ and $w_{12}=0$, $w_{22}=2$, $b_2=0$; output weights $w_1=2$, $w_2=-2$, $b=0$. Compute $a_1$, $a_2$, $\hat{y}$. Then, for $y = 1$, compute $\partial L/\partial w_{11}$.

<details>
<summary>Answer</summary>

$z_1 = 1 - 0 - 1 = 0$, so $a_1 = 0.5$. $z_2 = 0 + 0 + 0 = 0$, so $a_2 = 0.5$. $z = 2(0.5) - 2(0.5) + 0 = 0$, so $\hat{y} = 0.5$. Then $\partial L/\partial w_{11} = -(y-\hat{y})\,w_1\,a_1(1-a_1)\,x_1 = -(0.5)(2)(0.25)(1) = -0.25$. Gradient descent will increase $w_{11}$.
</details>

**Q9.** Use one Newton step to approximate $\sqrt{9}$ starting from $x_0 = 4$ (root of $f(x) = x^2 - 9$), then one more step.

<details>
<summary>Answer</summary>

$x_1 = 4 - \frac{16-9}{8} = 4 - 0.875 = 3.125$. $x_2 = 3.125 - \frac{3.125^2-9}{2\cdot3.125} = 3.125 - \frac{0.765625}{6.25} = 3.125 - 0.1225 = 3.0025$. Already within $0.0025$ of the true root $3$.
</details>

**Q10.** Minimize $g(x) = x^2 - 4x + 7$ with Newton's method starting at $x_0 = 0$. How many steps to reach the minimum, and why so few?

<details>
<summary>Answer</summary>

$g'(x) = 2x - 4$, $g''(x) = 2$. $x_1 = 0 - \frac{-4}{2} = 2$, which is exactly the minimum. One step: Newton is exact in one step on any quadratic, because the tangent model of $g'$ is the function itself.
</details>

**Q11.** For $f(x) = x^3 - 3x$, find the critical points and classify each with the second derivative test.

<details>
<summary>Answer</summary>

$f'(x) = 3x^2 - 3 = 0$ at $x = \pm1$. $f''(x) = 6x$: at $x = 1$, $f'' = 6 > 0$, local minimum ($f(1) = -2$); at $x = -1$, $f'' = -6 < 0$, local maximum ($f(-1) = 2$).
</details>

**Q12.** For $f(x,y) = x^2 + 4y^2 + 2xy$, compute the gradient, the Hessian, its eigenvalues, and classify the critical point.

<details>
<summary>Answer</summary>

$\nabla f = (2x + 2y,\ 2x + 8y)$, zero only at $(0,0)$. $H = \begin{pmatrix} 2 & 2 \\ 2 & 8 \end{pmatrix}$. Eigenvalues: $\lambda^2 - 10\lambda + 12 = 0$, so $\lambda = 5 \pm \sqrt{13} \approx 8.61$ and $1.39$. Both positive — positive definite, bowl, $(0,0)$ is a local (in fact global) minimum.
</details>

**Q13.** $f(x,y) = x^2 - y^2$. Classify $(0,0)$ using the Hessian, then take one Newton step from $(1,1)$. Where do you land, and what does that warn you about?

<details>
<summary>Answer</summary>

$H = \begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$, eigenvalues $2$ and $-2$: mixed signs, saddle point. Newton from $(1,1)$: $\nabla f = (2, -2)$, $H^{-1}\nabla f = (1, 1)$, so $\mathbf{p}_1 = (1,1) - (1,1) = (0,0)$. Newton converged in one step — to a saddle, not a minimum. It finds critical points; checking what kind is your job.
</details>

**Q14.** Take one Newton step for $f(x,y) = 2x^2 + 3y^2 - xy$ starting at $(4,4)$. Compare with the lecture's example, which needed 8 steps from $(4,4)$ — what does the difference tell you about the lecture's function?

<details>
<summary>Answer</summary>

$\nabla f = (4x - y,\ 6y - x) = (12, 20)$ at $(4,4)$; $H = \begin{pmatrix} 4 & -1 \\ -1 & 6 \end{pmatrix}$, $H^{-1} = \frac{1}{23}\begin{pmatrix} 6 & 1 \\ 1 & 4 \end{pmatrix}$. Step: $H^{-1}\nabla f = \frac{1}{23}(92, 92) = (4,4)$, so $\mathbf{p}_1 = (0,0)$ — done in one step, because $f$ is quadratic. The lecture's function took 8 steps, so it was not quadratic (it had higher-order terms, only shown on screen).
</details>
