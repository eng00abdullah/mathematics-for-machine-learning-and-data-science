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


def tangent(ax, x0, y0, slope, half=1.0, color=ORANGE, label=None):
    xs = np.array([x0 - half, x0 + half])
    ax.plot(xs, y0 + slope * (xs - x0), color=color, lw=1.6, label=label)


# 04-05: average velocity is a secant slope; shrinking the interval
# turns the secant into the tangent. Points from the lecture:
# (10 s, 122 m), (15 s, 202 m) -> 80/5 = 16 m/s;
# (12 s, 155 m), (13 s, 170 m) -> 15/1 = 15 m/s.
def chart_average_velocity():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    ax.plot([10, 15], [122, 202], "o-", color=BLUE)
    ax.annotate("(10, 122)", (10, 122), xytext=(10.2, 128), color=BLUE)
    ax.annotate("(15, 202)", (15, 202), xytext=(13.6, 206), color=BLUE)
    ax.set_title("Secant slope = average velocity\n(202-122)/(15-10) = 16 m/s")
    ax.set_xlabel("time t (s)"); ax.set_ylabel("distance x (m)")

    ax = axes[1]
    t = np.linspace(0, 3, 200)
    ax.plot(t, t**2, color=BLUE, label="curve f(t)")
    for dx, ls in [(1.5, ":"), (1.0, "--"), (0.5, "-.")]:
        ax.plot([1, 1 + dx], [1, (1 + dx)**2], ls, color="gray", lw=1.2,
                label=f"secant, dt = {dx}")
    tangent(ax, 1, 1, 2, half=1.1, color=RED, label="tangent (limit)")
    ax.scatter([1], [1], color=RED, zorder=5)
    ax.set_title("Shrinking the interval:\nsecants approach the tangent")
    ax.set_xlabel("t"); ax.set_ylabel("f(t)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-average-velocity-secant.png")


# 06: maxima/minima happen where the tangent is horizontal (slope 0).
# Illustrative trajectory in the spirit of the lecture (farthest = 50).
def chart_maxima_minima():
    t = np.linspace(0, 10, 600)
    x = 25 + 25 * np.sin(1.15 * t - 0.6) * np.exp(-0.03 * t)
    x = x * 50 / x.max()
    dx = np.gradient(x, t)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(t, x, color=BLUE, label="distance from start")
    # local extrema: derivative sign changes
    idx = [i for i in range(1, len(t) - 1)
           if dx[i - 1] * dx[i + 1] < 0]
    # thin out duplicates from the numerical gradient
    picked = []
    for i in idx:
        if not picked or t[i] - t[picked[-1]] > 0.5:
            picked.append(i)
    ax.scatter(t[picked], x[picked], color=RED, zorder=5,
               label="horizontal tangent: velocity = 0")
    for i in picked:
        tangent(ax, t[i], x[i], 0, half=0.45, color=RED)
    imax = int(np.argmax(x))
    ax.annotate("farthest point (50):\nalso a stopped point",
                (t[imax], x[imax]), xytext=(t[imax] + 0.7, x[imax] - 9),
                arrowprops=dict(arrowstyle="->", color=RED), color=RED)
    ax.set_xlabel("time"); ax.set_ylabel("distance")
    ax.set_title("Maxima and minima have slope zero")
    ax.legend(fontsize=8)
    save(fig, "chart-maxima-minima.png")


# 09: f(x) = x^2 and its derivative f'(x) = 2x.
def chart_quadratic():
    x = np.linspace(-2, 2, 300)
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharex=True)
    ax = axes[0]
    ax.plot(x, x**2, color=BLUE, label="f(x) = x^2")
    for x0 in [-1, 0, 1]:
        tangent(ax, x0, x0**2, 2 * x0, half=0.8)
        ax.scatter([x0], [x0**2], color=ORANGE, zorder=5)
        ax.annotate(f"slope {2*x0}", (x0, x0**2),
                    xytext=(x0 + 0.12, x0**2 + 0.35), color=ORANGE)
    ax.set_title("Tangents to x^2")
    ax.set_xlabel("x"); ax.legend(fontsize=8)
    ax = axes[1]
    ax.plot(x, 2 * x, color=GREEN, label="f'(x) = 2x")
    ax.axhline(0, color="black", lw=0.6)
    ax.set_title("The derivative is a line:\nnegative left, positive right")
    ax.set_xlabel("x"); ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-quadratic-derivative.png")


