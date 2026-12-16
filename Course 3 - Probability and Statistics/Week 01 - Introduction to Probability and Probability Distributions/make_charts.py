"""
Week 01 charts. Run from anywhere:
    python make_charts.py
PNGs are written into the Charts/ folder next to this file.
"""

import os
from math import comb, prod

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
GRAY = "#718096"


def save(fig, name):
    path = os.path.join(CHARTS, name)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


# 03-04: probability = favorable / total. Soccer 3/10, P(HH)=1/4,
# P(HHH)=1/8; one die uniform 1/6, two-dice sums triangular over 36.
def chart_probability_basics():
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
    ax = axes[0]
    ax.bar(["soccer", "not soccer"], [0.3, 0.7], color=[GREEN, GRAY])
    ax.set_ylim(0, 1)
    ax.set_title("10 kids, 3 play soccer\nP(soccer) = 3/10 = 0.3")
    ax.set_ylabel("probability")

    ax = axes[1]
    labels = ["P(H)", "P(HH)", "P(HHH)", "P(6)", "P(6,6)"]
    vals = [1 / 2, 1 / 4, 1 / 8, 1 / 6, 1 / 36]
    ax.bar(labels, vals, color=BLUE)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.015, f"{v:.3f}", ha="center", fontsize=8)
    ax.set_ylim(0, 0.6)
    ax.set_title("More conditions,\nsmaller probability")

    ax = axes[2]
    sums = np.arange(2, 13)
    counts = np.array([6 - abs(s - 7) for s in sums])
    ax.bar(sums, counts / 36, color=ORANGE)
    ax.set_xticks(sums)
    ax.set_title("Two dice: P(sum = s)\n36 equally likely pairs")
    ax.set_xlabel("sum")
    fig.tight_layout()
    save(fig, "chart-probability-basics.png")


# 05-07: complement P(A') = 1 - P(A); disjoint union adds;
# joint union subtracts the double-counted intersection.
def chart_complement_sum_rules():
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
    ax = axes[0]
    ax.barh(["soccer"], [0.3], color=GREEN, label="P(A) = 0.3")
    ax.barh(["soccer"], [0.7], left=[0.3], color=GRAY, label="P(A') = 0.7")
    ax.barh(["HHH"], [0.125], color=BLUE, label="P(HHH) = 1/8")
    ax.barh(["HHH"], [0.875], left=[0.125], color="#cbd5e0",
            label="P(not HHH) = 7/8")
    ax.set_xlim(0, 1)
    ax.set_title("Complement: P(A') = 1 - P(A)")
    ax.legend(fontsize=7, loc="lower right")

    ax = axes[1]
    ax.barh(["disjoint"], [0.3], color=GREEN, label="soccer 0.3")
    ax.barh(["disjoint"], [0.4], left=[0.3], color=ORANGE,
            label="basketball 0.4")
    ax.barh(["disjoint"], [0.3], left=[0.7], color="#e2e8f0", label="neither")
    ax.set_xlim(0, 1)
    ax.set_title("Disjoint (one sport only)\nP(S or B) = 0.3 + 0.4 = 0.7")
    ax.legend(fontsize=7, loc="lower right")

    ax = axes[2]
    # joint: 6 soccer, 5 basketball, 3 both, 2 neither (of 10)
    parts = [("soccer only", 0.3, GREEN), ("both", 0.3, RED),
             ("basketball only", 0.2, ORANGE), ("neither", 0.2, "#e2e8f0")]
    left = 0
    for label, v, c in parts:
        ax.barh(["joint"], [v], left=[left], color=c, label=f"{label} {v}")
        left += v
    ax.set_xlim(0, 1)
    ax.set_title("Joint (overlap 0.3)\nP(S or B) = 0.6 + 0.5 - 0.3 = 0.8")
    ax.legend(fontsize=7, loc="lower right")
    fig.tight_layout()
    save(fig, "chart-complement-sum-rules.png")


