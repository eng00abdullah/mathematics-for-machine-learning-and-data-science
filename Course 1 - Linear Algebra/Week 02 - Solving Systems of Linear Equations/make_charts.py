"""Generate the Week 02 charts into Charts/ next to this file."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Charts")
os.makedirs(OUT, exist_ok=True)

BLUE, ORANGE, GREY, GREEN = "#4C72B0", "#DD8452", "#8C8C8C", "#55A868"
plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "figure.dpi": 150})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def solution_types():
    x = np.linspace(-2, 12, 100)
    fig, axes = plt.subplots(1, 3, figsize=(9, 3), sharex=True, sharey=True)
    # unique: a+b=10, a+2b=12 -> a=8, b=2
    axes[0].plot(x, 10 - x, color=BLUE, label="a + b = 10")
    axes[0].plot(x, (12 - x) / 2, color=ORANGE, label="a + 2b = 12")
    axes[0].plot(8, 2, "o", color="black")
    axes[0].annotate("(8, 2)", (8, 2), textcoords="offset points", xytext=(6, 6))
    axes[0].set_title("Non-singular: one solution")
    # infinite: a+b=10, 2a+2b=20 (same line)
    axes[1].plot(x, 10 - x, color=BLUE, lw=3, label="a + b = 10")
    axes[1].plot(x, 10 - x, color=ORANGE, lw=1.2, ls="--", label="2a + 2b = 20")
    axes[1].set_title("Singular, redundant:\ninfinitely many")
    # none: a+b=10, 2a+2b=24 -> parallel
    axes[2].plot(x, 10 - x, color=BLUE, label="a + b = 10")
    axes[2].plot(x, 12 - x, color=ORANGE, label="2a + 2b = 24")
    axes[2].set_title("Singular, contradictory:\nno solution")
    for ax in axes:
        ax.set_xlim(-2, 12); ax.set_ylim(-2, 14)
        ax.set_xlabel("a"); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower left")
    axes[0].set_ylabel("b")
    save(fig, "chart-solution-types.png")


def planes_intersection():
    # Three planes from the Gaussian elimination example, meeting at (0,-1,0)
    fig = plt.figure(figsize=(6.5, 4.5))
    ax = fig.add_subplot(111, projection="3d")
    a = np.linspace(-2, 2, 10)
    b = np.linspace(-3, 1, 10)
    A, B = np.meshgrid(a, b)
    planes = [
        (1 - 2 * A + B, BLUE, "2a - b + c = 1"),          # c = 1-2a+b
        ((-2 - 2 * A - 2 * B) / 4, ORANGE, "2a + 2b + 4c = -2"),
        (np.zeros_like(A), GREEN, "4a + b = -1 (c free)"),
    ]
    # third plane is vertical in c; draw it parametrically instead
    for Z, color, label in planes[:2]:
        ax.plot_surface(A, B, Z, alpha=0.45, color=color)
    C = np.linspace(-2, 2, 10)
    A3, C3 = np.meshgrid(a, C)
    ax.plot_surface(A3, -1 - 4 * A3, C3, alpha=0.45, color=GREEN)
    ax.scatter([0], [-1], [0], color="black", s=45)
    ax.text(0.15, -1, 0.25, "solution (0, -1, 0)", fontsize=9)
    ax.set_xlabel("a"); ax.set_ylabel("b"); ax.set_zlabel("c")
    ax.set_title("Each equation is a plane; the solution is where they meet")
    ax.view_init(elev=18, azim=-55)
    save(fig, "chart-planes-intersection.png")


def row_operations_det():
    labels = ["original\n[[5,1],[4,3]]", "swap rows", "row 1 x 10", "row 1 + row 2"]
    dets = [11, -11, 110, 11]
    fig, ax = plt.subplots(figsize=(7, 3.6))
    colors = [BLUE, ORANGE, GREEN, GREY]
    bars = ax.bar(labels, dets, color=colors)
    ax.axhline(0, color="black", lw=0.8)
    for bar, d in zip(bars, dets):
        ax.text(bar.get_x() + bar.get_width() / 2, d + (3 if d >= 0 else -8),
                str(d), ha="center", fontsize=10)
    ax.set_ylabel("determinant")
    ax.set_title("Row operations change the determinant, never zero vs non-zero")
    ax.set_ylim(-35, 135)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "chart-row-operations-determinant.png")


def rank_svd():
    # Illustrative synthetic image (not the course photo): low-rank SVD
    # approximations get closer as the rank grows, like ranks 1,2,5,15,50.
    rng = np.random.default_rng(0)
    yy, xx = np.mgrid[0:120, 0:120]
    img = (np.exp(-((xx - 40) ** 2 + (yy - 45) ** 2) / 500)
           + 0.7 * np.exp(-((xx - 82) ** 2 + (yy - 78) ** 2) / 300)
           + 0.4 * np.sin(xx / 9) * np.cos(yy / 11)
           + 0.05 * rng.standard_normal((120, 120)))
    U, S, Vt = np.linalg.svd(img, full_matrices=False)
    ranks = [1, 2, 5, 15, 50]
    fig, axes = plt.subplots(1, 6, figsize=(10, 2.4))
    axes[0].imshow(img, cmap="gray"); axes[0].set_title("original")
    for ax, k in zip(axes[1:], ranks):
        approx = (U[:, :k] * S[:k]) @ Vt[:k]
        err = np.linalg.norm(img - approx) / np.linalg.norm(img)
        ax.imshow(approx, cmap="gray")
        ax.set_title(f"rank {k}\nrel. error {err:.2f}", fontsize=9)
    for ax in axes:
        ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle("Low-rank approximation (synthetic image, SVD) - higher rank, closer copy",
                 fontsize=11)
    save(fig, "chart-rank-svd-approximation.png")


def rank_vs_solution_dim():
    ranks = [3, 2, 1, 0]
    dims = [0, 1, 2, 3]
    x = np.arange(4)
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.bar(x - 0.2, ranks, width=0.4, color=BLUE, label="rank (independent equations)")
    ax.bar(x + 0.2, dims, width=0.4, color=ORANGE, label="dimension of solution space")
    ax.set_xticks(x, ["rank 3\n(point)", "rank 2\n(line)", "rank 1\n(plane)", "rank 0\n(all of 3D)"])
    ax.set_ylabel("count")
    ax.set_ylim(0, 3.6)
    ax.set_title("For 3 unknowns: rank + solution-space dimension = 3")
    ax.legend(fontsize=9)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "chart-rank-vs-solution-dimension.png")


def _pattern(ax, pattern, title):
    # pattern: 0 = must be zero, 1 = pivot one, 2 = anything (star)
    cmap = ListedColormap(["#E8E8E8", BLUE, "#F2C894"])
    ax.imshow(pattern, cmap=cmap, vmin=0, vmax=2)
    labels = {0: "0", 1: "1", 2: "*"}
    for i in range(pattern.shape[0]):
        for j in range(pattern.shape[1]):
            ax.text(j, i, labels[pattern[i, j]], ha="center", va="center",
                    color="white" if pattern[i, j] == 1 else "black", fontsize=11)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title)


def echelon_staircase():
    # rank-3 staircase in a 4x5 matrix, and a rank-5 staircase in 5x6
    p1 = np.array([[1, 2, 2, 2, 2],
                   [0, 1, 2, 2, 2],
                   [0, 0, 0, 1, 2],
                   [0, 0, 0, 0, 0]])
    p2 = np.array([[1, 2, 2, 2, 2, 2],
                   [0, 1, 2, 2, 2, 2],
                   [0, 0, 1, 2, 2, 2],
                   [0, 0, 0, 1, 2, 2],
                   [0, 0, 0, 0, 1, 2]])
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.4))
    _pattern(axes[0], p1, "Row echelon form, rank 3\n(zero row at the bottom)")
    _pattern(axes[1], p2, "Row echelon form, rank 5\n(pivots step right each row)")
    save(fig, "chart-echelon-staircase.png")


def ref_vs_rref():
    ref = np.array([[1, 2, 2, 2],
                    [0, 1, 2, 2],
                    [0, 0, 1, 2]], dtype=float)
    rref = np.array([[1, 0, 0, 2],
                     [0, 1, 0, 2],
                     [0, 0, 1, 2]], dtype=float)
    fig, axes = plt.subplots(1, 2, figsize=(8, 3))
    _pattern(axes[0], ref, "Row echelon form\n(stars above pivots allowed)")
    _pattern(axes[1], rref, "Reduced row echelon form\n(zeros above pivots too)")
    save(fig, "chart-ref-vs-rref.png")


def gaussian_stages():
    stages = [
        (np.array([[2, -1, 1, 1], [2, 2, 4, -2], [4, 1, 0, -1]], float),
         "augmented matrix"),
        (np.array([[1, -0.5, 0.5, 0.5], [0, 1, 1, -1], [0, 0, 1, 0]], float),
         "row echelon form"),
        (np.array([[1, 0, 0, 0], [0, 1, 0, -1], [0, 0, 1, 0]], float),
         "reduced form: read off\n a=0, b=-1, c=0"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(9.5, 3))
    for ax, (M, title) in zip(axes, stages):
        ax.imshow(np.abs(M), cmap="Blues", vmin=0, vmax=4)
        for i in range(3):
            for j in range(4):
                v = M[i, j]
                txt = f"{v:g}"
                ax.text(j, i, txt, ha="center", va="center",
                        color="white" if abs(v) > 2 else "black", fontsize=10)
        ax.axvline(2.5, color=ORANGE, lw=2)  # constants column separator
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(title, fontsize=10)
    fig.suptitle("Gaussian elimination on [A | b]: the constants column rides along",
                 fontsize=11)
    save(fig, "chart-gaussian-stages.png")


if __name__ == "__main__":
    solution_types()
    planes_intersection()
    row_operations_det()
    rank_svd()
    rank_vs_solution_dim()
    echelon_staircase()
    ref_vs_rref()
    gaussian_stages()
