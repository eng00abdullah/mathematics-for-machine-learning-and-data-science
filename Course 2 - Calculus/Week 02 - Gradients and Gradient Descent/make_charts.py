"""
Week 02 charts. Run from anywhere:
    python make_charts.py
PNGs are written into the Charts/ folder next to this file.
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401  (registers 3d projection)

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


# ----------------------------------------------------------------------
# 01: tangent plane to f(x, y) = x^2 + y^2 at (2, 4).
#     f = 20, partials 4 and 8, plane z = 20 + 4(x-2) + 8(y-4).
# ----------------------------------------------------------------------
def chart_tangent_plane():
    x = np.linspace(-1, 4, 40)
    y = np.linspace(0, 6, 40)
    X, Y = np.meshgrid(x, y)
    Z = X**2 + Y**2
    fig = plt.figure(figsize=(6.5, 4.8))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(X, Y, Z, color=BLUE, alpha=0.35, edgecolor="none")
    xp = np.linspace(0.5, 3.5, 10)
    yp = np.linspace(2.5, 5.5, 10)
    XP, YP = np.meshgrid(xp, yp)
    ax.plot_surface(XP, YP, 20 + 4 * (XP - 2) + 8 * (YP - 4),
                    color=ORANGE, alpha=0.55, edgecolor="none")
    ax.scatter([2], [4], [20], color=RED, s=55)
    ax.text(2, 4, 23, "(2, 4, 20)", color=RED)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("f(x, y)")
    ax.set_title("Tangent plane to f(x, y) = x^2 + y^2 at (2, 4)\n"
                 "z = 20 + 4(x - 2) + 8(y - 4)")
    ax.view_init(elev=22, azim=-55)
    save(fig, "chart-tangent-plane.png")


# ----------------------------------------------------------------------
# 02: slicing f(x, y) = x^2 + y^2. Fix y = 4: parabola x^2 + 16,
#     slope 2x. Fix x = 2: parabola 4 + y^2, slope 2y.
# ----------------------------------------------------------------------
def chart_partial_slices():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    x = np.linspace(-3, 4, 200)
    axes[0].plot(x, x**2 + 16, color=BLUE, lw=2, label="f(x, 4) = x^2 + 16")
    axes[0].plot(x, 20 + 4 * (x - 2), color=RED, lw=1.5, ls="--",
                 label="tangent at x = 2, slope df/dx = 4")
    axes[0].scatter([2], [20], color=RED, zorder=5)
    axes[0].set_xlabel("x  (y fixed at 4)")
    axes[0].set_ylabel("f")
    axes[0].set_title("Slice y = 4: partial derivative in x")
    axes[0].legend(fontsize=8)

    y = np.linspace(-1, 6, 200)
    axes[1].plot(y, 4 + y**2, color=GREEN, lw=2, label="f(2, y) = 4 + y^2")
    axes[1].plot(y, 20 + 8 * (y - 4), color=RED, lw=1.5, ls="--",
                 label="tangent at y = 4, slope df/dy = 8")
    axes[1].scatter([4], [20], color=RED, zorder=5)
    axes[1].set_xlabel("y  (x fixed at 2)")
    axes[1].set_ylabel("f")
    axes[1].set_title("Slice x = 2: partial derivative in y")
    axes[1].legend(fontsize=8)
    for ax in axes:
        ax.set_ylim(0, 38)
    fig.tight_layout()
    save(fig, "chart-partial-derivative-slices.png")


# ----------------------------------------------------------------------
# 04: gradient of f(x, y) = x^2 + y^2 on contour circles.
#     Gradient (2x, 2y) points straight outwards, uphill;
#     at (2, 3) it is (4, 6).
# ----------------------------------------------------------------------
def chart_gradient_contours():
    x = np.linspace(-4, 4, 200)
    X, Y = np.meshgrid(x, x)
    fig, ax = plt.subplots(figsize=(5.6, 5))
    cs = ax.contour(X, Y, X**2 + Y**2, levels=[1, 4, 9, 13, 16],
                    colors=BLUE, alpha=0.6)
    ax.clabel(cs, fontsize=8)
    pts = [(2, 3), (-2, 1), (1, -2), (-1.5, -1.5)]
    for px, py in pts:
        ax.annotate("", xy=(px + 0.18 * 2 * px, py + 0.18 * 2 * py),
                    xytext=(px, py),
                    arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2))
        ax.scatter([px], [py], color=RED, s=30, zorder=5)
    ax.annotate("gradient at (2, 3) = (4, 6)", (2, 3), xytext=(0.2, 3.5),
                color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    ax.scatter([0], [0], color=GREEN, s=60, zorder=5)
    ax.text(0.15, -0.45, "minimum (0, 0)", color=GREEN)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Gradient of x^2 + y^2 points uphill, across the contours")
    ax.set_aspect("equal")
    save(fig, "chart-gradient-contours.png")


# ----------------------------------------------------------------------
# 05: minimum = flat tangent. Left f(x) = x^2, slope 0 at x = 0.
#     Right contours of x^2 + y^2, both partials 0 at (0, 0).
# ----------------------------------------------------------------------
def chart_gradient_zero():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    x = np.linspace(-2.5, 2.5, 200)
    axes[0].plot(x, x**2, color=BLUE, lw=2, label="f(x) = x^2")
    axes[0].plot(x, np.zeros_like(x), color=RED, lw=1.5, ls="--",
                 label="tangent at x = 0, slope 0")
    axes[0].scatter([0], [0], color=RED, zorder=5)
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("f(x)")
    axes[0].set_title("One variable: f'(x) = 2x = 0 at x = 0")
    axes[0].legend(fontsize=8)

    g = np.linspace(-2.5, 2.5, 200)
    X, Y = np.meshgrid(g, g)
    cs = axes[1].contour(X, Y, X**2 + Y**2, levels=[0.5, 1, 2, 4],
                         colors=BLUE, alpha=0.7)
    axes[1].clabel(cs, fontsize=8)
    axes[1].scatter([0], [0], color=RED, s=55, zorder=5)
    axes[1].annotate("(0, 0): df/dx = 0 and df/dy = 0\n"
                     "tangent plane parallel to the floor",
                     (0, 0), xytext=(-2.4, 1.7), color=RED)
    axes[1].set_xlabel("x")
    axes[1].set_ylabel("y")
    axes[1].set_title("Two variables: both partials 0")
    axes[1].set_aspect("equal")
    fig.tight_layout()
    save(fig, "chart-gradient-zero-minimum.png")


# ----------------------------------------------------------------------
# 06: sauna temperature T(x, y) = 85 - (1/90) x^2(x-6) y^2(y-6)
#     over the 5 x 5 room. Coldest point (4, 4), T = 73.62.
# ----------------------------------------------------------------------
def sauna_T(X, Y):
    return 85 - (1 / 90) * X**2 * (X - 6) * Y**2 * (Y - 6)


def sauna_grad(p):
    x, y = p
    return np.array([
        -(1 / 90) * x * (3 * x - 12) * y**2 * (y - 6),
        -(1 / 90) * x**2 * (x - 6) * y * (3 * y - 12),
    ])


def chart_sauna():
    g = np.linspace(0, 5, 200)
    X, Y = np.meshgrid(g, g)
    fig, ax = plt.subplots(figsize=(5.8, 5))
    cf = ax.contourf(X, Y, sauna_T(X, Y), levels=18, cmap="coolwarm")
    fig.colorbar(cf, ax=ax, label="temperature T(x, y)")
    ax.scatter([4], [4], color=BLUE, s=70, zorder=5, edgecolor="white")
    ax.annotate("coldest point (4, 4)\nT = 73.62", (4, 4), xytext=(2.2, 4.35),
                color=BLUE, arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Sauna temperature over the 5 x 5 room")
    ax.set_aspect("equal")
    save(fig, "chart-sauna-temperature.png")


# ----------------------------------------------------------------------
# 07: least-squares line through (1, 2), (2, 5), (3, 3):
#     y = 0.5x + 7/3, squared vertical residuals sum to 4.167.
# ----------------------------------------------------------------------
def chart_least_squares_line():
    pts = np.array([[1, 2], [2, 5], [3, 3]], dtype=float)
    fig, ax = plt.subplots(figsize=(6, 4.4))
    xs = np.linspace(0, 4, 100)
    ax.plot(xs, 0.5 * xs + 7 / 3, color=ORANGE, lw=2,
            label="best line y = 0.5x + 7/3")
    for px, py in pts:
        fit = 0.5 * px + 7 / 3
        ax.plot([px, px], [py, fit], color=RED, lw=1.5, ls="--")
        ax.scatter([px], [fit], color=ORANGE, s=35, zorder=5)
    ax.scatter(pts[:, 0], pts[:, 1], color=BLUE, s=65, zorder=6,
               label="power lines (1, 2), (2, 5), (3, 3)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Least squares: squared vertical gaps sum to E = 4.167")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, "chart-least-squares-line.png")


# ----------------------------------------------------------------------
# 09: gradient descent on f(x) = e^x - log(x), start 0.05,
#     alpha = 0.005 (lecture values). First steps 0.1447, 0.1735;
#     minimum at x = 0.5671 (Omega constant).
# ----------------------------------------------------------------------
def chart_gd_1d():
    x = np.linspace(0.03, 1.6, 300)
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    ax.plot(x, np.exp(x) - np.log(x), color=BLUE, lw=2,
            label="f(x) = e^x - log(x)")
    xk, path = 0.05, [0.05]
    for _ in range(400):
        xk = xk - 0.005 * (np.exp(xk) - 1 / xk)
        path.append(xk)
    path = np.array(path)
    show_idx = [0, 1, 2, 3, 5, 10, 20, 50, 100, 200, 400]
    ax.scatter(path[show_idx], np.exp(path[show_idx]) - np.log(path[show_idx]),
               color=RED, s=40, zorder=5, label="gradient descent steps")
    for i in (0, 1, 2):
        ax.annotate(f"x{i} = {path[i]:.4f}",
                    (path[i], np.exp(path[i]) - np.log(path[i])),
                    xytext=(8, 8), textcoords="offset points", color=RED,
                    fontsize=8)
    ax.axvline(0.5671, color=GREEN, lw=1.2, ls="--")
    ax.text(0.59, 3.6, "minimum x = 0.5671", color=GREEN)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_ylim(1.2, 4.2)
    ax.set_title("Gradient descent from x0 = 0.05, alpha = 0.005")
    ax.legend(fontsize=8)
    save(fig, "chart-gradient-descent-1d.png")


# ----------------------------------------------------------------------
# 10: learning-rate effects on f(x) = x^2 from x = 3.
#     alpha 0.1 slow, 0.4 fast, 0.9 oscillates, 1.1 diverges.
# ----------------------------------------------------------------------
def chart_learning_rate():
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.9))
    x = np.linspace(-3.6, 3.6, 200)
    for alpha, color in [(0.1, BLUE), (0.4, GREEN), (0.9, ORANGE),
                         (1.1, RED)]:
        xk, path = 3.0, [3.0]
        for _ in range(6):
            xk = xk - alpha * 2 * xk
            path.append(xk)
        path = np.array(path)
        axes[1].plot(range(len(path)), path, marker="o", color=color,
                     label=f"alpha = {alpha}")
        if alpha in (0.4, 0.9):
            axes[0].scatter(path, path**2, color=color, s=40, zorder=5,
                            label=f"steps, alpha = {alpha}")
    axes[0].plot(x, x**2, color="gray", lw=1.5, label="f(x) = x^2")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("f(x)")
    axes[0].set_title("Steps on the parabola, start x = 3")
    axes[0].legend(fontsize=8)
    axes[1].axhline(0, color="black", lw=0.8)
    axes[1].set_xlabel("iteration")
    axes[1].set_ylabel("x")
    axes[1].set_title("Too small: slow. Too big: oscillates or diverges")
    axes[1].legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-learning-rate-effects.png")


# ----------------------------------------------------------------------
# 12: gradient descent in the sauna from (0.5, 0.6), alpha = 0.05
#     (lecture start and learning rate), heading to (4, 4).
# ----------------------------------------------------------------------
def chart_gd_2d():
    g = np.linspace(0, 5, 200)
    X, Y = np.meshgrid(g, g)
    fig, ax = plt.subplots(figsize=(5.8, 5))
    cf = ax.contourf(X, Y, sauna_T(X, Y), levels=18, cmap="coolwarm",
                     alpha=0.85)
    fig.colorbar(cf, ax=ax, label="temperature T(x, y)")
    p = np.array([0.5, 0.6])
    path = [p.copy()]
    for _ in range(400):
        p = p - 0.05 * sauna_grad(p)
        path.append(p.copy())
    path = np.array(path)
    ax.plot(path[:, 0], path[:, 1], color="black", lw=1.6,
            label="gradient descent path, alpha = 0.05")
    ax.scatter([0.5], [0.6], color=RED, s=55, zorder=6)
    ax.annotate("start (0.5, 0.6)", (0.5, 0.6), xytext=(0.7, 0.25),
                color=RED)
    ax.scatter([4], [4], color=BLUE, s=70, zorder=6, edgecolor="white")
    ax.annotate("minimum (4, 4), T = 73.62", (4, 4), xytext=(2.1, 4.4),
                color=BLUE, arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Gradient descent in two variables (sauna)")
    ax.set_aspect("equal")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, "chart-gradient-descent-2d-path.png")


# ----------------------------------------------------------------------
# 13/14: the least-squares loss bowl E(m, b) and the gradient
#        descent path from (0, 0), alpha = 0.01, to (0.5, 7/3).
# ----------------------------------------------------------------------
def chart_loss_bowl():
    m = np.linspace(-1, 2, 200)
    b = np.linspace(0, 4.5, 200)
    M, B = np.meshgrid(m, b)
    E = (M + B - 2) ** 2 + (2 * M + B - 5) ** 2 + (3 * M + B - 3) ** 2
    fig, ax = plt.subplots(figsize=(6.2, 4.8))
    cs = ax.contour(M, B, E, levels=[4.5, 6, 9, 14, 22, 34], colors=BLUE,
                    alpha=0.7)
    ax.clabel(cs, fontsize=8)
    mm, bb, path = 0.0, 0.0, [(0.0, 0.0)]
    for _ in range(300):
        gm, gb = 28 * mm + 12 * bb - 42, 12 * mm + 6 * bb - 20
        mm, bb = mm - 0.01 * gm, bb - 0.01 * gb
        path.append((mm, bb))
    path = np.array(path)
    ax.plot(path[:, 0], path[:, 1], color=RED, lw=1.6,
            label="gradient descent from (0, 0), alpha = 0.01")
    ax.scatter([0], [0], color=RED, s=45, zorder=5)
    ax.scatter([0.5], [7 / 3], color=GREEN, s=70, zorder=5)
    ax.annotate("minimum (m, b) = (0.5, 7/3)\nE = 4.167", (0.5, 7 / 3),
                xytext=(0.75, 3.4), color=GREEN,
                arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.set_xlabel("m (slope)")
    ax.set_ylabel("b (intercept)")
    ax.set_title("Loss bowl E(m, b): every point is one line y = mx + b")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, "chart-least-squares-loss-bowl.png")


if __name__ == "__main__":
    chart_tangent_plane()
    chart_partial_slices()
    chart_gradient_contours()
    chart_gradient_zero()
    chart_sauna()
    chart_least_squares_line()
    chart_gd_1d()
    chart_learning_rate()
    chart_gd_2d()
    chart_loss_bowl()
    print("done")