# 08: independence = product rule. P(S and room1) = 0.4 * 0.3 = 0.12;
# streaks (1/2)^n and (1/6)^n decay fast.
def chart_independence():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    # unit square split 0.4 / 0.6 horizontally, 0.3 / 0.7 vertically
    ax.add_patch(plt.Rectangle((0, 0), 0.4, 0.3, color=GREEN, alpha=0.85))
    ax.add_patch(plt.Rectangle((0.4, 0), 0.6, 0.3, color=GRAY, alpha=0.5))
    ax.add_patch(plt.Rectangle((0, 0.3), 0.4, 0.7, color=GREEN, alpha=0.3))
    ax.add_patch(plt.Rectangle((0.4, 0.3), 0.6, 0.7, color="#e2e8f0"))
    ax.text(0.2, 0.15, "0.4 x 0.3\n= 0.12", ha="center", va="center",
            color="white", fontsize=9)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.set_xlabel("soccer (0.4) | not soccer (0.6)")
    ax.set_ylabel("room 1 (0.3) below, room 2 above")
    ax.set_title("Independent: P(S and R1) = P(S) P(R1)")

    ax = axes[1]
    n = np.arange(1, 11)
    ax.plot(n, 0.5**n, "o-", color=BLUE, label="(1/2)^n  all heads")
    ax.plot(n, (1 / 6) ** n, "s-", color=RED, label="(1/6)^n  all sixes")
    ax.set_yscale("log")
    ax.set_xlabel("number of independent trials n")
    ax.set_ylabel("probability (log scale)")
    ax.set_title("Streaks: P(all n) = p^n\n(1/2)^5 = 1/32, (1/6)^10 ~ 1.7e-8")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-independence-product.png")


# 09: birthday problem. P(no match) = prod (365-i)/365.
def chart_birthday():
    ns = np.arange(1, 81)
    p_none = np.array([prod((365 - i) / 365 for i in range(n)) for n in ns])
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.plot(ns, p_none, color=BLUE, label="P(no shared birthday)")
    ax.plot(ns, 1 - p_none, color=RED, label="P(at least one match)")
    ax.axhline(0.5, color=GRAY, ls="--", lw=1)
    for n in [23, 30, 50]:
        p = prod((365 - i) / 365 for i in range(n))
        ax.scatter([n], [1 - p], color=RED, zorder=5)
        ax.annotate(f"n={n}: {1 - p:.3f}", (n, 1 - p),
                    xytext=(n + 2, 1 - p - 0.06), fontsize=9)
    ax.set_xlabel("number of people")
    ax.set_ylabel("probability")
    ax.set_title("Birthday problem (365 days, no Feb 29)\ncrosses 50% already at 23 people")
    ax.legend()
    fig.tight_layout()
    save(fig, "chart-birthday-problem.png")


# 10-11: conditioning shrinks the sample space; tree branch products.
def chart_conditional():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    labels = ["P(HH)", "P(HH | 1st H)", "P(HH | 1st T)",
              "P(sum 10)", "P(sum 10 | 1st 6)", "P(sum 10 | 1st 1)"]
    vals = [1 / 4, 1 / 2, 0, 3 / 36, 1 / 6, 0]
    ax.bar(labels, vals, color=[GRAY, BLUE, RED, GRAY, ORANGE, RED])
    ax.tick_params(axis="x", rotation=30, labelsize=8)
    for lbl in ax.get_xticklabels():
        lbl.set_ha("right")
    ax.set_ylim(0, 0.58)
    ax.set_ylabel("probability")
    ax.set_title("Conditioning changes the sample space")

    ax = axes[1]
    labels = ["S + shoes\n0.4x0.8", "S, no shoes\n0.4x0.2",
              "no S + shoes\n0.6x0.5", "no S, no shoes\n0.6x0.5"]
    vals = [0.32, 0.08, 0.30, 0.30]
    ax.bar(labels, vals, color=[GREEN, "#9ae6b4", ORANGE, "#fbd38d"])
    ax.tick_params(axis="x", labelsize=8)
    ax.set_ylim(0, 0.38)
    ax.set_title("Soccer / running-shoes tree\nbranch products sum to 1")
    fig.tight_layout()
    save(fig, "chart-conditional-probability.png")


# 12-13: rare disease. Of 1,000,000 people: 99 true positives vs
# 9,999 false positives, so P(sick | positive) ~ 0.0098.
def chart_bayes_disease():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    ax.bar(["true positives\n(sick, tested +)", "false positives\n(healthy, tested +)"],
           [99, 9999], color=[RED, GRAY])
    ax.set_yscale("log")
    ax.set_ylabel("people out of 1,000,000 (log scale)")
    ax.set_title("Who tests positive?\n99 vs 9,999")
    for i, v in enumerate([99, 9999]):
        ax.text(i, v * 1.3, f"{v:,}", ha="center")

    ax = axes[1]
    ax.bar(["prior\nP(sick)", "posterior\nP(sick | positive)"],
           [0.0001, 99 / 10098], color=[GRAY, RED])
    ax.set_ylabel("probability")
    ax.set_title("Prior 0.01% -> posterior ~0.98%\nstill under 1%")
    for i, v in enumerate([0.0001, 99 / 10098]):
        ax.text(i, v + 0.0004, f"{v:.4f}", ha="center")
    fig.tight_layout()
    save(fig, "chart-bayes-disease.png")


