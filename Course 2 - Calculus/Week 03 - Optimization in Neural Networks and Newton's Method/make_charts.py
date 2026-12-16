"""
Week 03 charts. Run from anywhere:
    python make_charts.py
PNGs are written into the Charts/ folder next to this file.
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CHARTS = os.path.join(HERE, "Charts")
os.makedirs(CHARTS, exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 150,
    "font.size": 10,
    "axes.grid": True,
    "grid.alpha": 0.3,
})

BLUE, ORANGE, GREEN, RED = "#2b6cb0", "#dd6b20", "#2f855a", "#c53030"


def save(fig, name):
    path = os.path.join(CHARTS, name)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))


# ----------------------------------------------------------------------
# 01: house prices and the lecture's model line.
# Data (size in 1000 sq ft, price in $10,000): (1, 2), (2, 3), (3, 5).
# Model predictions from Lecture 02: 1.5, 3.0, 4.5 (line y = 1.5x).
# Dashed segments are the errors y - y_hat.
# ----------------------------------------------------------------------
def chart_regression_fit():
    size = np.array([1.0, 2.0, 3.0])
    price = np.array([2.0, 3.0, 5.0])
    predicted = np.array([1.5, 3.0, 4.5])

    fig, ax = plt.subplots(figsize=(6, 4))
    xs = np.linspace(0, 3.6, 50)
    ax.plot(xs, 1.5 * xs, color=ORANGE, lw=2, label="model line: $\\hat{y} = 1.5x$")
    for x, y, yh in zip(size, price, predicted):
        ax.plot([x, x], [yh, y], color=RED, ls="--", lw=1.5)
    ax.scatter(size, price, color=BLUE, s=60, zorder=4, label="actual houses")
    ax.scatter(size, predicted, color=ORANGE, s=45, zorder=4, label="predictions")
    ax.annotate("error = 0.5", (1, 1.75), xytext=(1.25, 1.1), color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlabel("size (1000 sq ft)")
    ax.set_ylabel("price ($10,000)")
    ax.set_title("Regression perceptron: houses, model line, errors")
    ax.legend(loc="upper left", fontsize=8)
    save(fig, "chart-regression-fit.png")


# ----------------------------------------------------------------------
# 03: gradient descent on the house data (same run as week03_code.py):
# w, b start at 0, alpha = 0.1, mean half-squared loss.
# ----------------------------------------------------------------------
def chart_loss_descent():
    size = np.array([1.0, 2.0, 3.0])
    price = np.array([2.0, 3.0, 5.0])
    w, b, alpha = 0.0, 0.0, 0.1
    losses, lines = [], {}
    for step in range(501):
        y_hat = w * size + b
        losses.append(np.mean(0.5 * (price - y_hat) ** 2))
        if step in (0, 1, 10, 500):
            lines[step] = (w, b)
        w += alpha * np.mean((price - y_hat) * size)
        b += alpha * np.mean(price - y_hat)

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
    ax = axes[0]
    xs = np.linspace(0, 3.6, 50)
    for step, (lw, lb) in lines.items():
        ax.plot(xs, lw * xs + lb, lw=1.8, label=f"step {step}")
    ax.scatter(size, price, color=BLUE, s=55, zorder=4)
    ax.set_xlabel("size (1000 sq ft)")
    ax.set_ylabel("price ($10,000)")
    ax.set_title("The line improving")
    ax.legend(fontsize=8)

    ax = axes[1]
    ax.plot(losses, color=ORANGE, lw=2)
    ax.set_yscale("log")
    ax.set_xlabel("gradient descent step")
    ax.set_ylabel("mean loss $\\frac{1}{2}(y-\\hat{y})^2$ (log scale)")
    ax.set_title("Loss going down: 6.33 to 0.0278")
    save(fig, "chart-loss-descent.png")


# ----------------------------------------------------------------------
# 04: alien sentiment points and the trained perceptron boundary.
# Same training as week03_code.py (1000 steps, alpha = 0.5, from w = 0, b = 0).
# ----------------------------------------------------------------------
def chart_classification_boundary():
    X = np.array([[3.0, 0.0], [0.0, 2.0], [1.0, 3.0], [2.0, 1.0]])
    y = np.array([1.0, 0.0, 0.0, 1.0])
    w, b = np.zeros(2), 0.0
    for _ in range(1000):
        y_hat = sigmoid(X @ w + b)
        w += 0.5 * np.mean((y - y_hat)[:, None] * X, axis=0)
        b += 0.5 * np.mean(y - y_hat)

    gx, gy = np.meshgrid(np.linspace(-0.6, 3.8, 200), np.linspace(-0.6, 3.8, 200))
    prob = sigmoid(w[0] * gx + w[1] * gy + b)

    fig, ax = plt.subplots(figsize=(6, 4.4))
    ax.contourf(gx, gy, prob, levels=[0, 0.5, 1], colors=["#ebf4ff", "#fff5eb"])
    ax.contour(gx, gy, prob, levels=[0.5], colors=[RED], linewidths=2)
    ax.scatter(X[y == 1, 0], X[y == 1, 1], color=ORANGE, s=90, zorder=5, label="happy (y=1)")
    ax.scatter(X[y == 0, 0], X[y == 0, 1], color=BLUE, s=90, marker="s", zorder=5,
               label="sad (y=0)")
    for (x1, x2) in X:
        ax.annotate(f"({x1:g}, {x2:g})", (x1, x2), xytext=(6, 6),
                    textcoords="offset points", fontsize=9)
    ax.set_xlabel('times "aack" appears ($x_1$)')
    ax.set_ylabel('times "beep" appears ($x_2$)')
    ax.set_title("Classification perceptron: one straight boundary")
    ax.legend(loc="upper right", fontsize=8)
    save(fig, "chart-classification-boundary.png")


# ----------------------------------------------------------------------
# 05: sigmoid and its derivative sigma(1 - sigma), max 0.25 at z = 0.
# ----------------------------------------------------------------------
def chart_sigmoid():
    z = np.linspace(-6, 6, 300)
    s = sigmoid(z)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(z, s, color=BLUE, lw=2.5, label="$\\sigma(z) = 1/(1+e^{-z})$")
    ax.plot(z, s * (1 - s), color=ORANGE, lw=2, label="$\\sigma'(z) = \\sigma(z)(1-\\sigma(z))$")
    ax.axhline(0.5, color="gray", lw=1, ls="--")
    ax.axhline(1, color="gray", lw=1, ls=":")
    ax.axhline(0, color="gray", lw=1, ls=":")
    ax.scatter([0], [0.5], color=RED, s=60, zorder=5)
    ax.annotate("$\\sigma(0) = 0.5$", (0, 0.5), xytext=(1.2, 0.62), color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.scatter([0], [0.25], color=ORANGE, s=60, zorder=5)
    ax.annotate("max derivative 0.25", (0, 0.25), xytext=(-5.6, 0.32), color=ORANGE,
                arrowprops=dict(arrowstyle="->", color=ORANGE))
    ax.set_xlabel("z")
    ax.set_ylabel("output")
    ax.set_title("Sigmoid squashes the number line into (0, 1)")
    ax.legend(loc="lower right", fontsize=9)
    save(fig, "chart-sigmoid.png")


# ----------------------------------------------------------------------
# 06: log loss as a function of y_hat, for y = 1 and y = 0.
# ----------------------------------------------------------------------
def chart_log_loss():
    yh = np.linspace(0.01, 0.99, 300)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(yh, -np.log(yh), color=ORANGE, lw=2.5, label="y = 1 (happy): $-\\log \\hat{y}$")
    ax.plot(yh, -np.log(1 - yh), color=BLUE, lw=2.5, label="y = 0 (sad): $-\\log(1-\\hat{y})$")
    ax.scatter([0.5], [np.log(2)], color=RED, s=60, zorder=5)
    ax.annotate("$\\hat{y}=0.5$: loss $= \\log 2 \\approx 0.69$",
                (0.5, np.log(2)), xytext=(0.18, 2.6), color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlabel("prediction $\\hat{y}$")
    ax.set_ylabel("log loss")
    ax.set_ylim(0, 4.8)
    ax.set_title("Log loss punishes confident wrong answers")
    ax.legend(fontsize=9)
    save(fig, "chart-log-loss.png")


# ----------------------------------------------------------------------
# 08: the 2-2-1 network on XOR (same training as week03_code.py).
# Left: curved decision boundary. Right: log loss over training.
# ----------------------------------------------------------------------
def chart_neural_network():
    X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
    y = np.array([[0.0], [1.0], [1.0], [0.0]])
    rng = np.random.default_rng(0)
    W1 = rng.normal(size=(2, 2))
    b1 = rng.normal(scale=0.5, size=2)
    W2 = rng.normal(size=(2, 1))
    b2 = np.zeros(1)
    losses = []
    for _ in range(3001):
        a1 = sigmoid(X @ W1 + b1)
        y_hat = sigmoid(a1 @ W2 + b2)
        losses.append(-np.mean(y * np.log(y_hat) + (1 - y) * np.log(1 - y_hat)))
        delta_out = (y_hat - y) / len(X)
        grad_W2 = a1.T @ delta_out
        grad_b2 = delta_out.sum(axis=0)
        delta_hidden = (delta_out @ W2.T) * a1 * (1 - a1)
        grad_W1 = X.T @ delta_hidden
        grad_b1 = delta_hidden.sum(axis=0)
        W2 -= grad_W2
        b2 -= grad_b2
        W1 -= grad_W1
        b1 -= grad_b1

    gx, gy = np.meshgrid(np.linspace(-0.4, 1.4, 200), np.linspace(-0.4, 1.4, 200))
    grid = np.c_[gx.ravel(), gy.ravel()]
    prob = sigmoid(sigmoid(grid @ W1 + b1) @ W2 + b2).reshape(gx.shape)

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    ax.contourf(gx, gy, prob, levels=[0, 0.5, 1], colors=["#ebf4ff", "#fff5eb"])
    ax.contour(gx, gy, prob, levels=[0.5], colors=[RED], linewidths=2)
    ax.scatter(X[y.ravel() == 1, 0], X[y.ravel() == 1, 1], color=ORANGE, s=90,
               zorder=5, label="y = 1")
    ax.scatter(X[y.ravel() == 0, 0], X[y.ravel() == 0, 1], color=BLUE, s=90,
               marker="s", zorder=5, label="y = 0")
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_title("XOR: boundary is no longer a line")
    ax.legend(fontsize=8)

    ax = axes[1]
    ax.plot(losses, color=ORANGE, lw=2)
    ax.set_yscale("log")
    ax.set_xlabel("training step")
    ax.set_ylabel("log loss (log scale)")
    ax.set_title("Backpropagation training: 0.86 to 0.004")
    save(fig, "chart-neural-network.png")


# ----------------------------------------------------------------------
# 11: Newton's method finding the root of f(x) = x^2 - 2 from x0 = 2.
# Tangents at x0, x1, x2 hitting the x-axis at x1, x2, x3.
# ----------------------------------------------------------------------
def chart_newton_tangents():
    f = lambda x: x**2 - 2
    fp = lambda x: 2 * x
    xs = [2.0]
    for _ in range(3):
        xs.append(xs[-1] - f(xs[-1]) / fp(xs[-1]))

    fig, ax = plt.subplots(figsize=(6, 4.2))
    grid = np.linspace(0.8, 2.3, 200)
    ax.plot(grid, f(grid), color=BLUE, lw=2.5, label="$f(x) = x^2 - 2$")
    ax.axhline(0, color="gray", lw=1)
    for k in range(3):
        x0, x1 = xs[k], xs[k + 1]
        tx = np.array([x1 - 0.08, x0 + 0.08])
        ax.plot(tx, f(x0) + fp(x0) * (tx - x0), color=ORANGE, lw=1.6, ls="--")
        ax.scatter([x0], [f(x0)], color=RED, s=50, zorder=5)
        ax.scatter([x1], [0], color=GREEN, s=50, zorder=5)
        ax.annotate(f"$x_{k}$", (x0, f(x0)), xytext=(6, 6), textcoords="offset points")
        ax.annotate(f"$x_{k+1}$", (x1, 0), xytext=(-4, -16), textcoords="offset points")
    ax.scatter([np.sqrt(2)], [0], color=RED, marker="*", s=180, zorder=6)
    ax.annotate("$\\sqrt{2}$", (np.sqrt(2), 0), xytext=(8, 10), textcoords="offset points",
                color=RED)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Newton's method: follow the tangent to the axis")
    ax.legend(fontsize=9)
    save(fig, "chart-newton-tangents.png")


# ----------------------------------------------------------------------
# 12: Lecture 12 example. g(x) = e^x - ln(x), minimum at omega = 0.5671.
# Newton iterates from x0 = 0.05: 0.0972, 0.1832, 0.3205, 0.4773, 0.5578, 0.5671.
# ----------------------------------------------------------------------
def chart_newton_example():
    g = lambda x: np.exp(x) - np.log(x)
    gp = lambda x: np.exp(x) - 1 / x
    gpp = lambda x: np.exp(x) + 1 / x**2
    xs = [0.05]
    for _ in range(6):
        xs.append(xs[-1] - gp(xs[-1]) / gpp(xs[-1]))

    fig, ax = plt.subplots(figsize=(6, 4.2))
    grid = np.linspace(0.03, 1.3, 300)
    ax.plot(grid, g(grid), color=BLUE, lw=2.5, label="$g(x) = e^x - \\ln x$")
    ax.scatter(xs, g(np.array(xs)), color=RED, s=45, zorder=5)
    for k, x in enumerate(xs):
        ax.annotate(f"$x_{k}$", (x, g(x)), xytext=(5, 5), textcoords="offset points",
                    fontsize=9)
    ax.axvline(0.5671432904097838, color=GREEN, ls="--", lw=1.6)
    ax.annotate("minimum at $\\omega \\approx 0.5671$", (0.5671, 3.4),
                xytext=(0.72, 3.6), color=GREEN,
                arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.set_xlabel("x")
    ax.set_ylabel("g(x)")
    ax.set_ylim(1.2, 4.2)
    ax.set_title("Newton iterates walking down to the minimum")
    ax.legend(fontsize=9)
    save(fig, "chart-newton-example.png")


# ----------------------------------------------------------------------
# 13: the car trip - distance, velocity, acceleration over 11 minutes.
# Pieces from Lecture 13 (t in hours in the formulas, minutes on the axis).
# ----------------------------------------------------------------------
def chart_second_derivative():
    minutes = np.linspace(0, 11, 600)
    t = minutes / 60
    d = np.piecewise(t,
                     [t <= 2 / 60, (t > 2 / 60) & (t <= 5 / 60),
                      (t > 5 / 60) & (t <= 7 / 60), t > 7 / 60],
                     [lambda t: 750 * t**2,
                      lambda t: 50 * t - 5 / 6,
                      lambda t: -1500 * t**2 + 300 * t - 11.25,
                      lambda t: 55 / 6 - 50 * t])
    v = np.piecewise(t,
                     [t <= 2 / 60, (t > 2 / 60) & (t <= 5 / 60),
                      (t > 5 / 60) & (t <= 7 / 60), t > 7 / 60],
                     [lambda t: 1500 * t, 50.0,
                      lambda t: 300 - 3000 * t, -50.0])
    a = np.piecewise(t,
                     [t <= 2 / 60, (t > 2 / 60) & (t <= 5 / 60),
                      (t > 5 / 60) & (t <= 7 / 60), t > 7 / 60],
                     [1500.0, 0.0, -3000.0, 0.0])

    fig, axes = plt.subplots(3, 1, figsize=(7, 6), sharex=True)
    axes[0].plot(minutes, d, color=BLUE, lw=2.5)
    axes[0].scatter([6], [3.75], color=RED, s=55, zorder=5)
    axes[0].annotate("farthest point: 3.75 km at 6 min", (6, 3.75),
                     xytext=(6.4, 3.45), color=RED,
                     arrowprops=dict(arrowstyle="->", color=RED))
    axes[0].set_ylabel("distance (km)")
    axes[0].set_title("Distance, velocity, acceleration: each is the derivative of the one above")
    axes[1].plot(minutes, v, color=ORANGE, lw=2.5)
    axes[1].axhline(0, color="gray", lw=1)
    axes[1].set_ylabel("velocity (km/h)")
    axes[2].plot(minutes, a, color=GREEN, lw=2.5)
    axes[2].axhline(0, color="gray", lw=1)
    axes[2].set_ylabel("acceleration (km/h$^2$)")
    axes[2].set_xlabel("time (minutes)")
    save(fig, "chart-second-derivative.png")


# ----------------------------------------------------------------------
# 15: the three Hessian shapes from Lecture 15, as contours.
# Bowl: 2x^2 + 3y^2 - xy (eig 3.59, 6.41). Dome: -2x^2 - 3y^2 - xy + 15
# (eig -6.41, -3.59). Saddle: 2x^2 - 2y^2 (eig -4, 4).
# ----------------------------------------------------------------------
def chart_hessian_shapes():
    gx, gy = np.meshgrid(np.linspace(-2, 2, 200), np.linspace(-2, 2, 200))
    panels = [
        ("Bowl: minimum\n$2x^2+3y^2-xy$\neigenvalues 3.59, 6.41",
         2 * gx**2 + 3 * gy**2 - gx * gy),
        ("Dome: maximum\n$-2x^2-3y^2-xy+15$\neigenvalues -6.41, -3.59",
         -2 * gx**2 - 3 * gy**2 - gx * gy + 15),
        ("Saddle: neither\n$2x^2-2y^2$\neigenvalues -4, 4",
         2 * gx**2 - 2 * gy**2),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
    for ax, (title, z) in zip(axes, panels):
        ax.contour(gx, gy, z, levels=12, cmap="viridis")
        ax.scatter([0], [0], color=RED, s=55, zorder=5)
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title(title, fontsize=10)
        ax.set_aspect("equal")
    save(fig, "chart-hessian-shapes.png")


# ----------------------------------------------------------------------
# 16: Newton's method in two variables on
# f(x, y) = 2x^2 + 3y^2 - xy + 0.1(x^4 + y^4), from (4, 4).
# (The lecture's own function is only shown on screen; see the note.)
# ----------------------------------------------------------------------
def chart_newton_2var():
    gx, gy = np.meshgrid(np.linspace(-1, 4.6, 220), np.linspace(-1, 4.6, 220))
    z = 2 * gx**2 + 3 * gy**2 - gx * gy + 0.1 * (gx**4 + gy**4)

    p = np.array([4.0, 4.0])
    points = [p.copy()]
    for _ in range(5):
        x, y = p
        grad = np.array([4 * x - y + 0.4 * x**3, 6 * y - x + 0.4 * y**3])
        H = np.array([[4 + 1.2 * x**2, -1.0], [-1.0, 6 + 1.2 * y**2]])
        p = p - np.linalg.solve(H, grad)
        points.append(p.copy())
    points = np.array(points)

    fig, ax = plt.subplots(figsize=(6, 4.6))
    ax.contour(gx, gy, z, levels=[0.01, 0.1, 0.5, 1, 3, 10, 25, 60, 115],
               cmap="viridis")
    ax.plot(points[:, 0], points[:, 1], color=RED, lw=2, marker="o", ms=6, zorder=5)
    for k, (x, y) in enumerate(points):
        ax.annotate(f"$p_{k}$", (x, y), xytext=(7, 7), textcoords="offset points")
    ax.scatter([0], [0], color=RED, marker="*", s=200, zorder=6)
    ax.annotate("minimum (0, 0)", (0, 0), xytext=(0.5, -0.75), color=RED)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Newton steps in two variables: (4, 4) to (0, 0) in 5 steps")
    save(fig, "chart-newton-2var.png")


if __name__ == "__main__":
    chart_regression_fit()
    chart_loss_descent()
    chart_classification_boundary()
    chart_sigmoid()
    chart_log_loss()
    chart_neural_network()
    chart_newton_tangents()
    chart_newton_example()
    chart_second_derivative()
    chart_hessian_shapes()
    chart_newton_2var()
