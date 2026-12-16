"""
Week 04 charts. Run from anywhere:
    python make_charts.py
PNGs are written into the Charts/ folder next to this file.
"""

import math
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


def save(fig, name):
    path = os.path.join(CHARTS, name)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


# 01: 100 simulated 95% intervals for mu = 170 (sigma = 25, n = 49).
def chart_ci_coverage():
    # seed 4 gives 5 misses in 100, representative of the 95% level
    rng = np.random.default_rng(4)
    mu, sigma, n = 170.0, 25.0, 49
    means = rng.normal(mu, sigma / math.sqrt(n), 100)
    moe = stats.norm.ppf(0.975) * sigma / math.sqrt(n)
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    for i, m in enumerate(means):
        ok = abs(m - mu) <= moe
        ax.plot([m - moe, m + moe], [i, i],
                color=GREEN if ok else RED, lw=1.2, alpha=0.8)
        ax.plot(m, i, marker="o", ms=2.5, color=BLUE)
    ax.axvline(mu, color="black", lw=2, label="true $\\mu = 170$")
    misses = int(np.sum(np.abs(means - mu) > moe))
    ax.set_xlabel("height (cm)")
    ax.set_ylabel("simulated sample")
    ax.set_title(f"100 simulated 95% intervals ({misses} miss $\\mu$)")
    ax.legend(loc="lower right")
    save(fig, "chart-ci-coverage.png")


# 02: interval width grows with confidence level (xbar=170, sigma=25, n=49).
def chart_ci_width_confidence():
    levels = np.linspace(0.50, 0.999, 200)
    z = stats.norm.ppf(1 - (1 - levels) / 2)
    moe = z * 25 / 7
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(levels * 100, 2 * moe, color=BLUE, lw=2)
    for level in (0.70, 0.90, 0.95, 0.99):
        zz = stats.norm.ppf(1 - (1 - level) / 2)
        width = 2 * zz * 25 / 7
        ax.scatter([level * 100], [width], color=ORANGE, zorder=4)
        ax.annotate(f"{level:.0%}: {width:.1f} cm",
                    (level * 100, width), xytext=(4, 6),
                    textcoords="offset points", fontsize=9)
    ax.set_xlabel("confidence level (%)")
    ax.set_ylabel("interval width (cm)")
    ax.set_title("Higher confidence = wider interval ($\\sigma=25$, $n=49$)")
    save(fig, "chart-ci-width-confidence.png")


# 03: margin of error shrinks like 1/sqrt(n) (95%, sigma = 25).
def chart_margin_of_error_n():
    ns = np.arange(1, 301)
    moe = stats.norm.ppf(0.975) * 25 / np.sqrt(ns)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(ns, moe, color=BLUE, lw=2)
    for n in (1, 10, 49, 267):
        m = stats.norm.ppf(0.975) * 25 / math.sqrt(n)
        ax.scatter([n], [m], color=ORANGE, zorder=4)
        ax.annotate(f"n={n}: {m:.1f}", (n, m), xytext=(5, 6),
                    textcoords="offset points", fontsize=9)
    ax.axhline(3, color=RED, ls="--", lw=1.2, label="target MOE = 3 cm")
    ax.set_xlabel("sample size $n$")
    ax.set_ylabel("margin of error (cm)")
    ax.set_title("Margin of error vs sample size (95%, $\\sigma=25$)")
    ax.legend()
    save(fig, "chart-margin-of-error-n.png")


# 06: required sample size vs target margin of error (95%, sigma = 25).
def chart_sample_size():
    moes = np.linspace(1.5, 10, 200)
    ns = (stats.norm.ppf(0.975) * 25 / moes) ** 2
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(moes, ns, color=BLUE, lw=2)
    ax.scatter([7, 3], [49, 266.78], color=ORANGE, zorder=4)
    ax.annotate("MOE 7 cm: n = 49", (7, 49), xytext=(8, 8),
                textcoords="offset points", fontsize=9)
    ax.annotate("MOE 3 cm: n = 267", (3, 266.78), xytext=(8, -14),
                textcoords="offset points", fontsize=9)
    ax.set_xlabel("target margin of error (cm)")
    ax.set_ylabel("required sample size $n$")
    ax.set_title("Halving the margin of error quadruples $n$")
    save(fig, "chart-sample-size.png")


