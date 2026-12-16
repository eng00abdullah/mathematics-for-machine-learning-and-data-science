# Practice Questions - Week 02

Try each one before opening the answer.

**Q1.** For $f(x, y) = x^2 + y^2$, what are the two partial derivatives, and what do they mean geometrically?

<details>
<summary>Answer</summary>

$\frac{\partial f}{\partial x} = 2x$ and $\frac{\partial f}{\partial y} = 2y$. Each is the slope of the tangent line in one slice of the surface: fix $y$ and differentiate in $x$, or fix $x$ and differentiate in $y$. Together they describe the tangent plane.
</details>

**Q2.** Find both partial derivatives of $f(x, y) = 3x^2y^3$.

<details>
<summary>Answer</summary>

Treat $y$ as constant: $\frac{\partial f}{\partial x} = 3 \cdot 2x \cdot y^3 = 6xy^3$. Treat $x$ as constant: $\frac{\partial f}{\partial y} = 3x^2 \cdot 3y^2 = 9x^2y^2$.
</details>

**Q3.** Find the gradient of $f(x, y) = x^2 + y^2$ at $(2, 3)$, and the tangent plane at $(2, 4)$.

<details>
<summary>Answer</summary>

$\nabla f = (2x, 2y)$, so at $(2, 3)$ it is $(4, 6)$. At $(2, 4)$: $f = 20$, partials $4$ and $8$, tangent plane $z = 20 + 4(x - 2) + 8(y - 4)$.
</details>

**Q4.** A function has 17 variables. How many partial derivatives does it have, and how many entries does its gradient have?

<details>
<summary>Answer</summary>

17 partial derivatives, one per variable, and the gradient is a vector of 17 entries.
</details>

**Q5.** Find the minimum of $f(x, y) = x^2 + y^2$ using partial derivatives. What is the tangent plane there?

<details>
<summary>Answer</summary>

Set $2x = 0$ and $2y = 0$, so $(x, y) = (0, 0)$. The tangent plane there is parallel to the floor ($z = 0$), which is true at every local minimum and maximum.
</details>

**Q6.** For the sauna $T(x, y) = 85 - \frac{1}{90}x^2(x-6)y^2(y-6)$, write down both partial derivatives.

<details>
<summary>Answer</summary>

$\frac{\partial T}{\partial x} = -\frac{1}{90}x(3x - 12)y^2(y - 6)$ and $\frac{\partial T}{\partial y} = -\frac{1}{90}x^2(x - 6)y(3y - 12)$. Each comes from differentiating $x^2(x-6) = x^3 - 6x^2$ to $x(3x - 12)$, and the same in $y$, treating the other variable as constant.
</details>

**Q7.** Setting the sauna partial derivatives to zero gives many candidates. Which point is the coldest in the $5 \times 5$ room, what is its temperature, and why are the candidates with $x = 0$ or $y = 0$ rejected?

<details>
<summary>Answer</summary>

The minimum is $(4, 4)$ with $T = 73.62$ (lecture rounds to $73.6$). Candidates with a coordinate of $6$ are outside the room. Where $x = 0$ or $y = 0$ the temperature is $85$, the hot value (in fact the whole edge is flat at $85$), so they are not the minimum.
</details>

**Q8.** For the power lines $(1, 2)$, $(2, 5)$, $(3, 3)$ and line $y = mx + b$, write the cost $E(m, b)$, expand it, and give both partial derivatives.

<details>
<summary>Answer</summary>

$E(m, b) = (m + b - 2)^2 + (2m + b - 5)^2 + (3m + b - 3)^2 = 14m^2 + 3b^2 + 12mb - 42m - 20b + 38$. Partials: $\frac{\partial E}{\partial m} = 28m + 12b - 42$ and $\frac{\partial E}{\partial b} = 12m + 6b - 20$.
</details>

**Q9.** Solve $\nabla E = 0$ from Q8 and state the best line and minimum cost. What is this problem called in machine learning?

<details>
<summary>Answer</summary>

$28m + 12b = 42$ and $12m + 6b = 20$. Double the second and subtract: $4m - 2 = 0$, so $m = \frac{1}{2}$, then $b = \frac{7}{3}$. Best line $y = \frac{1}{2}x + \frac{7}{3}$, minimum cost $E = 4.167$. It is linear regression (least squares).
</details>

**Q10.** Why is $f(x) = e^x - \log x$ a good advertisement for gradient descent? Where is its minimum?

<details>
<summary>Answer</summary>

$f'(x) = e^x - \frac{1}{x}$, and solving $f'(x) = 0$ means solving $e^x = \frac{1}{x}$, which is hard analytically. The minimum is at $x = 0.5671\ldots$, the Omega constant. Gradient descent finds it approximately without ever solving that equation; it only evaluates $f'$ at each step.
</details>

**Q11.** Write the gradient descent update in one variable and in two variables. Why the minus sign, and what does $\alpha$ do?

<details>
<summary>Answer</summary>

One variable: $x_k = x_{k-1} - \alpha f'(x_{k-1})$. Two variables: $(x_k, y_k) = (x_{k-1}, y_{k-1}) - \alpha \nabla f(x_{k-1}, y_{k-1})$. The gradient points uphill (steepest ascent), so subtracting it steps downhill. $\alpha$, the learning rate, scales the step so a steep slope does not cause a huge overshooting jump.
</details>

**Q12.** Gradient descent on $f(x) = e^x - \log x$ starts at $x_0 = 0.05$ with $\alpha = 0.005$. Compute $x_1$ (calculator allowed) and say roughly where the iterates end up.

<details>
<summary>Answer</summary>

$f'(0.05) = e^{0.05} - \frac{1}{0.05} \approx 1.0513 - 20 = -18.9487$. Then $x_1 = 0.05 - 0.005 \cdot (-18.9487) \approx 0.1447$. Next $x_2 \approx 0.1735$, and the iterates creep towards the minimum at $0.5671$.
</details>

**Q13.** What goes wrong with a learning rate that is too large, and one that is too small? Give the $f(x) = x^2$, start $x = 3$ behaviour for $\alpha = 0.1$, $0.4$, $0.9$, $1.1$.

<details>
<summary>Answer</summary>

Too large overshoots and may never settle; too small crawls and may never arrive. For $x \leftarrow x - 2\alpha x$ from $x = 3$: $\alpha = 0.1$ gives $3, 2.4, 1.92, \ldots$ (slow); $\alpha = 0.4$ gives $3, 0.6, 0.12, \ldots$ (fast); $\alpha = 0.9$ oscillates $3, -2.4, 1.92, \ldots$; $\alpha = 1.1$ diverges $3, -3.6, 4.32, \ldots$
</details>

**Q14.** One gradient descent step in the sauna from $(0.5, 0.6)$ with $\alpha = 0.05$ lands at $(0.5057, 0.6047)$. Then: for $n$ observations, write the least-squares cost $L(m, b)$, explain the $\frac{1}{2n}$, and say how gradient descent can still get trapped and what the practical fix is.

<details>
<summary>Answer</summary>

The gradient at $(0.5, 0.6)$ is about $(-0.1134, -0.0935)$, so subtracting $0.05$ times it moves both coordinates up slightly, towards $(4, 4)$. For $n$ points, $L(m, b) = \frac{1}{2n}\sum_{i=1}^{n}(mx_i + b - y_i)^2$: dividing by $n$ averages the loss, and the $2$ cancels the $2$ from differentiating the square; scaling the cost does not move the minimum. Gradient descent can get trapped in a local minimum instead of the global one; the practical fix is many runs from different starting points and keeping the best, with no guarantee.
</details>