# 14-16: spam prior 0.2 -> +lottery 0.583 -> +winning (naive) 0.913.
def chart_bayes_spam():
    fig, ax = plt.subplots(figsize=(7.5, 4))
    labels = ["prior\nP(spam)", "posterior\nP(spam | lottery)",
              "naive Bayes\nP(spam | lottery + winning)"]
    vals = [0.2, 14 / 24, 0.913]
    ax.bar(labels, vals, color=[GRAY, BLUE, GREEN])
    ax.set_ylim(0, 1)
    ax.set_ylabel("probability email is spam")
    ax.set_title("Each piece of evidence updates the probability")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.02, f"{v:.3f}", ha="center")
    fig.tight_layout()
    save(fig, "chart-bayes-spam-naive.png")


# 18-19: heads in n tosses. Left: own simulation, 500 repeats of
# 10 tosses (seed 42) vs exact PMF. Right: exact PMFs for n = 3, 4, 5.
def chart_random_variable_pmf():
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
    rng = np.random.default_rng(42)
    heads = rng.binomial(10, 0.5, size=500)
    freq = np.bincount(heads, minlength=11) / 500
    exact = [stats.binom.pmf(k, 10, 0.5) for k in range(11)]
    ax = axes[0]
    ax.bar(np.arange(11) - 0.2, freq, width=0.4, color=GRAY,
           label="simulation freq. (500 x 10 tosses)")
    ax.bar(np.arange(11) + 0.2, exact, width=0.4, color=BLUE,
           label="exact PMF Bin(10, 0.5)")
    ax.set_xlabel("X = number of heads")
    ax.set_ylabel("probability")
    ax.set_title("Random variable X: histogram vs PMF")
    ax.legend(fontsize=8)

    ax = axes[1]
    for n, c in [(3, GREEN), (4, ORANGE), (5, BLUE)]:
        pmf = [comb(n, k) / 2**n for k in range(n + 1)]
        ax.plot(range(n + 1), pmf, "o-", color=c, label=f"n = {n}")
    ax.set_xlabel("number of heads")
    ax.set_ylabel("PMF p(x) = P(X = x)")
    ax.set_title("PMFs for 3, 4, 5 fair tosses\ncounts 1-3-3-1 / 1-4-6-4-1 / 1-5-10-10-5-1")
    ax.legend()
    fig.tight_layout()
    save(fig, "chart-random-variable-pmf.png")


# 20-22: binomial PMFs (fair, biased, die-as-coin) and Bernoulli.
def chart_binomial_bernoulli():
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6))
    ax = axes[0]
    for n, p, c, lbl in [(5, 0.5, BLUE, "Bin(5, 0.5) fair"),
                         (5, 0.3, ORANGE, "Bin(5, 0.3) biased")]:
        ks = np.arange(n + 1)
        ax.bar(ks + (0.2 if p == 0.3 else -0.2), stats.binom.pmf(ks, n, p),
               width=0.4, color=c, label=lbl)
    ax.set_xlabel("k heads"); ax.set_ylabel("P(X = k)")
    ax.set_title("Binomial PMF shifts left\nwhen p drops")
    ax.legend(fontsize=8)

    ax = axes[1]
    ks = np.arange(11)
    ax.bar(ks, stats.binom.pmf(ks, 10, 1 / 6), color=GREEN)
    ax.axvline(10 / 6, color=RED, ls="--", label="mean np = 1.67")
    ax.set_xlabel("k ones in 10 rolls")
    ax.set_title("Die as biased coin\nBin(10, 1/6)")
    ax.legend(fontsize=8)

    ax = axes[2]
    x = np.arange(2)
    ax.bar(x - 0.2, [0.5, 0.5], width=0.4, color=BLUE, label="coin p=0.5")
    ax.bar(x + 0.2, [5 / 6, 1 / 6], width=0.4, color=ORANGE,
           label="roll a 1, p=1/6")
    ax.set_xticks(x); ax.set_xticklabels(["X = 0 (failure)", "X = 1 (success)"])
    ax.set_ylim(0, 1)
    ax.set_title("Bernoulli(p): one trial")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-binomial-bernoulli.png")


