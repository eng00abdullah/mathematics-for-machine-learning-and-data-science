# 17 - Week 3 - Conclusion

End of the calculus course. The arc of the whole course:

- Derivatives in one variable.
- Gradients and derivatives in multiple variables — how to calculate them and use them to optimize.
- When things got complicated, methods to speed optimization up: gradient descent and Newton's method.
- Most importantly, applying all of it to machine learning.

This week specifically: a perceptron is linear regression ($\hat{y} = w_1x_1 + w_2x_2 + b$, squared loss) or logistic classification (add the sigmoid, use log loss), and in both cases the gradient has the clean form $-(y-\hat{y})x_i$. Stack perceptrons into layers and you get a neural network, trained by backpropagation — the chain rule with reuse. Then Newton's method as the fast alternative optimizer, which needs the second derivative in one variable and the Hessian in many, with eigenvalues telling you bowl from dome from saddle.

`week03_code.py` in this folder implements all of it in NumPy: regression and classification perceptrons, a 2-2-1 network trained by manual backpropagation on XOR (with a gradient check), Newton's method in one and two variables, the car-trip second derivative, and the Hessian eigenvalue examples.