# 08/17: t distributions vs standard normal, by degrees of freedom.
def chart_t_vs_normal():
    x = np.linspace(-4, 4, 600)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(x, stats.norm.pdf(x), color="black", lw=2.2,
            label="standard normal")
    for df, color in ((1, RED), (5, ORANGE), (10, BLUE), (30, GREEN)):
        ax.plot(x, stats.t.pdf(x, df), lw=1.8, color=color,
                label=f"t, df = {df}")
    ax.set_xlabel("$x$")
    ax.set_ylabel("density")
    ax.set_title("Student t: heavier tails, approaching normal as df grows")
    ax.legend()
    save(fig, "chart-t-vs-normal.png")


# 11: Type I / Type II overlap. H0: mu=66.7, true mu=70, sigma=3, n=10,
# right-tailed alpha=0.05, critical value 68.260.
def chart_type_errors():
    se = 3 / math.sqrt(10)
    crit = 66.7 + stats.norm.ppf(0.95) * se
    x = np.linspace(63, 74, 600)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(x, stats.norm.pdf(x, 66.7, se), color=BLUE, lw=2,
            label="if $H_0$ true: $\\mu=66.7$")
    ax.plot(x, stats.norm.pdf(x, 70, se), color=ORANGE, lw=2,
            label="if true $\\mu=70$")
    xr = x[x >= crit]
    ax.fill_between(xr, stats.norm.pdf(xr, 66.7, se), color=RED,
                    alpha=0.45, label="Type I: $\\alpha=0.05$")
    xl = x[x <= crit]
    ax.fill_between(xl, stats.norm.pdf(xl, 70, se), color=ORANGE,
                    alpha=0.35, label="Type II: $\\beta\\approx0.033$")
    ax.axvline(crit, color="black", ls="--", lw=1.4)
    ax.annotate(f"critical value {crit:.2f}", (crit, 0.40),
                xytext=(6, 0), textcoords="offset points", fontsize=9)
    ax.set_xlabel("sample mean height (inches)")
    ax.set_ylabel("density")
    ax.set_title("Type I and Type II errors for the height test")
    ax.legend(fontsize=8.5)
    save(fig, "chart-type-errors.png")


# 12: rejection regions for right-, left- and two-tailed tests (alpha=.05).
def chart_tail_tests():
    x = np.linspace(-3.6, 3.6, 700)
    y = stats.norm.pdf(x)
    fig, axes = plt.subplots(1, 3, figsize=(8.5, 3.2), sharey=True)
    panels = [
        ("Right-tailed\n$H_1: \\mu > \\mu_0$", [(1.645, 3.6)]),
        ("Left-tailed\n$H_1: \\mu < \\mu_0$", [(-3.6, -1.645)]),
        ("Two-tailed\n$H_1: \\mu \\ne \\mu_0$",
         [(-3.6, -1.96), (1.96, 3.6)]),
    ]
    for ax, (title, regions) in zip(axes, panels):
        ax.plot(x, y, color=BLUE, lw=2)
        for lo, hi in regions:
            m = (x >= lo) & (x <= hi)
            ax.fill_between(x[m], y[m], color=RED, alpha=0.5)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("$z$")
    axes[0].set_ylabel("density")
    fig.suptitle("Rejection regions, $\\alpha = 0.05$ (red area = 0.05)")
    fig.tight_layout()
    save(fig, "chart-tail-tests.png")


