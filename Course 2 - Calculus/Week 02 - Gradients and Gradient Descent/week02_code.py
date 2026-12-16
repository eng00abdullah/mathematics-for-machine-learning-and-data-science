"""
Week 02 - Gradients and Gradient Descent
NumPy demos matching the examples from the lectures.

Run:  python week02_code.py
"""

import numpy as np


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------------
# 1. Partial derivatives and gradient (Lectures 02-04)
#    f(x, y) = x^2 + y^2  ->  df/dx = 2x, df/dy = 2y
#    At (2, 3) the gradient is (4, 6). At (2, 4), f = 20 and the
#    tangent plane is z = 20 + 4(x - 2) + 8(y - 4).
# ----------------------------------------------------------------------
show("1. f(x, y) = x^2 + y^2: partials, gradient, tangent plane")


def grad_f(p):
    x, y = p
    return np.array([2 * x, 2 * y], dtype=float)


for p in [(2, 3), (2, 4), (0, 0)]:
    print(f"point {p}: f = {p[0]**2 + p[1]**2}, gradient = {grad_f(p)}")
print("tangent plane at (2, 4): z = 20 + 4(x - 2) + 8(y - 4)")

# Lecture 03: f(x, y) = 3x^2 y^3 -> df/dx = 6x y^3, df/dy = 9x^2 y^2
x, y = 1.0, 2.0
print(f"\nf = 3x^2 y^3 at (1, 2): df/dx = 6xy^3 = {6*x*y**3}, "
      f"df/dy = 9x^2y^2 = {9*x**2*y**2}")


# ----------------------------------------------------------------------
# 2. Sauna temperature (Lectures 06 and 12)
#    T(x, y) = 85 - (1/90) x^2 (x - 6) y^2 (y - 6)
#    Minimum inside the room at (4, 4), T = 73.6222...
#    One gradient-descent step from (0.5, 0.6), alpha = 0.05,
#    lands at (0.5057, 0.6047), as in the lecture.
# ----------------------------------------------------------------------
show("2. Sauna: T(x, y) = 85 - (1/90) x^2(x-6) y^2(y-6)")


def sauna_T(p):
    x, y = p
    return 85 - (1 / 90) * x**2 * (x - 6) * y**2 * (y - 6)


def sauna_grad(p):
    x, y = p
    return np.array([
        -(1 / 90) * x * (3 * x - 12) * y**2 * (y - 6),
        -(1 / 90) * x**2 * (x - 6) * y * (3 * y - 12),
    ], dtype=float)


print("T(4, 4) =", round(sauna_T((4, 4)), 4), "(lecture: 73.6)")
print("gradient at (4, 4) =", sauna_grad((4, 4)))
print("T(0, 3) =", sauna_T((0, 3)), " gradient =", sauna_grad((0, 3)),
      " (whole x = 0 line is flat at 85)")

p = np.array([0.5, 0.6])
print("\nstart", p, "gradient", np.round(sauna_grad(p), 4))
p1 = p - 0.05 * sauna_grad(p)
print("after 1 step (alpha = 0.05):", np.round(p1, 4),
      "(lecture: 0.5057, 0.6047)")

p = np.array([0.5, 0.6])
for _ in range(500):
    p = p - 0.05 * sauna_grad(p)
print("after 500 steps:", np.round(p, 4), " T =", round(sauna_T(p), 4))


# ----------------------------------------------------------------------
# 3. Least squares, analytical method (Lecture 07)
#    Points (1, 2), (2, 5), (3, 3); line y = mx + b.
#    E(m, b) = (m+b-2)^2 + (2m+b-5)^2 + (3m+b-3)^2
#            = 14m^2 + 3b^2 + 12mb - 42m - 20b + 38
#    dE/dm = 28m + 12b - 42,  dE/db = 12m + 6b - 20
#    Setting both to 0 gives m = 1/2, b = 7/3, E = 4.1667.
# ----------------------------------------------------------------------
show("3. Least squares analytically: m = 1/2, b = 7/3")


def E(m, b):
    return (m + b - 2) ** 2 + (2 * m + b - 5) ** 2 + (3 * m + b - 3) ** 2


