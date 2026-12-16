# 08 - Optimization using Gradient Descent in one variable - Part 1

Exact analytical solutions get complicated fast, especially in higher dimensions. Gradient descent is the iterative alternative: start somewhere, take small improving steps, and get very close to the minimum without ever solving an equation exactly. Start with one variable.

## A function you cannot solve nicely

$$f(x) = e^x - \log x$$

Its derivative is $f'(x) = e^x - \frac{1}{x}$, since the derivative of $e^x$ is $e^x$ and the derivative of $\log x$ is $\frac{1}{x}$. Setting it to zero means solving $e^x = \frac{1}{x}$, which is genuinely hard to do analytically. The solution is $x = 0.5671\ldots$, a famous number called the Omega constant.

Hard to solve exactly should not stop us from finding the minimum approximately.

## The okay method: probe both sides

Pick a starting point. Try a small step left and a small step right. Move to whichever point has the smaller function value. Repeat. Eventually both neighbours are higher than where you stand, so you settle: maybe not exactly the minimum, but close enough.

That works, but it wastes effort guessing directions. The derivative already knows which way is downhill, and using it is the smarter method in the next video.
