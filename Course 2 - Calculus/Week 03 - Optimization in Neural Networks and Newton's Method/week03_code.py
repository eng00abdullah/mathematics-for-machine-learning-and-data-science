"""
Week 03 - Optimization in Neural Networks and Newton's Method
NumPy demos matching the examples from the lectures.
Perceptron, neural network and Newton's method are implemented by hand.

Run:  python week03_code.py
"""

import numpy as np


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def sigmoid(z):
    # clip so sigma(-1000) does not overflow in exp
    return 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))


def log_loss(y, y_hat):
    eps = 1e-15
    y_hat = np.clip(y_hat, eps, 1 - eps)
    return -np.mean(y * np.log(y_hat) + (1 - y) * np.log(1 - y_hat))


# ----------------------------------------------------------------------
# 1. Regression perceptron: house prices (Lectures 01-03)
#    Houses: (1000 sq ft, $20,000), (2000, $30,000), (3000, $50,000),
#    with 2, 4 and 7 rooms. The model line in Lecture 02 predicts
#    $15,000, $30,000 and $45,000.
#    Work in scaled units: x = size in 1000s of sq ft, y = price in $10,000s.
# ----------------------------------------------------------------------
show("1. House-price regression perceptron (Lectures 01-03)")

size = np.array([1.0, 2.0, 3.0])          # 1000s of square feet
rooms = np.array([2.0, 4.0, 7.0])
price = np.array([2.0, 3.0, 5.0])         # $10,000s
predicted = np.array([1.5, 3.0, 4.5])     # the lecture's model line

error = price - predicted
print("actual    =", price)
print("predicted =", predicted)
print("error y - y_hat =", error)
print("per-point loss (1/2)(y - y_hat)^2 =", 0.5 * error**2)
print("mean loss =", np.mean(0.5 * error**2))

# Gradient descent on the one-feature model y_hat = w*x + b.
# dL/dw = -(y - y_hat)*x and dL/db = -(y - y_hat), averaged over the data,
# so the updates are w += alpha*mean((y - y_hat)*x), b += alpha*mean(y - y_hat).
w, b, alpha = 0.0, 0.0, 0.1
for step in range(501):
    y_hat = w * size + b
    if step in (0, 1, 10, 100, 500):
        print(f"step {step:3d}: w = {w:.4f}, b = {b:.4f}, "
              f"mean loss = {np.mean(0.5 * (price - y_hat)**2):.6f}")
    w += alpha * np.mean((price - y_hat) * size)
    b += alpha * np.mean(price - y_hat)

best = np.linalg.lstsq(np.c_[size, np.ones(3)], price, rcond=None)[0]
print("least-squares optimum: w =", round(best[0], 4), ", b =", round(best[1], 4))
print("prediction for a 2500 sq ft house ($10,000s):", round(best[0] * 2.5 + best[1], 4))


# ----------------------------------------------------------------------
# 2. The sigmoid function and its derivative (Lecture 05)
#    sigma(z) = 1 / (1 + e^-z),  sigma'(z) = sigma(z) * (1 - sigma(z))
# ----------------------------------------------------------------------
show("2. Sigmoid (Lecture 05)")

for z in (-1000.0, -2.0, 0.0, 2.0, 1000.0):
    s = sigmoid(z)
    print(f"sigma({z:g}) = {s:.6f},  sigma'({z:g}) = {s * (1 - s):.6f}")


# ----------------------------------------------------------------------
# 3. Classification perceptron: alien sentiment (Lectures 04, 06, 07)
#    x1 = number of "aack", x2 = number of "beep", y = 1 happy, 0 sad.
#    Data: (3,0)->1, (0,2)->0, (1,3)->0, (2,1)->1.
#    Log-loss gradients: dL/dw_i = -(y - y_hat)*x_i, dL/db = -(y - y_hat).
# ----------------------------------------------------------------------
show("3. Alien sentiment classification perceptron (Lectures 04, 06, 07)")

X = np.array([[3.0, 0.0], [0.0, 2.0], [1.0, 3.0], [2.0, 1.0]])
y = np.array([1.0, 0.0, 0.0, 1.0])