# 13: p-value area for the height test (z observed = 1.836, right tail).
def chart_p_value():
    se = 3 / math.sqrt(10)
    z_obs = (68.442 - 66.7) / se
    p = stats.norm.sf(z_obs)
    x = np.linspace(-3.6, 3.6, 700)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(x, stats.norm.pdf(x), color=BLUE, lw=2,
            label="distribution of $z$ if $H_0$ true")
    m = x >= z_obs
    ax.fill_between(x[m], stats.norm.pdf(x[m]), color=RED, alpha=0.55,
                    label=f"p-value = {p:.4f}")
    ax.axvline(z_obs, color=RED, lw=1.6)
    ax.axvline(stats.norm.ppf(0.95), color="black", ls="--", lw=1.3,
               label="$\\alpha=0.05$ cutoff, $z=1.645$")
    ax.annotate(f"$z_{{obs}}={z_obs:.3f}$", (z_obs, 0.16),
                xytext=(8, 10), textcoords="offset points")
    ax.set_xlabel("$z$")
    ax.set_ylabel("density")
    ax.set_title("p-value: area at least as extreme, assuming $H_0$")
    ax.legend(fontsize=9)
    save(fig, "chart-p-value.png")


# 14: critical values on the xbar scale for alpha = 0.05 and 0.01.
def chart_critical_values():
    se = 3 / math.sqrt(10)
    x = np.linspace(63.5, 71.5, 700)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(x, stats.norm.pdf(x, 66.7, se), color=BLUE, lw=2,
            label="$\\bar{x}$ if $H_0$ true ($\\mu=66.7$)")
    for alpha, color in ((0.05, ORANGE), (0.01, RED)):
        crit = 66.7 + stats.norm.ppf(1 - alpha) * se
        m = x >= crit
        ax.fill_between(x[m], stats.norm.pdf(x[m], 66.7, se),
                        color=color, alpha=0.4)
        ax.axvline(crit, color=color, lw=1.8,
                   label=f"$\\alpha={alpha}$: reject if "
                         f"$\\bar{{x}} > {crit:.2f}$")
    ax.axvline(68.442, color=GREEN, lw=2,
               label="observed $\\bar{x}=68.442$")
    ax.set_xlabel("sample mean height (inches)")
    ax.set_ylabel("density")
    ax.set_title("Critical values: smaller $\\alpha$, higher bar")
    ax.legend(fontsize=9)
    save(fig, "chart-critical-values.png")


# 15: power curves for alpha = 0.01, 0.05, 0.10.
def chart_power_curve():
    se = 3 / math.sqrt(10)
    mus = np.linspace(66.7, 71.5, 300)
    fig, ax = plt.subplots(figsize=(6, 4))
    for alpha, color in ((0.01, RED), (0.05, BLUE), (0.10, GREEN)):
        crit = 66.7 + stats.norm.ppf(1 - alpha) * se
        power = stats.norm.sf((crit - mus) / se)
        ax.plot(mus, power, color=color, lw=2,
                label=f"$\\alpha = {alpha}$")
    ax.scatter([70], [stats.norm.sf(
        (66.7 + stats.norm.ppf(0.95) * se - 70) / se)],
        color=BLUE, zorder=4)
    ax.annotate("$\\mu=70$, $\\alpha=0.05$: power $\\approx0.967$",
                (70, 0.967), xytext=(-150, -22),
                textcoords="offset points", fontsize=9)
    ax.set_xlabel("true population mean $\\mu$ (inches)")
    ax.set_ylabel("power = $1-\\beta$")
    ax.set_title("Power of the right-tailed height test")
    ax.legend()
    save(fig, "chart-power-curve.png")