A = np.array([[28, 12], [12, 6]], dtype=float)
rhs = np.array([42, 20], dtype=float)
m_opt, b_opt = np.linalg.solve(A, rhs)
print("solving [[28, 12], [12, 6]] [m, b] = [42, 20]")
print("m =", m_opt, " b =", round(b_opt, 4), "(7/3 =", round(7 / 3, 4), ")")
print("E(1/2, 7/3) =", round(E(0.5, 7 / 3), 4), "(lecture: 4.167)")


# ----------------------------------------------------------------------
# 4. Gradient descent in one variable (Lectures 08-09)
#    f(x) = e^x - log(x), f'(x) = e^x - 1/x.
#    Minimum at the Omega constant x = 0.5671...
#    Lecture run: start x0 = 0.05, alpha = 0.005
#    -> x1 = 0.1447, x2 = 0.1735, then creeping towards 0.5671.
# ----------------------------------------------------------------------
show("4. Gradient descent on f(x) = e^x - log(x)")

x = 0.05
alpha = 0.005
print("x0 =", x)
for k in range(1, 6):
    x = x - alpha * (np.exp(x) - 1 / x)
    print(f"x{k} = {x:.4f}")

x = 0.05
for _ in range(20000):
    x = x - alpha * (np.exp(x) - 1 / x)
print("after 20000 steps x =", round(x, 4),
      " f'(x) =", round(np.exp(x) - 1 / x, 6), "(minimum 0.5671)")


# ----------------------------------------------------------------------
# 5. Learning-rate effects on f(x) = x^2 (Lecture 10)
#    Update: x <- x - alpha * 2x = (1 - 2 alpha) x, start x = 3.
#    alpha = 0.1 slow, 0.4 fast, 0.9 oscillates, 1.1 diverges.
# ----------------------------------------------------------------------
show("5. Learning rate on f(x) = x^2, start x = 3")

for alpha in [0.1, 0.4, 0.9, 1.1]:
    x = 3.0
    path = [x]
    for _ in range(6):
        x = x - alpha * 2 * x
        path.append(round(x, 3))
    print(f"alpha = {alpha}: {path}")


# ----------------------------------------------------------------------
# 6. Least squares by gradient descent (Lectures 13-14)
#    Same E(m, b) as section 3, gradient (28m + 12b - 42, 12m + 6b - 20).
#    From (0, 0) with alpha = 0.01 it reaches (0.5, 7/3).
# ----------------------------------------------------------------------
show("6. Least squares by gradient descent from (m, b) = (0, 0)")

m, b = 0.0, 0.0
alpha = 0.01
for k in range(1, 2001):
    grad_m = 28 * m + 12 * b - 42
    grad_b = 12 * m + 6 * b - 20
    m, b = m - alpha * grad_m, b - alpha * grad_b
    if k in (1, 10, 100, 2000):
        print(f"step {k:5d}: m = {m:.4f}, b = {b:.4f}, E = {E(m, b):.4f}")
print("analytical optimum: m = 0.5, b =", round(7 / 3, 4),
      ", E =", round(E(0.5, 7 / 3), 4))


# ----------------------------------------------------------------------
# 7. Least squares with many observations (Lecture 14)
#    L(m, b) = (1 / 2n) * sum_i (m x_i + b - y_i)^2
#    Gradients: dL/dm = (1/n) sum x_i (m x_i + b - y_i)
#               dL/db = (1/n) sum (m x_i + b - y_i)
#    Checked here on the three power-line points, so the optimum
#    must again be m = 1/2, b = 7/3 (the 1/2n factor does not
#    move the minimum, it only rescales the gradient).
# ----------------------------------------------------------------------
show("7. Many-observation loss L = (1/2n) sum (mx + b - y)^2")

xs = np.array([1.0, 2.0, 3.0])
ys = np.array([2.0, 5.0, 3.0])
n = len(xs)


def loss_grad(m, b):
    r = m * xs + b - ys
    return np.array([np.sum(xs * r) / n, np.sum(r) / n])


m, b = 0.0, 0.0
alpha = 0.1
for _ in range(2000):
    g = loss_grad(m, b)
    m, b = m - alpha * g[0], b - alpha * g[1]
print(f"gradient descent on L: m = {m:.4f}, b = {b:.4f}")
print("gradient at the optimum (0.5, 7/3):",
      np.round(loss_grad(0.5, 7 / 3), 10))