# 23-24: finer bins approach a density curve; probability = area.
# Illustrative density on 0-5 min (call-wait shape from the lecture,
# exact heights are screen-only, so this curve is illustrative).
def chart_continuous_pdf():
    x = np.linspace(0, 5, 500)
    pdf = stats.beta.pdf(x / 5, 2.2, 3.5) / 5  # illustrative shape
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
    ax = axes[0]
    for width, alpha in [(1.0, 0.25), (0.5, 0.4), (0.25, 0.6)]:
        edges = np.arange(0, 5 + width, width)
        heights = [stats.beta.cdf(e / 5, 2.2, 3.5) for e in edges]
        heights = np.diff(heights) / width
        ax.bar(edges[:-1], heights, width=width, align="edge",
               alpha=alpha, color=BLUE, edgecolor="white",
               label=f"bin width {width:g} min")
    ax.plot(x, pdf, color=RED, lw=2, label="limiting curve = PDF")
    ax.set_xlabel("call wait (minutes)"); ax.set_ylabel("density")
    ax.set_title("Finer bins -> density curve\n(illustrative shape)")
    ax.legend(fontsize=8)

    ax = axes[1]
    # uniform 0-5 from Lecture 24: height 1/5, area 2-3 min = 0.2
    ax.fill_between([0, 5], [0.2, 0.2], color=BLUE, alpha=0.2)
    ax.fill_between([2, 3], [0.2, 0.2], color=ORANGE, alpha=0.85,
                    label="P(2 to 3 min) = area = 0.2")
    ax.plot([0, 0, 5, 5], [0, 0.2, 0.2, 0], color=BLUE, lw=2)
    ax.set_xlim(-0.3, 5.3); ax.set_ylim(0, 0.3)
    ax.set_xlabel("call wait (minutes)"); ax.set_ylabel("PDF f(t) = 1/5")
    ax.set_title("Probability is area under the PDF\nP(exactly 2 min) = 0")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-continuous-pdf.png")


# 25: CDF F(x) = P(X <= x). Continuous: smooth S-curve; discrete: jumps.
def chart_cdf():
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6))
    x = np.linspace(-3.5, 3.5, 500)
    ax = axes[0]
    ax.plot(x, stats.norm.pdf(x), color=BLUE)
    ax.fill_between(x[x <= 1], stats.norm.pdf(x[x <= 1]), color=BLUE,
                    alpha=0.35, label="area up to x=1")
    ax.set_title("PDF f(x) (standard normal)")
    ax.legend(fontsize=8)

    ax = axes[1]
    ax.plot(x, stats.norm.cdf(x), color=RED)
    ax.scatter([1], [stats.norm.cdf(1)], color=RED, zorder=5)
    ax.annotate(f"F(1) = {stats.norm.cdf(1):.3f}", (1, stats.norm.cdf(1)),
                xytext=(-2.8, 0.82))
    ax.set_ylim(0, 1)
    ax.set_title("CDF F(x) = P(X <= x)\n0 at -inf, 1 at +inf, never decreases")

    ax = axes[2]
    ks = np.arange(6)
    pmf = [comb(5, k) / 32 for k in ks]
    cdf = np.cumsum(pmf)
    for k in ks:
        lo = cdf[k - 1] if k > 0 else 0
        ax.plot([k, k], [lo, cdf[k]], color=GREEN, lw=2)  # jump
        ax.plot([k, k + 1], [cdf[k], cdf[k]], color=GREEN, lw=2)
    ax.set_xlim(-0.5, 5.5); ax.set_ylim(0, 1.05)
    ax.set_xlabel("k heads in 5 tosses")
    ax.set_title("Discrete CDF: jumps of\nheight P(X = k)")
    fig.tight_layout()
    save(fig, "chart-cdf.png")


# 26: uniform PDF height 1/(b-a); CDF is a straight ramp.
def chart_uniform():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    for a, b, c in [(0, 15, BLUE), (0, 10, ORANGE), (0, 5, GREEN)]:
        h = 1 / (b - a)
        ax.plot([a, a, b, b], [0, h, h, 0], color=c, lw=2,
                label=f"Uniform({a},{b}), height 1/{b-a} = {h:.3f}")
    ax.set_xlabel("wait (minutes)"); ax.set_ylabel("PDF")
    ax.set_title("Wider interval, lower height\n(area stays 1)")
    ax.legend(fontsize=8)

    ax = axes[1]
    ax.plot([-0.2, 0, 1, 1.2], [0, 0, 1, 1], color=RED, lw=2)
    ax.set_xlabel("x"); ax.set_ylabel("CDF F(x)")
    ax.set_title("Uniform(0,1) CDF: F(x) = x on [0,1]\ngeneral: F(x) = (x-a)/(b-a)")
    fig.tight_layout()
    save(fig, "chart-uniform.png")