# 19: two-sample t: group means with standard errors, and the test.
def chart_two_sample_t():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6))
    groups = ["US\n(n=10)", "Argentina\n(n=9)"]
    means = [68.442, 65.949]
    ses = [3.113 / math.sqrt(10), 3.106 / math.sqrt(9)]
    axes[0].errorbar(groups, means, yerr=ses, fmt="o", color=BLUE,
                     ecolor=ORANGE, elinewidth=2, capsize=6, ms=7)
    axes[0].set_ylabel("mean height (inches)")
    axes[0].set_title("Group means $\\pm$ standard error")
    axes[0].set_ylim(63.5, 70.5)

    df = 16.80
    t_obs = 1.745
    x = np.linspace(-3.8, 3.8, 700)
    axes[1].plot(x, stats.t.pdf(x, df), color=BLUE, lw=2,
                 label=f"t distribution, df $\\approx$ {df}")
    m = x >= t_obs
    axes[1].fill_between(x[m], stats.t.pdf(x[m], df), color=RED,
                         alpha=0.55, label="right-tailed p = 0.0496")
    axes[1].axvline(t_obs, color=RED, lw=1.6)
    axes[1].annotate(f"$t_{{obs}}={t_obs}$", (t_obs, 0.14),
                     xytext=(6, 8), textcoords="offset points")
    axes[1].set_xlabel("$t$")
    axes[1].set_ylabel("density")
    axes[1].set_title("Two-sample t-test")
    axes[1].legend(fontsize=8.5)
    fig.tight_layout()
    save(fig, "chart-two-sample-t.png")


# 20: paired test as a one-sample t on differences (df = 9, t = 2.321).
# Individual differences were only shown on screen, so this plots the
# test itself, not invented participant data.
def chart_paired_differences():
    df, t_obs = 9, 2.321
    x = np.linspace(-4, 4, 700)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(x, stats.t.pdf(x, df), color=BLUE, lw=2,
            label="t distribution, df = 9 (if $H_0: \\mu_D=0$)")
    m = x >= t_obs
    ax.fill_between(x[m], stats.t.pdf(x[m], df), color=RED, alpha=0.55,
                    label="right-tailed p = 0.0227")
    ax.axvline(t_obs, color=RED, lw=1.6)
    ax.annotate(f"$t_{{obs}}={t_obs}$\n$\\bar{{D}}=1.09$, $s_D=1.485$",
                (t_obs, 0.12), xytext=(8, 12), textcoords="offset points")
    ax.set_xlabel("$t$")
    ax.set_ylabel("density")
    ax.set_title("Paired t-test on weight differences $D$ = before $-$ after")
    ax.legend(fontsize=9)
    save(fig, "chart-paired-differences.png")


# 21: A/B conversion rates with 95% intervals for each proportion.
def chart_ab_test():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6))
    labels = ["A: 20/80", "B: 8/20"]
    props = [0.25, 0.40]
    ns = [80, 20]
    moes = [1.96 * math.sqrt(p * (1 - p) / n) for p, n in zip(props, ns)]
    axes[0].errorbar(labels, props, yerr=moes, fmt="o", color=BLUE,
                     ecolor=ORANGE, elinewidth=2, capsize=6, ms=7)
    axes[0].set_ylabel("conversion rate")
    axes[0].set_title("Conversion rates, 95% CI each")
    axes[0].set_ylim(0, 0.75)

    z_obs = -1.336
    x = np.linspace(-3.6, 3.6, 700)
    axes[1].plot(x, stats.norm.pdf(x), color=BLUE, lw=2,
                 label="$z$ if $H_0: p_A=p_B$")
    m = x <= z_obs
    axes[1].fill_between(x[m], stats.norm.pdf(x[m]), color=RED,
                         alpha=0.55, label="left-tailed p = 0.091")
    axes[1].axvline(z_obs, color=RED, lw=1.6)
    axes[1].axvline(-1.645, color="black", ls="--", lw=1.3,
                    label="$\\alpha=0.05$ cutoff, $z=-1.645$")
    axes[1].set_xlabel("$z$")
    axes[1].set_ylabel("density")
    axes[1].set_title("Pooled two-proportion z-test")
    axes[1].legend(fontsize=8.5)
    fig.tight_layout()
    save(fig, "chart-ab-test.png")


if __name__ == "__main__":
    chart_ci_coverage()
    chart_ci_width_confidence()
    chart_margin_of_error_n()
    chart_sample_size()
    chart_t_vs_normal()
    chart_type_errors()
    chart_tail_tests()
    chart_p_value()
    chart_critical_values()
    chart_power_curve()
    chart_two_sample_t()
    chart_paired_differences()
    chart_ab_test()
