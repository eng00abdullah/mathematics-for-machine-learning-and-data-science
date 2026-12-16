"""Generate the charts for Week 03 into Charts/ next to this file."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon, FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Charts")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.3})
BLUE, ORANGE, GREEN, RED, GREY = "#3b6ea5", "#d98a3d", "#4a8f5d", "#b84a4a", "#888888"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=150)
    plt.close(fig)
    print("wrote", name)


def arrow(ax, vec, color, label=None, start=(0, 0), ls="-"):
    ax.annotate("", xy=(start[0] + vec[0], start[1] + vec[1]), xytext=start,
                arrowprops=dict(arrowstyle="->", color=color, lw=2, linestyle=ls))
    if label:
        ax.text(start[0] + vec[0] + 0.12, start[1] + vec[1] + 0.12, label, color=color)


def grid(ax, M, color, n=3):
    for k in range(-n, n + 1):
        for pts in [[(k, -n), (k, n)], [(-n, k), (n, k)]]:
            p = np.array(pts, dtype=float) @ M.T
            ax.plot(p[:, 0], p[:, 1], color=color, lw=0.7, alpha=0.55)


def basis_square(ax, M, color):
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], dtype=float) @ M.T
    ax.add_patch(Polygon(sq, closed=True, facecolor=color, alpha=0.18, edgecolor=color, lw=1.6))


# 01 - neural network layers as repeated W a + b
fig, ax = plt.subplots(figsize=(7, 3.6)); ax.set_axis_off()
layers = [(0, 3, "input\nx"), (2.2, 4, "layer 1\na$^{[1]}$"), (4.4, 3, "layer 2\na$^{[2]}$"), (6.4, 1, "output")]
pos = []
for x0, count, lab in layers:
    ys = np.linspace(0.6, 3.4, count) if count > 1 else [2.0]
    pos.append([(x0, y) for y in ys])
    ax.text(x0, 0.05, lab, ha="center", fontsize=9)
for i in range(len(pos) - 1):
    for p in pos[i]:
        for q in pos[i + 1]:
            ax.plot([p[0], q[0]], [p[1], q[1]], color=GREY, lw=0.6, alpha=0.6)
for layer in pos:
    for p in layer:
        ax.add_patch(plt.Circle(p, 0.22, facecolor="white", edgecolor=BLUE, lw=1.6, zorder=3))
ax.text(3.3, 3.85, "each layer:  a = activation(W a_prev + b)", ha="center", fontsize=10)
ax.set_xlim(-0.6, 7.1); ax.set_ylim(-0.4, 4.2)
save(fig, "chart-neural-layers.png")

# 02 - vector (4,3): L1 taxicab path vs L2 straight line, angle
fig, ax = plt.subplots(figsize=(5.2, 4.2))
ax.plot([0, 4, 4], [0, 0, 3], color=ORANGE, lw=2, ls="--", label="L1 path: 4 + 3 = 7")
arrow(ax, (4, 3), BLUE, "(4, 3)")
ax.plot([], [], color=BLUE, lw=2, label="L2 length: sqrt(4^2+3^2) = 5")
t = np.linspace(0, np.arctan2(3, 4), 50)
ax.plot(1.3 * np.cos(t), 1.3 * np.sin(t), color=GREEN, lw=1.6)
ax.text(1.45, 0.45, "theta = 36.87 deg", color=GREEN)
ax.set_xlim(-0.5, 5.2); ax.set_ylim(-0.5, 4.2); ax.set_aspect("equal")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper left", fontsize=9)
save(fig, "chart-vector-norms.png")

# 03 - addition parallelogram + scaling
fig, axes = plt.subplots(1, 2, figsize=(8, 3.8))
ax = axes[0]
arrow(ax, (4, 1), BLUE, "u = (4, 1)"); arrow(ax, (1, 3), ORANGE, "v = (1, 3)")
arrow(ax, (5, 4), GREEN, "u + v = (5, 4)")
ax.plot([4, 5], [1, 4], color=ORANGE, ls=":"); ax.plot([1, 5], [3, 4], color=BLUE, ls=":")
ax.set_title("addition: parallelogram diagonal"); ax.set_aspect("equal")
ax.set_xlim(-0.5, 6.5); ax.set_ylim(-0.5, 5)
ax = axes[1]
arrow(ax, (1, 2), BLUE, "(1, 2)"); arrow(ax, (3, 6), GREEN, "3(1, 2) = (3, 6)")
arrow(ax, (-2, -4), RED, "-2(1, 2) = (-2, -4)")
ax.set_title("scalar multiplication: stretch / flip"); ax.set_aspect("equal")
ax.set_xlim(-3.5, 4.5); ax.set_ylim(-5, 7.5)
save(fig, "chart-vector-addition-scaling.png")

# 05 - geometric dot product: projection and sign regions
fig, ax = plt.subplots(figsize=(6, 4.6))
u = np.array([6.0, 2.0]); v = np.array([2.0, 4.0])
proj = (v @ u) / (u @ u) * u
arrow(ax, u, BLUE, "u = (6, 2)"); arrow(ax, v, ORANGE, "v = (2, 4)")
arrow(ax, proj, GREEN, "projection of v on u")
ax.plot([v[0], proj[0]], [v[1], proj[1]], color=GREY, ls="--", lw=1.2)
arrow(ax, (-1, 3), GREY, "(-1, 3): dot = 0")
arrow(ax, (-4, 1), RED, "(-4, 1): dot = -22")
ax.set_aspect("equal"); ax.set_xlim(-5.5, 7.5); ax.set_ylim(-1.5, 5.5)
ax.set_xlabel("x"); ax.set_ylabel("y")
save(fig, "chart-dot-projection.png")

# 06 - matrix times vector as stacked dot products (schematic)
fig, ax = plt.subplots(figsize=(7, 3.4)); ax.set_axis_off()
A = [[1, 1, 1], [1, 2, 1], [1, 1, 2]]; rhs = [10, 15, 12]
for i, row in enumerate(A):
    for j, val in enumerate(row):
        ax.add_patch(FancyBboxPatch((j, 2 - i), 0.85, 0.85, boxstyle="round,pad=0.02",
                                    facecolor="#eaf1f8", edgecolor=BLUE))
        ax.text(j + 0.42, 2 - i + 0.42, str(val), ha="center", va="center", fontsize=13)
ax.text(3.25, 1.42, "x", fontsize=14, ha="center")
for i, lab in enumerate(["a", "b", "c"]):
    ax.add_patch(FancyBboxPatch((3.6, 2 - i), 0.85, 0.85, boxstyle="round,pad=0.02",
                                facecolor="#fdf0e0", edgecolor=ORANGE))
    ax.text(4.02, 2 - i + 0.42, lab, ha="center", va="center", fontsize=13)
ax.text(4.75, 1.42, "=", fontsize=14, ha="center")
for i, val in enumerate(rhs):
    ax.add_patch(FancyBboxPatch((5.1, 2 - i), 0.85, 0.85, boxstyle="round,pad=0.02",
                                facecolor="#e8f3ea", edgecolor=GREEN))
    ax.text(5.52, 2 - i + 0.42, str(val), ha="center", va="center", fontsize=13)
ax.text(3, 3.25, "each row of A takes a dot product with (a, b, c)", ha="center", fontsize=10)
ax.set_xlim(-0.3, 6.3); ax.set_ylim(-0.3, 3.6)
save(fig, "chart-matrix-vector.png")

# 07 - linear transformation [[3,1],[1,2]] on grid + unit square
A = np.array([[3.0, 1.0], [1.0, 2.0]])
fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), sharex=True, sharey=True)
for ax, M, title in [(axes[0], np.eye(2), "before: unit square"),
                     (axes[1], A, "after A = [[3, 1], [1, 2]]")]:
    grid(ax, M, GREY); basis_square(ax, M, BLUE)
    arrow(ax, M @ [1, 0], BLUE, "e1 image" if title.startswith("after") else "e1")
    arrow(ax, M @ [0, 1], ORANGE, "e2 image" if title.startswith("after") else "e2")
    ax.set_title(title); ax.set_aspect("equal"); ax.set_xlim(-4, 7); ax.set_ylim(-4, 6)
save(fig, "chart-linear-transformation.png")

# 08 - transformation to matrix: columns (3,-1) and (2,3)
B = np.array([[3.0, 2.0], [-1.0, 3.0]])
fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), sharex=True, sharey=True)
for ax, M, title in [(axes[0], np.eye(2), "before"),
                     (axes[1], B, "after: columns (3, -1), (2, 3)")]:
    grid(ax, M, GREY, n=2); basis_square(ax, M, GREEN)
    arrow(ax, M @ [1, 0], BLUE, tuple((M @ [1, 0]).astype(int)).__str__())
    arrow(ax, M @ [0, 1], ORANGE, tuple((M @ [0, 1]).astype(int)).__str__())
    ax.set_title(title); ax.set_aspect("equal"); ax.set_xlim(-3, 7); ax.set_ylim(-3, 5)
save(fig, "chart-transformation-to-matrix.png")

# 09 - composition A then B
A = np.array([[3.0, 1.0], [1.0, 2.0]]); B = np.array([[2.0, -1.0], [0.0, 2.0]])
fig, axes = plt.subplots(1, 3, figsize=(9, 3.4), sharex=True, sharey=True)
for ax, M, title in [(axes[0], np.eye(2), "start"),
                     (axes[1], A, "after A = [[3,1],[1,2]]"),
                     (axes[2], B @ A, "after B: BA = [[5,0],[2,4]]")]:
    grid(ax, M, GREY, n=2); basis_square(ax, M, BLUE)
    arrow(ax, M @ [1, 0], BLUE); arrow(ax, M @ [0, 1], ORANGE)
    ax.set_title(title, fontsize=9); ax.set_aspect("equal")
    ax.set_xlim(-3, 7); ax.set_ylim(-3, 6)
save(fig, "chart-matrix-multiplication.png")

# 10 - identity leaves the grid alone
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.6), sharex=True, sharey=True)
for ax, title in [(axes[0], "before"), (axes[1], "after identity I: unchanged")]:
    grid(ax, np.eye(2), GREY); basis_square(ax, np.eye(2), BLUE)
    arrow(ax, (1, 0), BLUE, "(1, 0)"); arrow(ax, (0, 1), ORANGE, "(0, 1)")
    ax.set_title(title); ax.set_aspect("equal"); ax.set_xlim(-3.5, 3.5); ax.set_ylim(-3.5, 3.5)
save(fig, "chart-identity.png")

# 11 - inverse undoes the transformation
A = np.array([[3.0, 1.0], [1.0, 2.0]])
fig, axes = plt.subplots(1, 3, figsize=(9, 3.4), sharex=True, sharey=True)
for ax, M, title in [(axes[0], np.eye(2), "start: square"),
                     (axes[1], A, "A: parallelogram"),
                     (axes[2], np.eye(2), "A^-1 after A: square again")]:
    grid(ax, M, GREY, n=2); basis_square(ax, M, GREEN)
    arrow(ax, M @ [1, 0], BLUE); arrow(ax, M @ [0, 1], ORANGE)
    ax.set_title(title, fontsize=9); ax.set_aspect("equal")
    ax.set_xlim(-3, 6); ax.set_ylim(-3, 5)
save(fig, "chart-inverse.png")

# 12 - singular matrix collapses plane to a line
S = np.array([[1.0, 2.0], [2.0, 4.0]])
fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), sharex=True, sharey=True)
grid(axes[0], np.eye(2), GREY, n=2); basis_square(axes[0], np.eye(2), BLUE)
axes[0].set_title("before")
grid(axes[1], S, RED, n=2); basis_square(axes[1], S, RED)
axes[1].set_title("singular [[1,2],[2,4]]: plane -> line, det = 0")
for ax in axes:
    ax.set_aspect("equal"); ax.set_xlim(-7, 7); ax.set_ylim(-7, 9)
save(fig, "chart-singular.png")

# 13a - spam / AND classifier line x + y = 1.5
fig, ax = plt.subplots(figsize=(5.4, 4.4))
xs = np.linspace(-0.6, 3.2, 10)
ax.plot(xs, 1.5 - xs, color=BLUE, lw=2, label="lottery + win = 1.5")
ax.fill_between(xs, 1.5 - xs, 3.4, color=RED, alpha=0.10)
ax.fill_between(xs, -0.6, 1.5 - xs, color=GREEN, alpha=0.10)
ax.scatter([2, 1], [1, 1], color=RED, s=70, zorder=4, label="spam / AND yes")
ax.scatter([0, 0, 1], [1, 0, 0], color=GREEN, s=70, zorder=4, label="not spam / AND no")
for p in [(2, 1), (0, 1), (1, 1), (0, 0), (1, 0)]:
    ax.annotate(str(p), p, textcoords="offset points", xytext=(6, 6), fontsize=9)
ax.text(2.25, 2.15, "score > 1.5", color=RED); ax.text(0.1, -0.35, "score < 1.5", color=GREEN)
ax.set_xlabel("count of 'lottery' (x)"); ax.set_ylabel("count of 'win' (y)")
ax.set_xlim(-0.6, 3.2); ax.set_ylim(-0.6, 3.4); ax.legend(fontsize=9, loc="upper right")
save(fig, "chart-spam-classifier.png")

# 13b - perceptron diagram
fig, ax = plt.subplots(figsize=(6.5, 3.6)); ax.set_axis_off()
inputs = [(0, 2.6, "x"), (0, 1.0, "y"), (0, -0.4, "bias b = -1.5")]
for x0, y0, lab in inputs:
    ax.add_patch(plt.Circle((x0, y0), 0.32, facecolor="white", edgecolor=BLUE, lw=1.6, zorder=3))
    ax.text(x0, y0, lab, ha="center", va="center", fontsize=9, zorder=4)
    ax.annotate("", xy=(2.7, 1.1), xytext=(x0 + 0.35, y0),
                arrowprops=dict(arrowstyle="->", color=GREY, lw=1.4))
ax.text(1.35, 2.15, "w1 = 1", color=GREY); ax.text(1.35, 0.75, "w2 = 1", color=GREY)
ax.add_patch(FancyBboxPatch((2.7, 0.55), 1.9, 1.1, boxstyle="round,pad=0.05",
                            facecolor="#eaf1f8", edgecolor=BLUE))
ax.text(3.65, 1.1, "w . x + b\nthen activation", ha="center", va="center", fontsize=10)
ax.annotate("", xy=(5.6, 1.1), xytext=(4.65, 1.1),
            arrowprops=dict(arrowstyle="->", color=GREY, lw=1.4))
ax.add_patch(plt.Circle((6.0, 1.1), 0.36, facecolor="white", edgecolor=GREEN, lw=1.6, zorder=3))
ax.text(6.0, 1.1, "0/1", ha="center", va="center", fontsize=10, zorder=4)
ax.set_xlim(-0.8, 6.8); ax.set_ylim(-1.1, 3.4)
save(fig, "chart-perceptron.png")
print("done:", len(os.listdir(OUT)), "charts in", OUT)