# Lecture 06 example, mid-training weights w1 = 4.5, w2 = 1.5, b = 2,
# sentence (x1, x2) = (1, 3) with true label y = 0 (sad).
z = 4.5 * 1 + 1.5 * 3 + 2
print(f"Lecture 06 example: z = {z}, y_hat = sigma(z) = {sigmoid(z):.6f}, "
      f"log loss (y=0) = {log_loss(0.0, sigmoid(z)):.4f}")

w = np.zeros(2)
b = 0.0
for step in range(1001):
    y_hat = sigmoid(X @ w + b)
    if step in (0, 10, 100, 1000):
        print(f"step {step:4d}: w = {np.round(w, 4)}, b = {b:.4f}, "
              f"log loss = {log_loss(y, y_hat):.6f}, y_hat = {np.round(y_hat, 4)}")
    w += 0.5 * np.mean((y - y_hat)[:, None] * X, axis=0)
    b += 0.5 * np.mean(y - y_hat)
print("accuracy at threshold 0.5:", np.mean((sigmoid(X @ w + b) > 0.5) == (y == 1)))


# ----------------------------------------------------------------------
# 4. A 2-2-1 neural network trained by backpropagation (Lectures 08-10)
#    XOR data, which no single perceptron (one straight boundary) can fit.
#    Hidden: a_i = sigma(z_i), z_i = w_1i*x1 + w_2i*x2 + b_i.
#    Output: y_hat = sigma(w1*a1 + w2*a2 + b). Log loss.
#    Gradients are the ones derived in Lecture 09, written in matrix form.
# ----------------------------------------------------------------------
show("4. Neural network on XOR, manual backpropagation (Lectures 08-10)")

X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
y = np.array([[0.0], [1.0], [1.0], [0.0]])

rng = np.random.default_rng(0)
W1 = rng.normal(size=(2, 2))       # W1[i, j] = weight from x_i to hidden unit j
b1 = rng.normal(scale=0.5, size=2)
W2 = rng.normal(size=(2, 1))
b2 = np.zeros(1)


def forward(W1, b1, W2, b2):
    a1 = sigmoid(X @ W1 + b1)
    y_hat = sigmoid(a1 @ W2 + b2)
    return a1, y_hat


# Gradient check for W1[0, 0] (this is w_11 in the lecture notation):
# analytic derivative from the chain rule vs a finite difference.
a1, y_hat = forward(W1, b1, W2, b2)
delta_out = (y_hat - y) / len(X)                    # dL/dz, averaged
delta_hidden = (delta_out @ W2.T) * a1 * (1 - a1)  # dL/dz_i
analytic = (X.T @ delta_hidden)[0, 0]
eps = 1e-6
W1_plus = W1.copy(); W1_plus[0, 0] += eps
W1_minus = W1.copy(); W1_minus[0, 0] -= eps
numeric = (log_loss(y, forward(W1_plus, b1, W2, b2)[1])
           - log_loss(y, forward(W1_minus, b1, W2, b2)[1])) / (2 * eps)
print(f"dL/dw_11 analytic = {analytic:.8f}, finite difference = {numeric:.8f}")

for step in range(3001):
    a1, y_hat = forward(W1, b1, W2, b2)
    if step in (0, 100, 1000, 3000):
        print(f"step {step:4d}: log loss = {log_loss(y, y_hat):.6f}, "
              f"y_hat = {np.round(y_hat.ravel(), 4)}")
    delta_out = (y_hat - y) / len(X)
    grad_W2 = a1.T @ delta_out
    grad_b2 = delta_out.sum(axis=0)
    delta_hidden = (delta_out @ W2.T) * a1 * (1 - a1)
    grad_W1 = X.T @ delta_hidden
    grad_b1 = delta_hidden.sum(axis=0)
    W2 -= 1.0 * grad_W2
    b2 -= 1.0 * grad_b2
    W1 -= 1.0 * grad_W1
    b1 -= 1.0 * grad_b1
print("accuracy at threshold 0.5:", np.mean((forward(W1, b1, W2, b2)[1] > 0.5) == (y == 1)))


# ----------------------------------------------------------------------
# 5. Newton's method in one variable (Lectures 11-12)
#    Root of f:        x_{k+1} = x_k - f(x_k) / f'(x_k)
#    Minimum of g:     x_{k+1} = x_k - g'(x_k) / g''(x_k)
#    Lecture 12: g(x) = e^x - ln(x), g'(x) = e^x - 1/x, g''(x) = e^x + 1/x^2,
#    minimum at the omega constant 0.567143..., starting from x0 = 0.05.
# ----------------------------------------------------------------------
show("5. Newton's method (Lectures 11-12)")

