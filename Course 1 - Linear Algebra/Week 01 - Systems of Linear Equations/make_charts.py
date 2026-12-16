"""
Week 01 charts. Run from anywhere:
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
# 05: linear regression on wind-turbine data (illustrative points).
# Model from the lecture: at wind speed 5 m/s the prediction is 1500 kW,
# so the fitted line here is power = 300 * wind speed.
# ----------------------------------------------------------------------
def chart_regression():
    rng = np.random.default_rng(7)
    speed = np.linspace(1, 9, 18)
    power = 300 * speed + rng.normal(0, 180, size=speed.size)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(speed, power, color=BLUE, zorder=3, label="measured data")
    xs = np.array([0, 10])
    ax.plot(xs, 300 * xs, color=ORANGE, lw=2, label="model: power = 300 x speed")
    ax.scatter([5], [1500], color=RED, s=70, zorder=4)
    ax.annotate("prediction at 5 m/s:\n1500 kW", (5, 1500),
                xytext=(5.6, 900), arrowprops=dict(arrowstyle="->", color=RED),
                color=RED)
    ax.set_xlabel("wind speed (m/s)")
    ax.set_ylabel("power output (kW)")
    ax.set_title("Linear regression: one feature, one line")
    ax.legend(loc="upper left", fontsize=8)
    save(fig, "chart-regression-line.png")


# ----------------------------------------------------------------------
# 09: the three systems as lines.
#   1) a + b = 10, a + 2b = 12   -> cross at (8, 2), unique solution
#   2) a + b = 10, 2a + 2b = 20  -> same line, infinitely many solutions
#   3) a + b = 10, 2a + 2b = 24  -> parallel, no solution
# ----------------------------------------------------------------------
def chart_lines_three_cases():
    a = np.linspace(-2, 14, 100)
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), sharex=True, sharey=True)

    ax = axes[0]
    ax.plot(a, 10 - a, color=BLUE, label="a + b = 10")
    ax.plot(a, (12 - a) / 2, color=ORANGE, label="a + 2b = 12")
    ax.scatter([8], [2], color=RED, s=60, zorder=5)
    ax.annotate("(8, 2)", (8, 2), xytext=(8.6, 3.2), color=RED)
    ax.set_title("Intersect once\nunique solution\nnon-singular")

    ax = axes[1]
    ax.plot(a, 10 - a, color=BLUE, lw=3, label="a + b = 10")
    ax.plot(a, (20 - 2 * a) / 2, color=ORANGE, lw=1.2, ls="--",
            label="2a + 2b = 20")
    ax.set_title("Same line (coincident)\ninfinitely many solutions\nsingular (redundant)")

    ax = axes[2]
    ax.plot(a, 10 - a, color=BLUE, label="a + b = 10")
    ax.plot(a, (24 - 2 * a) / 2, color=ORANGE, label="2a + 2b = 24")
    ax.set_title("Parallel lines\nno solution\nsingular (contradictory)")

    for ax in axes:
        ax.set_xlabel("a (apple price)")
        ax.set_xlim(-2, 14)
        ax.set_ylim(-2, 14)
        ax.legend(fontsize=7, loc="lower left")
        ax.set_aspect("equal")
    axes[0].set_ylabel("b (banana price)")
    fig.tight_layout()
    save(fig, "chart-lines-three-cases.png")


# ----------------------------------------------------------------------
# 09: a linear equation in three variables is a plane: a + b + c = 1
# ----------------------------------------------------------------------
def chart_plane():
    fig = plt.figure(figsize=(6, 4.5))
    ax = fig.add_subplot(111, projection="3d")
    a = np.linspace(-0.2, 1.2, 12)
    b = np.linspace(-0.2, 1.2, 12)
    A, B = np.meshgrid(a, b)
    C = 1 - A - B
    ax.plot_surface(A, B, C, color=BLUE, alpha=0.45, edgecolor="none")
    pts = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]], dtype=float)
    ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2], color=RED, s=45)
    for p, label in zip(pts, ["(1,0,0)", "(0,1,0)", "(0,0,1)"]):
        ax.text(p[0], p[1], p[2] + 0.08, label, color=RED, fontsize=9)
    ax.set_xlabel("a")
    ax.set_ylabel("b")
    ax.set_zlabel("c")
    ax.set_title("a + b + c = 1 is a plane in 3D space")
    ax.view_init(elev=22, azim=-55)
    save(fig, "chart-plane.png")


# ----------------------------------------------------------------------
# 10: setting the constants to zero. Singularity does not change;
# every line now passes through the origin.
#   1) a + b = 0, a + 2b = 0   -> still cross once, at (0, 0)
#   2) a + b = 0, 2a + 2b = 0  -> same line
#   3) a + b = 0, 2a + 2b = 0  -> was parallel, now the same line
# ----------------------------------------------------------------------
def chart_zero_constants():
    a = np.linspace(-6, 6, 100)
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), sharex=True, sharey=True)

    ax = axes[0]
    ax.plot(a, -a, color=BLUE, label="a + b = 0")
    ax.plot(a, -a / 2, color=ORANGE, label="a + 2b = 0")
    ax.scatter([0], [0], color=RED, s=55, zorder=5)
    ax.annotate("(0, 0) only", (0, 0), xytext=(1.2, 2.5), color=RED)
    ax.set_title("System 1: still non-singular\nunique solution (0, 0)")

    for ax, title in [(axes[1], "System 2: still singular\nsame line"),
                      (axes[2], "System 3: still singular\nparallel -> same line")]:
        ax.plot(a, -a, color=BLUE, lw=3, label="a + b = 0")
        ax.plot(a, -a, color=ORANGE, lw=1.2, ls="--", label="2a + 2b = 0")
        ax.set_title(title)

    for ax in axes:
        ax.set_xlabel("a")
        ax.set_xlim(-6, 6)
        ax.set_ylim(-6, 6)
        ax.legend(fontsize=7, loc="lower left")
        ax.set_aspect("equal")
    axes[0].set_ylabel("b")
    fig.tight_layout()
    save(fig, "chart-zero-constants.png")


# ----------------------------------------------------------------------
# 12: rows as arrows. Independent rows point in different directions;
# dependent rows lie on the same line through the origin.
# ----------------------------------------------------------------------
def chart_linear_dependence():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), sharex=True, sharey=True)

    def arrows(ax, rows, colors, labels, title):
        for (x, y), c, lab in zip(rows, colors, labels):
            ax.annotate("", xy=(x, y), xytext=(0, 0),
                        arrowprops=dict(arrowstyle="->", color=c, lw=2))
            ax.text(x + 0.08, y + 0.08, lab, color=c)
        # faint line through the origin in the direction of row 1
        t = np.linspace(-1, 3, 50)
        d = np.array(rows[0], dtype=float)
        d = d / np.linalg.norm(d)
        ax.plot(t * d[0], t * d[1], color="gray", lw=0.8, ls=":")
        ax.set_title(title)
        ax.set_xlim(-1, 3)
        ax.set_ylim(-1, 3)
        ax.set_aspect("equal")
        ax.axhline(0, color="black", lw=0.6)
        ax.axvline(0, color="black", lw=0.6)

    arrows(axes[0], [(1, 1), (1, 2)], [BLUE, ORANGE],
           ["row 1 = (1, 1)", "row 2 = (1, 2)"],
           "Independent rows\nno multiple turns one into the other")
    arrows(axes[1], [(1, 1), (2, 2)], [BLUE, ORANGE],
           ["row 1 = (1, 1)", "row 2 = (2, 2) = 2 x row 1"],
           "Dependent rows\nsame direction, one is a multiple")
    fig.tight_layout()
    save(fig, "chart-linear-dependence.png")


# ----------------------------------------------------------------------
# 13: determinant as signed area of the parallelogram spanned by the rows.
#   [[1, 1], [1, 2]] -> det = 1, area 1
#   [[1, 1], [2, 2]] -> det = 0, parallelogram collapses to a line
# ----------------------------------------------------------------------
def chart_determinant_area():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), sharex=True, sharey=True)

    def panel(ax, r1, r2, title):
        r1, r2 = np.array(r1, float), np.array(r2, float)
        corners = np.array([[0, 0], r1, r1 + r2, r2, [0, 0]])
        ax.fill(corners[:, 0], corners[:, 1], color=BLUE, alpha=0.25)
        ax.plot(corners[:, 0], corners[:, 1], color=BLUE, lw=1.2)
        for r, c, lab in [(r1, BLUE, f"row 1 = {tuple(r1.astype(int))}"),
                          (r2, ORANGE, f"row 2 = {tuple(r2.astype(int))}")]:
            ax.annotate("", xy=tuple(r), xytext=(0, 0),
                        arrowprops=dict(arrowstyle="->", color=c, lw=2))
            ax.text(r[0] + 0.08, r[1] + 0.05, lab, color=c, fontsize=9)
        ax.set_title(title)
        ax.set_xlim(-0.6, 3.6)
        ax.set_ylim(-0.6, 3.6)
        ax.set_aspect("equal")
        ax.axhline(0, color="black", lw=0.6)
        ax.axvline(0, color="black", lw=0.6)

    panel(axes[0], (1, 1), (1, 2),
          "det = 1*2 - 1*1 = 1\nparallelogram area = 1, non-singular")
    panel(axes[1], (1, 1), (2, 2),
          "det = 1*2 - 2*1 = 0\narea collapses to 0, singular")
    fig.tight_layout()
    save(fig, "chart-determinant-area.png")


if __name__ == "__main__":
    chart_regression()
    chart_lines_three_cases()
    chart_plane()
    chart_zero_constants()
    chart_linear_dependence()
    chart_determinant_area()
    print("done")
