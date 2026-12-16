"""
Week 02 charts. Run from anywhere:
    python make_charts.py
PNGs are written into the Charts/ folder next to this file.
Synthetic samples use fixed seeds and are labelled as synthetic in the notes.
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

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
PURPLE, GREY = "#6b46c1", "#718096"


def save(fig, name):
    path = os.path.join(CHARTS, name)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


# 01: kids' ages as balls on a beam, fulcrum at the mean 1.3.
def chart_expected_value_balance():
    ages = np.array([0, 1, 2, 3])
    counts = np.array([3, 2, 4, 1])
    fig, ax = plt.subplots(figsize=(6, 3.6))
    for age, c in zip(ages, counts):
        for j in range(c):
            ax.scatter(age, 0.35 + 0.32 * j, s=260, color=BLUE,
                       edgecolor="white", zorder=3)
        ax.text(age, -0.62, f"{c} kids\np = {c}/10", ha="center", fontsize=9)
    ax.plot([-0.7, 3.7], [0, 0], color=GREY, lw=3, solid_capstyle="round")
    ax.plot([1.3, 1.05, 1.55, 1.3], [0, -0.45, -0.45, 0], color=RED, lw=2)
    ax.axvline(1.3, color=RED, ls="--", lw=1.2)
    ax.annotate("balance point\nE[X] = 1.3", (1.3, 1.75), color=RED,
                ha="center", fontsize=10)
    ax.set_xlim(-0.8, 3.8)
    ax.set_ylim(-1.15, 2.15)
    ax.set_xticks(ages)
    ax.set_yticks([])
    ax.set_xlabel("age (years)")
    ax.set_title("Expected value = balance point of the distribution")
    save(fig, "chart-expected-value-balance.png")


# 02: mean/median/mode on a right-skewed curve and Binomial(5, 0.3).
def chart_mean_median_mode():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
    x = np.linspace(0, 8, 400)
    pdf = stats.lognorm.pdf(x, 0.7)          # mean 1.28, median 1, mode 0.61
    ax = axes[0]
    ax.plot(x, pdf, color=BLUE, lw=2)
    ax.fill_between(x, pdf, color=BLUE, alpha=0.15)
    for value, label, color in ((np.exp(-0.49), "mode", GREEN),
                                (1.0, "median", ORANGE),
                                (np.exp(0.245), "mean", RED)):
        ax.axvline(value, color=color, ls="--", lw=1.5, label=label)
    ax.set_xlim(0, 6)
    ax.set_xlabel("x")
    ax.set_ylabel("density")
    ax.set_title("Right-skewed: mode < median < mean")
    ax.legend(fontsize=8)

    ax = axes[1]
    k = np.arange(6)
    ax.bar(k, stats.binom.pmf(k, 5, 0.3), color=BLUE, alpha=0.8)
    ax.axvline(1.5, color=RED, ls="--", lw=1.5, label="mean = 1.5")
    ax.axvline(1.0, color=ORANGE, ls=":", lw=2,
               label="median = mode = 1")
    ax.set_xticks(k)
    ax.set_xlabel("heads in 5 flips")
    ax.set_ylabel("probability")
    ax.set_title("Binomial(5, 0.3)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-mean-median-mode.png")


# 05/06: same mean, different spread; normal sigma bands (empirical rule).
def chart_variance_spread():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
    ax = axes[0]
    for values, label, color, y in (
            ([-2, 2], "game 1: -2 / +2, Var = 4", BLUE, 1),
            ([-1, 3], "game 2: -1 / +3, Var = 4", ORANGE, 0)):
        ax.scatter(values, [y, y], s=130, color=color, label=label, zorder=3)
        ax.plot(values, [y, y], color=color, alpha=0.4)
    ax.axvline(0, color=BLUE, ls="--", lw=1)
    ax.axvline(1, color=ORANGE, ls="--", lw=1)
    ax.text(0, 1.28, "mean 0", color=BLUE, ha="center", fontsize=9)
    ax.text(1, -0.42, "mean 1", color=ORANGE, ha="center", fontsize=9)
    ax.set_ylim(-0.6, 1.5)
    ax.set_yticks([])
    ax.set_xlabel("winnings ($)")
    ax.set_title("Shifted, same spread: same variance")
    ax.legend(fontsize=8, loc="center", bbox_to_anchor=(0.5, 0.52))

    ax = axes[1]
    x = np.linspace(-4, 4, 400)
    ax.plot(x, stats.norm.pdf(x), color=BLUE, lw=2)
    for k, alpha in ((3, 0.08), (2, 0.14), (1, 0.25)):
        m = np.abs(x) <= k
        ax.fill_between(x[m], stats.norm.pdf(x[m]), color=BLUE, alpha=alpha)
    for k in (-3, -2, -1, 0, 1, 2, 3):
        ax.axvline(k, color=GREY, lw=0.8, ls=":")
    ax.set_xticks(range(-3, 4),
                  [r"$\mu-3\sigma$", r"$\mu-2\sigma$", r"$\mu-\sigma$",
                   r"$\mu$", r"$\sigma$", r"$2\sigma$", r"$3\sigma$"],
                  fontsize=8)
    ax.set_ylabel("density")
    ax.set_title("Normal: 68.3% / 95.4% / 99.7% within 1/2/3 sigma")
    fig.tight_layout()
    save(fig, "chart-variance-spread.png")


# 07: T ~ N(10, 2^2), L ~ N(5, 1^2), R = T + L ~ N(15, 5).
def chart_sum_of_gaussians():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4), sharey=True)
    x = np.linspace(0, 20, 500)
    axes[0].plot(x, stats.norm.pdf(x, 10, 2), color=BLUE, lw=2,
                 label="T: processing, mu=10, sigma=2")
    axes[0].plot(x, stats.norm.pdf(x, 5, 1), color=ORANGE, lw=2,
                 label="L: latency, mu=5, sigma=1")
    axes[0].set_xlabel("milliseconds")
    axes[0].set_ylabel("density")
    axes[0].set_title("The two parts (independent)")
    axes[0].legend(fontsize=8)

    rng = np.random.default_rng(7)
    r = rng.normal(10, 2, 10000) + rng.normal(5, 1, 10000)
    axes[1].hist(r, bins=45, density=True, color=GREEN, alpha=0.45,
                 label="10000 simulated sums")
    axes[1].plot(x, stats.norm.pdf(x, 15, np.sqrt(5)), color=GREEN, lw=2,
                 label="R: mu=15, sigma=sqrt(5)=2.236")
    axes[1].set_xlabel("milliseconds")
    axes[1].set_title("Sum is Gaussian, variances add")
    axes[1].legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-sum-of-gaussians.png")


# 08: centering then scaling: N(50, 10^2) -> N(0, 1).
def chart_standardization():
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 3.2))
    panels = ((50, 10, "X: mu=50, sigma=10", np.linspace(15, 85, 400)),
              (0, 10, "X - mu: mean 0, sigma=10", np.linspace(-35, 35, 400)),
              (0, 1, "Z = (X-mu)/sigma: mean 0, sigma=1",
               np.linspace(-3.5, 3.5, 400)))
    for ax, (mu, sigma, title, x) in zip(axes, panels):
        ax.plot(x, stats.norm.pdf(x, mu, sigma), color=BLUE, lw=2)
        ax.fill_between(x, stats.norm.pdf(x, mu, sigma), color=BLUE,
                        alpha=0.15)
        ax.axvline(mu, color=RED, ls="--", lw=1.2)
        ax.set_title(title, fontsize=9)
    axes[0].set_ylabel("density")
    fig.suptitle("Standardizing: subtract the mean, divide by sigma "
                 "(same shape, new scale)", fontsize=10)
    fig.tight_layout()
    save(fig, "chart-standardization.png")


# 10: positive / zero / negative skewness shapes.
def chart_skewness():
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 3.2), sharey=True)
    x = np.linspace(0, 8, 400)
    right = stats.lognorm.pdf(x, 0.7)
    axes[0].plot(x, right, color=BLUE, lw=2)
    axes[0].fill_between(x, right, color=BLUE, alpha=0.15)
    axes[0].set_title("positive skew\n(long right tail)", fontsize=9)
    xn = np.linspace(-4, 4, 400)
    axes[1].plot(xn, stats.norm.pdf(xn), color=GREEN, lw=2)
    axes[1].fill_between(xn, stats.norm.pdf(xn), color=GREEN, alpha=0.15)
    axes[1].set_title("skewness = 0\n(symmetric)", fontsize=9)
    axes[2].plot(-x[::-1], right[::-1], color=RED, lw=2)
    axes[2].fill_between(-x[::-1], right[::-1], color=RED, alpha=0.15)
    axes[2].set_title("negative skew\n(long left tail)", fontsize=9)
    axes[0].set_ylabel("density")
    fig.tight_layout()
    save(fig, "chart-skewness.png")


# 11: kurtosis games: same mean/variance/skewness, very different tails.
def chart_kurtosis():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4), sharey=True)
    axes[0].bar([-1, 1], [0.5, 0.5], width=0.35, color=BLUE)
    axes[0].set_xlim(-11, 11)
    axes[0].set_xlabel("winnings ($)")
    axes[0].set_ylabel("probability")
    axes[0].set_title("Game 1: kurtosis = 1", fontsize=10)
    axes[1].bar([-10, -0.1, 0.1, 10],
                [1 / 202, 100 / 202, 100 / 202, 1 / 202],
                width=[0.8, 0.35, 0.35, 0.8], color=RED)
    axes[1].set_xlim(-11, 11)
    axes[1].set_xlabel("winnings ($)")
    axes[1].set_title("Game 2: kurtosis = 99.01", fontsize=10)
    axes[1].annotate("tiny bars at -10 and +10\n(p = 1/202 each)",
                     (10, 0.03), xytext=(1.5, 0.30), fontsize=9,
                     arrowprops=dict(arrowstyle="->", color=RED))
    fig.suptitle("Same mean 0, variance 1, skewness 0 - tails differ",
                 fontsize=10)
    fig.tight_layout()
    save(fig, "chart-kurtosis.png")


# 13: box plot anatomy from the lecture's 12-sample quartiles.
def chart_box_plot():
    q1, med, q3, lo, hi = 18.35, 27.8, 52.95, 8.7, 75.0
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.add_patch(plt.Rectangle((q1, 0.32), q3 - q1, 0.36, facecolor=BLUE,
                               alpha=0.25, edgecolor=BLUE, lw=2))
    ax.plot([med, med], [0.32, 0.68], color=RED, lw=2.5)
    ax.plot([lo, q1], [0.5, 0.5], color=BLUE, lw=2)
    ax.plot([q3, hi], [0.5, 0.5], color=BLUE, lw=2)
    ax.plot([lo, lo], [0.4, 0.6], color=BLUE, lw=2)
    ax.plot([hi, hi], [0.4, 0.6], color=BLUE, lw=2)
    for value, label, y in ((lo, "min\n8.7", 0.82), (q1, "Q1\n18.35", 0.82),
                            (med, "median\n27.8", 0.82), (q3, "Q3\n52.95", 0.82),
                            (hi, "max\n75", 0.82)):
        ax.annotate(label, (value, 0.5), xytext=(value, y), ha="center",
                    fontsize=9,
                    arrowprops=dict(arrowstyle="->", color=GREY))
    ax.annotate("", xy=(q1, 0.24), xytext=(q3, 0.24),
                arrowprops=dict(arrowstyle="<->", color=GREEN))
    ax.text((q1 + q3) / 2, 0.15, "IQR = 34.6 (middle 50% of data)",
            ha="center", color=GREEN, fontsize=9)
    ax.set_xlim(0, 85)
    ax.set_ylim(0, 1.05)
    ax.set_yticks([])
    ax.set_xlabel("newspaper ad budget (12 samples from the lecture)")
    ax.set_title("Box plot: median much closer to Q1 than to Q3 = right skew")
    save(fig, "chart-box-plot.png")


# 14: KDE bandwidths on a synthetic seeded sample.
def chart_kde_bandwidth():
    rng = np.random.default_rng(11)
    sample = np.concatenate([rng.normal(-1.5, 0.7, 160),
                             rng.normal(1.5, 0.9, 140)])
    grid = np.linspace(-5, 5, 600)
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.hist(sample, bins=28, density=True, color=GREY, alpha=0.35,
            label="histogram (synthetic sample, n=300)")
    for factor, label, color in ((0.25, "bandwidth too small: spiky", RED),
                                 (1.0, "reasonable bandwidth", BLUE),
                                 (3.0, "bandwidth too large: oversmoothed",
                                  ORANGE)):
        kde = stats.gaussian_kde(sample, bw_method="silverman")
        kde.set_bandwidth(kde.factor * factor)
        ax.plot(grid, kde(grid), color=color, lw=2, label=label)
    ax.set_xlabel("x")
    ax.set_ylabel("density")
    ax.set_title("KDE: one small Gaussian per point, averaged")
    ax.legend(fontsize=8)
    save(fig, "chart-kde-bandwidth.png")


# 15: violin plots for two synthetic groups, with quartiles inside.
def chart_violin():
    rng = np.random.default_rng(21)
    groups = [rng.normal(0, 1, 400), np.exp(rng.normal(0, 0.6, 400))]
    fig, ax = plt.subplots(figsize=(5.6, 4))
    parts = ax.violinplot(groups, positions=[1, 2], widths=0.65,
                          showmeans=True, showmedians=True, showextrema=True)
    for body, color in zip(parts["bodies"], (BLUE, ORANGE)):
        body.set_facecolor(color)
        body.set_alpha(0.45)
    ax.set_xticks([1, 2], ["group A\n(symmetric, synthetic)",
                           "group B\n(right-skewed, synthetic)"])
    ax.set_ylabel("value")
    ax.set_title("Violin = KDE shape + summary marks inside")
    save(fig, "chart-violin.png")


# 16: QQ plots, normal vs skewed synthetic samples.
def chart_qq():
    rng = np.random.default_rng(11)
    normal_sample = rng.normal(0, 1, 500)
    skewed_sample = rng.exponential(1.0, 500)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.5))
    for ax, sample, title in (
            (axes[0], normal_sample, "Normal sample: points on the line"),
            (axes[1], skewed_sample,
             "Exponential sample: curve away from the line")):
        z = (sample - sample.mean()) / sample.std(ddof=1)
        (osm, osr), (slope, intercept, _) = stats.probplot(z, dist="norm")
        ax.scatter(osm, osr, s=12, color=BLUE, alpha=0.7)
        xs = np.array([osm.min(), osm.max()])
        ax.plot(xs, slope * xs + intercept, color=ORANGE, lw=2)
        ax.set_xlabel("theoretical quantiles (standard normal)")
        ax.set_ylabel("sample quantiles (standardized)")
        ax.set_title(title, fontsize=10)
    fig.tight_layout()
    save(fig, "chart-qq-plots.png")


# 17/20: children joint heatmap with both marginals.
def chart_joint_marginals():
    counts = np.array([[1, 2, 0, 0, 0, 0],
                       [0, 0, 2, 0, 0, 0],
                       [0, 0, 0, 0, 3, 1],
                       [0, 0, 0, 0, 0, 1]], dtype=float)
    joint = counts / counts.sum()
    ages, heights = [7, 8, 9, 10], [45, 46, 47, 48, 49, 50]
    fig = plt.figure(figsize=(7, 4.4))
    gs = fig.add_gridspec(2, 2, width_ratios=[4, 1], height_ratios=[1, 3],
                          hspace=0.08, wspace=0.08)
    ax_top = fig.add_subplot(gs[0, 0])
    ax_main = fig.add_subplot(gs[1, 0])
    ax_right = fig.add_subplot(gs[1, 1])

    ax_top.bar(range(6), joint.sum(axis=0), color=ORANGE, alpha=0.8)
    ax_top.set_xticks([])
    ax_top.set_ylabel("P(height)", fontsize=9)
    ax_top.set_title("Joint P(age, height) with marginals on the sides",
                     fontsize=10)

    im = ax_main.imshow(joint, cmap="Blues", vmin=0, vmax=0.32,
                        origin="lower", aspect="auto")
    for i in range(4):
        for j in range(6):
            ax_main.text(j, i, f"{joint[i, j]:.1f}", ha="center",
                         va="center",
                         color="white" if joint[i, j] > 0.15 else "black",
                         fontsize=9)
    ax_main.set_xticks(range(6), heights)
    ax_main.set_yticks(range(4), ages)
    ax_main.set_xlabel("height (inches)")
    ax_main.set_ylabel("age (years)")
    ax_main.grid(False)

    ax_right.barh(range(4), joint.sum(axis=1), color=GREEN, alpha=0.8)
    ax_right.set_yticks([])
    ax_right.set_xlabel("P(age)", fontsize=9)
    ax_main.set_xlim(-0.5, 5.5)
    ax_main.set_ylim(-0.5, 3.5)
    ax_top.set_xlim(-0.5, 5.5)
    ax_right.set_ylim(-0.5, 3.5)
    save(fig, "chart-joint-marginals.png")


# 22/25: covariance sign / correlation strength, synthetic scatters.
def chart_covariance_correlation():
    rng = np.random.default_rng(4)
    fig, axes = plt.subplots(1, 5, figsize=(8.4, 2.9), sharex=True,
                             sharey=True)
    for ax, rho in zip(axes, (-0.9, -0.5, 0.0, 0.5, 0.9)):
        x = rng.normal(0, 1, 220)
        y = rho * x + np.sqrt(1 - rho ** 2) * rng.normal(0, 1, 220)
        ax.scatter(x, y, s=9, color=BLUE, alpha=0.55)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.axvline(0, color=GREY, lw=0.8)
        ax.set_title(f"r = {rho:+.1f}", fontsize=10)
        ax.set_xticks([])
        ax.set_yticks([])
    fig.suptitle("Correlation: sign = direction, |r| = tightness "
                 "(synthetic data)", fontsize=10)
    fig.tight_layout()
    save(fig, "chart-covariance-correlation.png")


# 26: multivariate Gaussian contours for rho = 0, +0.8, -0.8.
def chart_multivariate_gaussian():
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 3.1), sharex=True,
                             sharey=True)
    grid = np.linspace(-3, 3, 160)
    xx, yy = np.meshgrid(grid, grid)
    pos = np.dstack((xx, yy))
    for ax, rho in zip(axes, (0.0, 0.8, -0.8)):
        sigma = np.array([[1.0, rho], [rho, 1.0]])
        density = stats.multivariate_normal([0, 0], sigma).pdf(pos)
        ax.contour(xx, yy, density, levels=6, cmap="viridis")
        ax.set_title(f"rho = {rho:+.1f}", fontsize=10)
        ax.set_xlabel("x1")
        ax.set_aspect("equal")
    axes[0].set_ylabel("x2")
    fig.suptitle("Multivariate Gaussian level curves: covariance tilts "
                 "the bell", fontsize=10)
    fig.tight_layout()
    save(fig, "chart-multivariate-gaussian.png")


if __name__ == "__main__":
    chart_expected_value_balance()
    chart_mean_median_mode()
    chart_variance_spread()
    chart_sum_of_gaussians()
    chart_standardization()
    chart_skewness()
    chart_kurtosis()
    chart_box_plot()
    chart_kde_bandwidth()
    chart_violin()
    chart_qq()
    chart_joint_marginals()
    chart_covariance_correlation()
    chart_multivariate_gaussian()