x = 2.0
for k in range(5):
    print(f"sqrt(2): x{k} = {x:.10f}")
    x = x - (x**2 - 2) / (2 * x)
print("sqrt(2) =", np.sqrt(2))

x = 0.05
for k in range(7):
    print(f"g(x) = e^x - ln(x): x{k} = {x:.6f}, g'(x{k}) = {np.exp(x) - 1 / x:.6f}")
    x = x - (np.exp(x) - 1 / x) / (np.exp(x) + 1 / x**2)
print("omega constant =", 0.5671432904097838)


# ----------------------------------------------------------------------
# 6. The second derivative: the car trip (Lecture 13)
#    t in hours, distance in km. Pieces (constant -11.25 makes them join):
#      0 to 2 min:   d = 750 t^2            v = 1500 t      a = 1500
#      2 to 5 min:   d = 50 t - 5/6         v = 50          a = 0
#      5 to 7 min:   d = -1500 t^2 + 300 t - 11.25, v = 300 - 3000 t, a = -3000
#      7 to 11 min:  d = 55/6 - 50 t        v = -50         a = 0
# ----------------------------------------------------------------------
show("6. Car trip: distance, velocity, acceleration (Lecture 13)")

for minutes in (0, 2, 5, 6, 7, 11):
    t = minutes / 60
    if minutes <= 2:
        d, v, a = 750 * t**2, 1500 * t, 1500
    elif minutes <= 5:
        d, v, a = 50 * t - 5 / 6, 50, 0
    elif minutes <= 7:
        d, v, a = -1500 * t**2 + 300 * t - 11.25, 300 - 3000 * t, -3000
    else:
        d, v, a = 55 / 6 - 50 * t, -50, 0
    print(f"t = {minutes:2d} min: distance = {d:.4f} km, velocity = {v:.1f} km/h, "
          f"acceleration = {a} km/h^2")


# ----------------------------------------------------------------------
# 7. Hessians and concavity (Lectures 14-15)
# ----------------------------------------------------------------------
show("7. Hessians and eigenvalues (Lectures 14-15)")

examples = [
    ("f = 2x^2 + 3y^2 - xy", np.array([[4.0, -1.0], [-1.0, 6.0]])),
    ("f = -2x^2 - 3y^2 - xy + 15", np.array([[-4.0, -1.0], [-1.0, -6.0]])),
    ("f = 2x^2 - 2y^2", np.array([[4.0, 0.0], [0.0, -4.0]])),
]
for name, H in examples:
    print(name)
    print("  Hessian =\n", H)
    print("  eigenvalues =", np.round(np.linalg.eigvalsh(H), 4),
          " (5 - sqrt(2) =", round(5 - np.sqrt(2), 4),
          ", 5 + sqrt(2) =", round(5 + np.sqrt(2), 4), ")")


# ----------------------------------------------------------------------
# 8. Newton's method in two variables (Lecture 16)
#    p_{k+1} = p_k - H(p_k)^-1 grad f(p_k)
#    The lecture's function is only shown on screen, so this uses a
#    similar concave-up function with minimum at (0, 0):
#    f(x, y) = 2x^2 + 3y^2 - xy + 0.1(x^4 + y^4), starting at (4, 4).
# ----------------------------------------------------------------------
show("8. Newton's method in two variables (Lecture 16)")

p = np.array([4.0, 4.0])
for k in range(6):
    x, yv = p
    f = 2 * x**2 + 3 * yv**2 - x * yv + 0.1 * (x**4 + yv**4)
    grad = np.array([4 * x - yv + 0.4 * x**3, 6 * yv - x + 0.4 * yv**3])
    H = np.array([[4 + 1.2 * x**2, -1.0], [-1.0, 6 + 1.2 * yv**2]])
    print(f"step {k}: p = ({x:.6f}, {yv:.6f}), f(p) = {f:.6g}, "
          f"|grad| = {np.linalg.norm(grad):.6g}")
    p = p - np.linalg.solve(H, grad)   # solve H d = grad instead of inverting H