# 27: normal curves for different mu/sigma; 68-95-99.7 shading.
def chart_normal():
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
    ax = axes[0]
    x = np.linspace(-6, 10, 600)
    for mu, sigma, c in [(0, 1, BLUE), (2, 3, ORANGE), (2, 1, GREEN)]:
        ax.plot(x, stats.norm.pdf(x, mu, sigma), color=c, lw=2,
                label=f"mu={mu}, sigma={sigma}")
    ax.set_xlabel("x"); ax.set_ylabel("PDF")
    ax.set_title("mu moves the center,\nsigma controls the spread")
    ax.legend(fontsize=8)

    ax = axes[1]
    x = np.linspace(-4, 4, 600)
    y = stats.norm.pdf(x)
    ax.plot(x, y, color=BLUE, lw=2)
    for k, alpha, lbl in [(3, 0.15, "99.73% within 3 sigma"),
                          (2, 0.3, "95.45% within 2 sigma"),
                          (1, 0.55, "68.27% within 1 sigma")]:
        m = np.abs(x) <= k
        ax.fill_between(x[m], y[m], color=BLUE, alpha=alpha, label=lbl)
    ax.set_xlabel("z (standard normal)"); ax.set_ylabel("PDF")
    ax.set_title("Standard normal N(0,1)\n68-95-99.7 rule")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-normal.png")


# 28: chi-squared = sum of k squared standard normals.
def chart_chi_squared():
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    x = np.linspace(0.01, 25, 600)
    for k, c in [(1, RED), (2, ORANGE), (5, BLUE), (10, GREEN)]:
        ax.plot(x, stats.chi2.pdf(x, df=k), color=c, lw=2,
                label=f"k = {k} (mean {k})")
    ax.set_xlabel("w = Z1^2 + ... + Zk^2")
    ax.set_ylabel("PDF")
    ax.set_title("Chi-squared distributions\nlarger k: more spread, more symmetric")
    ax.legend()
    fig.tight_layout()
    save(fig, "chart-chi-squared.png")


# 29: sampling. Left: color strip 0.3/0.5/0.2 with uniform draws.
# Right: inverse-CDF normal samples (seed 42) vs the PDF.
def chart_sampling():
    rng = np.random.default_rng(42)
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
    ax = axes[0]
    parts = [("green 0.3", 0.0, 0.3, GREEN), ("blue 0.5", 0.3, 0.8, BLUE),
             ("orange 0.2", 0.8, 1.0, ORANGE)]
    for label, lo, hi, c in parts:
        ax.barh([1], [hi - lo], left=[lo], color=c, alpha=0.75)
        ax.text((lo + hi) / 2, 1, label, ha="center", va="center",
                color="white", fontsize=9)
    draws = rng.random(12)
    ax.scatter(draws, np.full_like(draws, 0.55), color=RED, zorder=5,
               label="uniform draws u in [0,1)")
    ax.set_xlim(0, 1); ax.set_ylim(0.3, 1.4)
    ax.set_yticks([])
    ax.set_xlabel("u")
    ax.set_title("Discrete sampling: stack probabilities,\ndrop a uniform point")
    ax.legend(fontsize=8, loc="lower center")

    ax = axes[1]
    samples = stats.norm.ppf(rng.random(10000))
    ax.hist(samples, bins=40, density=True, color=GRAY, alpha=0.6,
            label="10,000 inverse-CDF samples")
    x = np.linspace(-4, 4, 400)
    ax.plot(x, stats.norm.pdf(x), color=RED, lw=2, label="standard normal PDF")
    ax.set_xlabel("x = F^{-1}(u)")
    ax.set_title("Continuous sampling via inverse CDF\n(seed 42)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, "chart-sampling-inverse-cdf.png")


if __name__ == "__main__":
    chart_probability_basics()
    chart_complement_sum_rules()
    chart_independence()
    chart_birthday()
    chart_conditional()
    chart_bayes_disease()
    chart_bayes_spam()
    chart_random_variable_pmf()
    chart_binomial_bernoulli()
    chart_continuous_pdf()
    chart_cdf()
    chart_uniform()
    chart_normal()
    chart_chi_squared()
    chart_sampling()