# 11: the power rule on x^2, x^3 and 1/x = x^-1.
def chart_power_rule():
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
    x = np.linspace(-1.6, 1.6, 300)
    axes[0].plot(x, x**2, color=BLUE, label="x^2")
    axes[0].plot(x, 2 * x, color=ORANGE, ls="--", label="derivative 2x")
    axes[0].set_title("(x^2)' = 2x")
    axes[1].plot(x, x**3, color=BLUE, label="x^3")
    axes[1].plot(x, 3 * x**2, color=ORANGE, ls="--", label="derivative 3x^2")
    axes[1].set_title("(x^3)' = 3x^2")
    xp = np.linspace(0.35, 2.5, 300)
    axes[2].plot(xp, 1 / xp, color=BLUE, label="1/x = x^-1")
    axes[2].plot(xp, -1 / xp**2, color=ORANGE, ls="--",
                 label="derivative -x^-2")
    tangent(axes[2], 1, 1, -1, half=0.7, color=RED)
    axes[2].scatter([1], [1], color=RED, zorder=5)
    axes[2].annotate("slope -1 at x = 1", (1, 1), xytext=(1.25, 1.55),
                     color=RED)
    axes[2].set_title("(x^-1)' = -x^-2")
    for ax in axes:
        ax.axhline(0, color="black", lw=0.6)
        ax.axvline(0, color="black", lw=0.6)
        ax.set_xlabel("x"); ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-power-rule.png")


# 12: inverse functions reflect over y = x; slopes are reciprocals.
# f(x) = x^2, g(y) = sqrt(y): at (1,1) slopes 2 and 1/2;
# at (2,4)/(4,2) slopes 4 and 1/4.
def chart_inverse():
    fig, ax = plt.subplots(figsize=(6.5, 5))
    x = np.linspace(0, 2.4, 300)
    ax.plot(x, x**2, color=BLUE, label="f(x) = x^2")
    ax.plot(x**2, x, color=GREEN, label="g(y) = sqrt(y)  (inverse)")
    lim = [0, 5.8]
    ax.plot(lim, lim, color="gray", ls=":", lw=1.2, label="y = x")
    tangent(ax, 1, 1, 2, half=0.55, color=BLUE)
    tangent(ax, 1, 1, 0.5, half=1.1, color=GREEN)
    tangent(ax, 2, 4, 4, half=0.35, color=BLUE)
    tangent(ax, 4, 2, 0.25, half=1.4, color=GREEN)
    ax.scatter([1, 2, 4], [1, 4, 2], color=RED, zorder=5)
    ax.annotate("slopes 2 and 1/2", (1, 1), xytext=(0.15, 2.1), color=RED)
    ax.annotate("slopes 4 and 1/4", (4, 2), xytext=(3.4, 3.4), color=RED)
    ax.set_xlim(0, 5.8); ax.set_ylim(0, 5.8)
    ax.set_aspect("equal")
    ax.set_xlabel("x / y"); ax.set_ylabel("y / x")
    ax.set_title("Inverse functions: reflection over y = x,\nslopes are reciprocals")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, "chart-inverse-reflection.png")


# 13: (sin x)' = cos x, (cos x)' = -sin x.
def chart_trig():
    x = np.linspace(-np.pi, np.pi, 400)
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharex=True, sharey=True)
    axes[0].plot(x, np.sin(x), color=BLUE, label="sin x")
    axes[0].plot(x, np.cos(x), color=ORANGE, ls="--",
                 label="derivative: cos x")
    axes[0].set_title("(sin x)' = cos x")
    axes[1].plot(x, np.cos(x), color=BLUE, label="cos x")
    axes[1].plot(x, -np.sin(x), color=ORANGE, ls="--",
                 label="derivative: -sin x")
    axes[1].set_title("(cos x)' = -sin x")
    for ax in axes:
        ax.axhline(0, color="black", lw=0.6)
        ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
        ax.set_xticklabels(["-pi", "-pi/2", "0", "pi/2", "pi"])
        ax.set_xlabel("x"); ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-trig-derivatives.png")


