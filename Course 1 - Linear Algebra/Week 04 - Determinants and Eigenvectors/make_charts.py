"""
Generate all Week 04 charts into Charts/ next to this file.
Run:  ~/venvs/ml/bin/python make_charts.py
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Charts")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 150,
    "font.size": 10,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "axes.spines.top": False,
    "axes.spines.right": False,
})
BLUE, ORANGE, GREEN, RED, GREY = "#3b6ea5", "#d98a2b", "#4a8f5d", "#c0504d", "#777777"


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def arrow(ax, v, color, label=None, ls="-"):
    ax.annotate("", xy=v, xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color=color, lw=2, linestyle=ls))
    if label:
        ax.annotate(label, v, textcoords="offset points", xytext=(6, 6), color=color)


def equal(ax, lim=4):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)


# 1. Singularity and rank: plane -> plane / line / point
fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
grid = np.array([[x, y] for x in np.linspace(-1, 1, 9) for y in np.linspace(-1, 1, 9)])
for ax, M, title in [
    (axes[0], np.array([[3., 1.], [1., 2.]]), "non-singular\nimage = plane, rank 2"),
    (axes[1], np.array([[1., 1.], [2., 2.]]), "singular\nimage = line, rank 1"),
    (axes[2], np.zeros((2, 2)), "zero matrix\nimage = point, rank 0"),
]:
    img = grid @ M.T
    ax.scatter(img[:, 0], img[:, 1], s=14, color=ORANGE)
    ax.set_title(title)
    equal(ax, 4.5)
save(fig, "chart-singularity-rank.png")

# 2. Determinant as area
fig, axes = plt.subplots(1, 2, figsize=(8.5, 4))
sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
axes[0].add_patch(Polygon(sq, closed=True, facecolor=BLUE, alpha=0.35, edgecolor=BLUE))
axes[0].set_title("unit square\narea = 1")
equal(axes[0], 4.5)
A = np.array([[3., 1.], [1., 2.]])
par = sq @ A.T
axes[1].add_patch(Polygon(par, closed=True, facecolor=ORANGE, alpha=0.35, edgecolor=ORANGE))
arrow(axes[1], A @ [1, 0], ORANGE, "(3,1)")
arrow(axes[1], A @ [0, 1], RED, "(1,2)")
axes[1].set_title("image under [[3,1],[1,2]]\narea = 5 = determinant")
equal(axes[1], 4.5)
save(fig, "chart-determinant-area.png")

# 3. Bases: two directions that work, and a pair that does not
fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
for ax, vecs, title in [
    (axes[0], [(1, 0), (0, 1)], "standard basis"),
    (axes[1], [(2, 1), (-1, 2)], "another basis of the plane"),
    (axes[2], [(1, 1), (2, 2)], "not a basis: same line"),
]:
    for v, c in zip(vecs, [BLUE, ORANGE]):
        arrow(ax, v, c, str(v))
    if "not" in title:
        t = np.linspace(-3, 3, 10)
        ax.plot(t, t, color=GREY, ls="--", lw=1)
    ax.set_title(title)
    equal(ax, 3.2)
save(fig, "chart-basis-directions.png")

# 4. Span
fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
t = np.linspace(-3, 3, 10)
axes[0].plot(t, 0.5 * t, color=BLUE, lw=2)
arrow(axes[0], (2, 1), BLUE, "(2,1)")
axes[0].set_title("span of one vector = a line")
axes[1].axhspan(-3, 3, color=GREEN, alpha=0.12)
arrow(axes[1], (2, 1), BLUE, "v1")
arrow(axes[1], (-1, 2), ORANGE, "v2")
axes[1].set_title("span of two non-parallel\nvectors = the plane")
axes[2].plot(t, t, color=RED, lw=2)
arrow(axes[2], (1, 1), BLUE, "(1,1)")
arrow(axes[2], (2, 2), ORANGE, "(2,2)")
axes[2].set_title("two parallel vectors\nstill span only a line")
for ax in axes:
    equal(ax, 3.2)
save(fig, "chart-span.png")

# 5. Eigenbasis: parallelogram -> parallelogram with parallel sides
fig, axes = plt.subplots(1, 2, figsize=(8.5, 4))
for ax, v1, v2, title in [
    (axes[0], np.array([1., 0.]), np.array([1., 1.]), "eigenbasis (1,0) and (1,1)"),
    (axes[1], np.array([2., 0.]), np.array([3., 3.]), "after [[2,1],[0,3]]: (2,0) and (3,3)"),
]:
    par = np.array([[0, 0], v1, v1 + v2, v2])
    ax.add_patch(Polygon(par, closed=True, facecolor=BLUE, alpha=0.18, edgecolor=BLUE))
    arrow(ax, v1, BLUE, str(tuple(int(x) for x in v1)))
    arrow(ax, v2, ORANGE, str(tuple(int(x) for x in v2)))
    ax.set_title(title)
    equal(ax, 5.5)
fig.suptitle("Sides stay parallel: stretch x2 horizontally, x3 diagonally", y=1.02)
save(fig, "chart-eigenbasis.png")

# 6. Eigenvectors keep their direction, other vectors do not
fig, ax = plt.subplots(figsize=(5.5, 5))
M = np.array([[2., 1.], [0., 3.]])
for v, c, lab in [((1, 0), BLUE, "eigenvector (1,0)"),
                  ((1, 1), GREEN, "eigenvector (1,1)"),
                  ((-1, 2), RED, "not an eigenvector (-1,2)")]:
    v = np.array(v, dtype=float)
    arrow(ax, v, c, lab)
    arrow(ax, M @ v / 2, c, None, ls="--")  # halved so it fits; direction is the point
ax.set_title("Solid: v.  Dashed: direction of A v (drawn at half length)\n"
             "Eigenvectors stay on their own line; (-1,2) turns to (0,6)")
equal(ax, 3.2)
save(fig, "chart-eigenvector-stretch.png")

# 7. Characteristic polynomial
fig, ax = plt.subplots(figsize=(6, 4))
lam = np.linspace(-0.5, 4.5, 300)
ax.plot(lam, (2 - lam) * (3 - lam), color=BLUE, lw=2)
ax.axhline(0, color=GREY, lw=0.8)
for r in (2, 3):
    ax.plot([r], [0], "o", color=RED)
    ax.annotate(f"lambda = {r}", (r, 0), textcoords="offset points", xytext=(-18, 12))
ax.set_xlabel("lambda")
ax.set_ylabel("det(A - lambda I)")
ax.set_title("Characteristic polynomial (2 - lambda)(3 - lambda)\nroots are the eigenvalues")
save(fig, "chart-characteristic-polynomial.png")

# Shared demo data (same seed/recipe as week04_code.py section 11)
rng = np.random.default_rng(7)
n = 200
base = rng.normal(0, 1, n)
X = np.column_stack([2.0 * base + rng.normal(0, 0.6, n),
                     1.0 * base + rng.normal(0, 0.6, n)])
Xc = X - X.mean(axis=0)
C = Xc.T @ Xc / (n - 1)
vals, vecs = np.linalg.eigh(C)
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]

# 8. Projection onto y = x
fig, ax = plt.subplots(figsize=(5.5, 5))
t = np.linspace(-2, 2.5, 10)
ax.plot(t, t, color=GREY, ls="--", label="line y = x")
pts = np.array([[1.0, 1.0], [1.2, 1.6]])
u = np.array([1., 1.]) / np.sqrt(2)
proj = (pts @ u)[:, None] * u
for p, q in zip(pts, proj):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=RED, lw=1.2)
ax.scatter(pts[:, 0], pts[:, 1], color=BLUE, zorder=3, label="original points")
ax.scatter(proj[:, 0], proj[:, 1], color=ORANGE, zorder=3, label="projected points")
for p, s in zip(pts, ["(1,1) -> 1.4142", "(1.2,1.6) -> 1.9799"]):
    ax.annotate(s, p, textcoords="offset points", xytext=(8, 8))
ax.legend(loc="upper left")
ax.set_title("Projection onto y = x: one number per point\n(distance along the line)")
equal(ax, 2.6)
save(fig, "chart-projection-line.png")

# 9. Spread after projecting in different directions
fig, axes = plt.subplots(4, 1, figsize=(7.5, 5), sharex=True)
directions = [("x-axis", np.array([1., 0.])),
              ("y-axis", np.array([0., 1.])),
              ("direction (1,-1)", np.array([1., -1.]) / np.sqrt(2)),
              ("PC1 direction (best)", vecs[:, 0])]
for ax, (name, d) in zip(axes, directions):
    z = Xc @ d
    ax.scatter(z, np.zeros_like(z) + rng.normal(0, 0.04, n), s=10, color=BLUE, alpha=0.6)
    ax.set_yticks([])
    ax.set_ylabel(f"{name}\nvar = {z.var(ddof=1):.2f}", rotation=0, ha="right", va="center")
axes[-1].set_xlabel("projected coordinate")
fig.suptitle("Same centred data, four projection directions: more spread = more variance kept")
save(fig, "chart-projection-spread.png")

# 10. Variance / covariance: negative, zero, positive trend
fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), sharex=True, sharey=True)
r2 = np.random.default_rng(3)
xs = r2.normal(0, 1, 120)
for ax, ys, title in [
    (axes[0], -xs + r2.normal(0, 0.5, 120), "negative covariance"),
    (axes[1], r2.normal(0, 1, 120), "covariance near zero"),
    (axes[2], xs + r2.normal(0, 0.5, 120), "positive covariance"),
]:
    ax.scatter(xs, ys, s=14, color=BLUE, alpha=0.6)
    cov = np.cov(xs, ys, ddof=1)[0, 1]
    ax.set_title(f"{title}\ncov = {cov:.2f}")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
save(fig, "chart-variance-covariance.png")

# 11. Covariance matrix: same variances, different covariance
fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharex=True, sharey=True)
for ax, cov in zip(axes, [-1.5, 0.0, 1.5]):
    Cm = np.array([[3.0, cov], [cov, 1.0]])
    r3 = np.random.default_rng(11)
    data = r3.multivariate_normal([0, 0], Cm, size=250)
    ax.scatter(data[:, 0], data[:, 1], s=10, color=BLUE, alpha=0.5)
    ax.set_title(f"C = [[3, {cov:g}], [{cov:g}, 1]]")
    ax.set_aspect("equal")
fig.suptitle("Same diagonal (variances 3 and 1), different off-diagonal covariance")
save(fig, "chart-covariance-trends.png")

# 12. PCA principal axes on scattered data
fig, ax = plt.subplots(figsize=(6, 5))
ax.scatter(Xc[:, 0], Xc[:, 1], s=16, color=BLUE, alpha=0.55, label="centred data")
for i, c in enumerate([RED, GREEN]):
    d = vecs[:, i] * np.sqrt(vals[i]) * 2
    ax.annotate("", xy=d, xytext=-d,
                arrowprops=dict(arrowstyle="<->", color=c, lw=2.5))
    ax.annotate(f"PC{i+1} (var {vals[i]:.2f})", d,
                textcoords="offset points", xytext=(8, 8), color=c)
ax.legend(loc="upper left")
ax.set_title("Principal components: orthogonal axes,\nPC1 along the greatest spread")
ax.set_aspect("equal")
save(fig, "chart-pca-principal-axes.png")

# 13. Explained variance (lecture covariance matrix [[9,4],[4,3]])
fig, ax = plt.subplots(figsize=(6, 4))
eig = np.array([11.0, 1.0])
ax.bar(["PC1", "PC2"], eig, color=[RED, GREEN], alpha=0.8)
for i, v in enumerate(eig):
    ax.annotate(f"{v:.0f}  ({v / eig.sum():.1%})", (i, v),
                textcoords="offset points", xytext=(-22, 6))
ax.set_ylabel("eigenvalue = variance along that component")
ax.set_title("Lecture example C = [[9,4],[4,3]]: keeping PC1\nkeeps 11/12 = 91.7% of the total variance")
save(fig, "chart-explained-variance.png")

# 14. Covariance matrix maps the unit circle to an ellipse
fig, ax = plt.subplots(figsize=(6, 5.5))
theta = np.linspace(0, 2 * np.pi, 300)
circle = np.column_stack([np.cos(theta), np.sin(theta)])
Clec = np.array([[9., 4.], [4., 3.]])
ellipse = circle @ Clec.T
ax.plot(circle[:, 0], circle[:, 1], color=BLUE, lw=2, label="unit circle")
ax.plot(ellipse[:, 0], ellipse[:, 1], color=ORANGE, lw=2, label="image under C = [[9,4],[4,3]]")
for v, lam, c, lab in [(np.array([2., 1.]), 11, RED, "eigenvector (2,1), lambda=11"),
                       (np.array([-1., 2.]), 1, GREEN, "eigenvector (-1,2), lambda=1")]:
    u = v / np.linalg.norm(v)
    ax.annotate("", xy=lam * u, xytext=-lam * u,
                arrowprops=dict(arrowstyle="<->", color=c, lw=2))
    ax.annotate(lab, lam * u, textcoords="offset points",
                xytext=(-150, 10) if lam == 11 else (8, 8), color=c)
ax.legend(loc="upper left")
ax.set_title("C stretches the unit circle into an ellipse;\nlongest axis = largest eigenvalue direction")
ax.set_aspect("equal")
save(fig, "chart-covariance-ellipse.png")

# 15. Markov chain converging to equilibrium
fig, ax = plt.subplots(figsize=(7, 4.2))
P = np.array([[0.80, 0.45, 0.30],
              [0.15, 0.35, 0.40],
              [0.05, 0.20, 0.30]])
state = np.array([0., 1., 0.])
history = [state.copy()]
for _ in range(14):
    state = P @ state
    history.append(state.copy())
history = np.array(history)
for i, (name, c) in enumerate(zip(["sunny", "cloudy", "rainy"], [ORANGE, BLUE, GREEN])):
    ax.plot(history[:, i], "o-", color=c, label=name)
for eq in [2 / 3, 2 / 9, 1 / 9]:
    ax.axhline(eq, color=GREY, ls="--", lw=0.9)
ax.set_xlabel("days ahead (starting cloudy)")
ax.set_ylabel("probability")
ax.set_title("Weather Markov chain settling at equilibrium (2/3, 2/9, 1/9)")
ax.legend()
save(fig, "chart-markov-convergence.png")

print("done:", len(os.listdir(OUT)), "charts in", OUT)