# 14: (1 + 1/n)^n -> e. Bank n compounds n times a year at 100%/n.
def chart_compounding():
    ns = np.array([1, 2, 3, 4, 5, 12, 52, 365, 1000, 10000])
    vals = (1 + 1 / ns) ** ns
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(ns, vals, "o-", color=BLUE, label="(1 + 1/n)^n  (bank n, $1 after 1 year)")
    ax.axhline(np.e, color=RED, ls="--", label="e = 2.71828...")
    for n, v in zip(ns[:6], vals[:6]):
        ax.annotate(f"n={n}: {v:.3f}", (n, v), xytext=(n + 0.4, v - 0.09),
                    fontsize=8, color=BLUE)
    ax.set_xscale("log")
    ax.set_xlabel("n = compoundings per year (log scale)")
    ax.set_ylabel("dollars after one year")
    ax.set_title("More compounding helps, but with a limit: e")
    ax.legend(fontsize=8)
    save(fig, "chart-compounding-e.png")


# 15-16: e^x is its own derivative; log x (its inverse) has
# derivative 1/x. Tangent at (2, e^2) has slope e^2 = 7.39;
# tangent to log at (e^2, 2) has slope 1/e^2 = 0.135.
def chart_exp_log():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    x = np.linspace(-1, 2.6, 300)
    ax.plot(x, np.exp(x), color=BLUE, label="e^x")
    tangent(ax, 2, np.exp(2), np.exp(2), half=0.55, color=ORANGE,
            label="tangent at x=2: slope e^2 = 7.39")
    ax.scatter([2], [np.exp(2)], color=RED, zorder=5)
    ax.annotate("(2, 7.39)", (2, np.exp(2)), xytext=(0.7, 9.5), color=RED)
    ax.set_title("(e^x)' = e^x: height = slope")
    ax.set_xlabel("x"); ax.legend(fontsize=8)
    ax = axes[1]
    y = np.linspace(0.15, 9, 300)
    ax.plot(y, np.log(y), color=GREEN, label="log y")
    ax.plot(y, 1 / y, color=ORANGE, ls="--", label="derivative: 1/y")
    tangent(ax, np.exp(2), 2, np.exp(-2), half=2.2, color=RED,
            label="tangent at y=e^2: slope 1/e^2 = 0.135")
    ax.scatter([np.exp(2)], [2], color=RED, zorder=5)
    ax.annotate("(7.39, 2)", (np.exp(2), 2), xytext=(5.2, 2.45), color=RED)
    ax.set_title("(log y)' = 1/y")
    ax.set_xlabel("y"); ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-exp-log-derivative.png")


# 17: three ways a derivative can fail to exist.
def chart_non_differentiable():
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
    x = np.linspace(-2, 2, 300)
    axes[0].plot(x, np.abs(x), color=BLUE)
    axes[0].scatter([0], [0], color=RED, zorder=5)
    axes[0].set_title("|x|: corner at x = 0\nleft slope -1, right slope +1")
    xl = np.linspace(-2, -1, 50)
    xr = np.linspace(-1, 2, 200)
    axes[1].plot(xl, np.full_like(xl, 2.0), color=BLUE)
    axes[1].plot(xr, xr + 1, color=BLUE)
    axes[1].scatter([-1], [2], color=BLUE, zorder=5)
    axes[1].scatter([-1], [0], facecolors="none", edgecolors=RED, s=70,
                    zorder=5)
    axes[1].set_title("jump discontinuity at x = -1\n(y = 2, then y = x + 1)")
    axes[2].plot(x, np.cbrt(x), color=BLUE)
    axes[2].axvline(0, color=RED, ls="--", lw=1.2)
    axes[2].scatter([0], [0], color=RED, zorder=5)
    axes[2].set_title("x^(1/3): vertical tangent at x = 0\n(slope would be infinite)")
    for ax in axes:
        ax.axhline(0, color="black", lw=0.6)
        ax.axvline(0, color="black", lw=0.6)
        ax.set_xlabel("x")
    fig.tight_layout()
    save(fig, "chart-non-differentiable.png")


# 22: optimization - slope sign tells you which way is downhill;
# zero-slope points are candidates (local minima), the lowest is global.
def chart_optimization():
    x = np.linspace(0, 10, 600)
    y = 0.06 * (x - 2)**2 + 1.6 * np.exp(-((x - 5.2)**2) / 1.2) \
        + 0.9 * np.exp(-((x - 8.0)**2) / 0.8) + 2
    dy = np.gradient(y, x)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(x, y, color=BLUE, label="temperature along the bench")
    idx = [i for i in range(1, len(x) - 1) if dy[i - 1] * dy[i + 1] < 0]
    picked = []
    for i in idx:
        if not picked or x[i] - x[picked[-1]] > 0.6:
            picked.append(i)
    minima = [i for i in picked if dy[i - 5] < 0 < dy[i + 5]]
    ax.scatter(x[minima], y[minima], color=RED, zorder=5,
               label="slope = 0: candidates (local minima)")
    for i in minima:
        tangent(ax, x[i], y[i], 0, half=0.5, color=RED)
    imin = minima[int(np.argmin(y[minima]))]
    ax.annotate("global minimum\n(coldest spot)", (x[imin], y[imin]),
                xytext=(x[imin] + 1.2, y[imin] + 1.3),
                arrowprops=dict(arrowstyle="->", color=RED), color=RED)
    ax.annotate("slope < 0:\nmove right, colder", (1.0, y[60]),
                xytext=(0.2, y[60] + 1.6), color=GREEN)
    ax.set_xlabel("position on the bench"); ax.set_ylabel("temperature")
    ax.set_title("Optimization: candidates have derivative zero")
    ax.legend(fontsize=8)
    save(fig, "chart-optimization-minima.png")


# 24-25: squared loss. Cost (x-a)^2 + (x-b)^2 + (x-c)^2 is minimized
# at the average. Illustrative positions a=1, b=4, c=7 -> optimum x=4.
def chart_squared_loss():
    a, b, c = 1, 4, 7
    x = np.linspace(-1, 9, 400)
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for pos, color in [(a, BLUE), (b, ORANGE), (c, GREEN)]:
        ax.plot(x, (x - pos)**2, color=color, lw=1.2, ls="--",
                label=f"(x - {pos})^2")
    total = (x - a)**2 + (x - b)**2 + (x - c)**2
    ax.plot(x, total, color="black", lw=2.2,
            label="total cost = sum of squares")
    xopt = (a + b + c) / 3
    ax.scatter([xopt], [(xopt - a)**2 + (xopt - b)**2 + (xopt - c)**2],
               color=RED, s=65, zorder=5)
    ax.annotate(f"minimum at the average\nx = (1+4+7)/3 = {xopt:.0f}",
                (xopt, 18), xytext=(4.6, 34),
                arrowprops=dict(arrowstyle="->", color=RED), color=RED)
    for pos in [a, b, c]:
        ax.axvline(pos, color="gray", lw=0.7, ls=":")
    ax.set_xlabel("house position x"); ax.set_ylabel("cost")
    ax.set_title("Squared loss: sum of parabolas is a parabola")
    ax.legend(fontsize=8)
    save(fig, "chart-squared-loss.png")


# 26: log-loss coin game. g(p) = p^7 (1-p)^3 and its log
# G(p) = 7 log p + 3 log(1-p) are both maximized at p = 0.7;
# the log-loss -G(p) is minimized there.
def chart_log_loss():
    p = np.linspace(0.02, 0.98, 500)
    g = p**7 * (1 - p)**3
    G = 7 * np.log(p) + 3 * np.log(1 - p)
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    ax.plot(p, g, color=BLUE, label="g(p) = p^7 (1-p)^3")
    ax.scatter([0.7], [0.7**7 * 0.3**3], color=RED, zorder=5)
    ax.annotate("max at p = 0.7\n0.00222", (0.7, 0.7**7 * 0.3**3),
                xytext=(0.38, 0.0019), color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_title("Probability of 7 heads, 3 tails")
    ax.set_xlabel("p = P(heads)"); ax.legend(fontsize=8)
    ax = axes[1]
    ax.plot(p, -G, color=GREEN, label="log-loss = -(7 log p + 3 log(1-p))")
    ax.scatter([0.7], [-(7 * np.log(0.7) + 3 * np.log(0.3))],
               color=RED, zorder=5)
    ax.annotate("minimum at p = 0.7", (0.7, 6.11), xytext=(0.35, 8.5),
                color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_title("Same optimum, easier derivative")
    ax.set_xlabel("p = P(heads)"); ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-log-loss.png")


if __name__ == "__main__":
    chart_average_velocity()
    chart_maxima_minima()
    chart_quadratic()
    chart_power_rule()
    chart_inverse()
    chart_trig()
    chart_compounding()
    chart_exp_log()
    chart_non_differentiable()
    chart_optimization()
    chart_squared_loss()
    chart_log_loss()
    print("done")
