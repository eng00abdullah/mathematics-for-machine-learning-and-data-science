"""
Week 03 charts. Run from anywhere:
    python make_charts.py
PNGs are written into the Charts/ folder next to this file.
"""

import itertools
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
rng = np.random.default_rng(42)


def save(fig, name):
    path = os.path.join(CHARTS, name)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


# 01: a population and two samples from it - random (representative)
# vs the shortest people only (biased). Illustrative heights.
def chart_population_vs_sample():
    pop = rng.normal(160, 8, size=1000)
    random_sample = rng.choice(pop, size=60, replace=False)
    shortest = np.sort(pop)[:60]
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), sharex=True)
    for ax, data, title, color in [
        (axes[0], pop, "Population (N = 1000)\nmean = %.1f" % pop.mean(), BLUE),
        (axes[1], random_sample, "Random sample (n = 60)\nmean = %.1f" % random_sample.mean(), GREEN),
        (axes[2], shortest, "Shortest 60 only (biased)\nmean = %.1f" % shortest.mean(), RED),
    ]:
        ax.hist(data, bins=24, color=color, alpha=0.75)
        ax.axvline(pop.mean(), color="k", ls="--", lw=1.2)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("height (cm)")
    axes[0].set_ylabel("count")
    fig.suptitle("Dashed line = population mean")
    fig.tight_layout()
    save(fig, "chart-population-vs-sample.png")


# 02: sampling distribution of the mean - bigger n, tighter spread
# around the population mean. Population ~ Normal(160, 10) here.
def chart_sampling_distribution_mean():
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    for n, color in [(2, RED), (6, ORANGE), (30, GREEN)]:
        means = rng.normal(160, 10, size=(8000, n)).mean(axis=1)
        ax.hist(means, bins=50, density=True, alpha=0.45, color=color,
                label=f"n = {n} (sd of mean = {10/np.sqrt(n):.2f})")
    ax.axvline(160, color="k", ls="--", lw=1.2, label="population mean mu = 160")
    ax.set_xlabel("sample mean x-bar (cm)")
    ax.set_ylabel("density")
    ax.set_title("Sample means from a Normal(160, 10) population")
    ax.legend(fontsize=8)
    save(fig, "chart-sampling-distribution-mean.png")


# 04: the {1,2,3} hat game - averaging the variance estimate over all
# 9 samples of size 2: /n gives 1/3, /(n-1) gives the true 2/3.
def chart_sample_variance_bias():
    pop = np.array([1.0, 2.0, 3.0])
    samples = [np.array(s) for s in itertools.product(pop, repeat=2)]
    labels = ["".join(str(int(v)) for v in s) for s in samples]
    est_n = [s.var(ddof=0) for s in samples]
    est_n1 = [s.var(ddof=1) for s in samples]
    x = np.arange(len(samples))
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.bar(x - 0.2, est_n, width=0.4, color=RED,
           label="divide by n (average = 1/3)")
    ax.bar(x + 0.2, est_n1, width=0.4, color=GREEN,
           label="divide by n-1 (average = 2/3)")
    ax.axhline(2 / 3, color="k", ls="--", lw=1.2,
               label="true population variance 2/3")
    ax.set_xticks(x, labels)
    ax.set_xlabel("sample of size 2 from {1, 2, 3}")
    ax.set_ylabel("variance estimate")
    ax.set_title("Why s^2 divides by n-1")
    ax.legend(fontsize=8)
    save(fig, "chart-sample-variance-bias.png")


# 05: law of large numbers - running mean of a fair 4-sided die
# settling onto 2.5. A few independent runs.
def chart_lln_convergence():
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    for i, color in enumerate([BLUE, ORANGE, GREEN]):
        rolls = rng.integers(1, 5, size=2000)
        running = np.cumsum(rolls) / np.arange(1, 2001)
        ax.plot(running, color=color, lw=1.2, label=f"run {i+1} (ends {running[-1]:.3f})")
    ax.axhline(2.5, color="k", ls="--", lw=1.2, label="population mean 2.5")
    ax.set_xscale("log")
    ax.set_xlabel("number of rolls n (log scale)")
    ax.set_ylabel("running mean")
    ax.set_title("Law of large numbers: fair 4-sided die {1,2,3,4}")
    ax.legend(fontsize=8)
    save(fig, "chart-lln-convergence.png")


# 06: CLT discrete - number of heads in n fair coin flips becomes
# bell-shaped; normal curve with mean np, variance np(1-p) on n=10.
def chart_clt_coin_sums():
    fig, axes = plt.subplots(1, 4, figsize=(10, 3.4))
    for ax, n in zip(axes, [1, 2, 4, 10]):
        k = np.arange(n + 1)
        ax.bar(k, stats.binom.pmf(k, n, 0.5), color=BLUE, alpha=0.8)
        ax.set_title(f"n = {n}\nmean {n*0.5:.1f}, var {n*0.25:.2f}", fontsize=10)
        ax.set_xlabel("heads")
    axes[0].set_ylabel("probability")
    xs = np.linspace(0, 10, 200)
    axes[3].plot(xs, stats.norm.pdf(xs, 5, np.sqrt(2.5)), color=ORANGE, lw=2,
                 label="Normal(5, 2.5)")
    axes[3].legend(fontsize=8)
    fig.suptitle("Heads in n fair coin flips")
    fig.tight_layout()
    save(fig, "chart-clt-coin-sums.png")


# 07: CLT continuous - mean of n Uniform(0,15) wait times.
# Mean stays 7.5, variance 18.75/n, shape -> Gaussian.
def chart_clt_uniform_means():
    fig, axes = plt.subplots(1, 4, figsize=(10, 3.4), sharex=True)
    xs = np.linspace(0, 15, 300)
    for ax, n in zip(axes, [1, 2, 5, 30]):
        means = rng.uniform(0, 15, size=(20000, n)).mean(axis=1)
        ax.hist(means, bins=40, density=True, color=BLUE, alpha=0.6)
        ax.plot(xs, stats.norm.pdf(xs, 7.5, np.sqrt(18.75 / n)),
                color=ORANGE, lw=2)
        ax.set_title(f"n = {n}\nvar = {18.75/n:.2f}", fontsize=10)
        ax.set_xlabel("mean wait (min)")
    axes[0].set_ylabel("density")
    fig.suptitle("Mean of n Uniform(0,15) waits; orange = Normal(7.5, 18.75/n)")
    fig.tight_layout()
    save(fig, "chart-clt-uniform-means.png")


# 10: Bernoulli likelihood p^8 (1-p)^2 for 8 heads / 2 tails.
def chart_likelihood_bernoulli():
    p = np.linspace(0.01, 0.99, 400)
    lik = p**8 * (1 - p) ** 2
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.plot(p, lik, color=BLUE, lw=2, label="likelihood p^8 (1-p)^2")
    for pv, color in [(0.3, RED), (0.5, ORANGE), (0.7, GREEN), (0.8, "k")]:
        ax.plot([pv], [pv**8 * (1 - pv) ** 2], "o", color=color)
        ax.annotate(f"p={pv}\n{pv**8*(1-pv)**2:.5f}",
                    (pv, pv**8 * (1 - pv) ** 2),
                    xytext=(pv - 0.06, pv**8 * (1 - pv) ** 2 + 0.0006),
                    fontsize=8, color=color)
    ax.set_xlabel("p = P(heads)")
    ax.set_ylabel("likelihood of 8 heads, 2 tails")
    ax.set_title("MLE: the peak is at p-hat = 0.8")
    ax.legend(fontsize=8)
    save(fig, "chart-likelihood-bernoulli.png")


# 11: Gaussian MLE for observations 1 and -1: varying mu (left) and
# sigma (right); heights at the two points multiply to the likelihood.
def chart_gaussian_mle():
    xs = np.linspace(-4, 4, 400)
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True)
    for mu, color in [(-1, RED), (0, GREEN), (1, ORANGE)]:
        axes[0].plot(xs, stats.norm.pdf(xs, mu, 1), color=color,
                     label=f"mu = {mu}, sigma = 1")
        for xv in (-1, 1):
            axes[0].plot([xv, xv], [0, stats.norm.pdf(xv, mu, 1)],
                         color=color, lw=1, ls=":")
    axes[0].plot([-1, 1], [0, 0], "ko", ms=6)
    axes[0].set_title("Varying mu (best: mu = 0 = sample mean)")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("density (likelihood height)")
    axes[0].legend(fontsize=8)
    for sigma, color in [(0.5, RED), (1.0, GREEN), (2.0, ORANGE)]:
        axes[1].plot(xs, stats.norm.pdf(xs, 0, sigma), color=color,
                     label=f"mu = 0, sigma = {sigma}")
        for xv in (-1, 1):
            axes[1].plot([xv, xv], [0, stats.norm.pdf(xv, 0, sigma)],
                         color=color, lw=1, ls=":")
    axes[1].plot([-1, 1], [0, 0], "ko", ms=6)
    axes[1].set_title("Varying sigma (best: sigma = 1)")
    axes[1].set_xlabel("x")
    axes[1].legend(fontsize=8)
    fig.suptitle("Observations at x = -1 and x = 1 (black dots)")
    fig.tight_layout()
    save(fig, "chart-gaussian-mle.png")


# 12: MLE linear regression - vertical Gaussian noise around the line,
# residuals d_i; maximising likelihood = minimising sum of d_i^2.
def chart_mle_linear_regression():
    x = np.linspace(0, 5, 12)
    y = 2.0 * x + 1.0 + np.random.default_rng(7).normal(0, 0.8, size=x.size)
    X = np.column_stack([x, np.ones_like(x)])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    xs = np.linspace(-0.3, 5.3, 100)
    ax.plot(xs, coef[0] * xs + coef[1], color=BLUE, lw=2,
            label=f"MLE / least-squares line y = {coef[0]:.2f}x + {coef[1]:.2f}")
    ax.plot(xs, 1.5 * xs + 2.0, color=RED, lw=1.4, ls="--",
            label="worse line y = 1.5x + 2")
    for xi, yi in zip(x, y):
        ax.plot([xi, xi], [yi, coef[0] * xi + coef[1]], color=ORANGE, lw=1.4)
    ax.plot(x, y, "o", color="k", ms=5, label="data points")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Orange segments = residuals d_i (vertical distances)")
    ax.legend(fontsize=8)
    save(fig, "chart-mle-linear-regression.png")


# 13: regularization - linear vs quadratic vs degree-10 fit to
# quadratic-shaped data. The degree-10 fit chases the noise.
def chart_regularization_models():
    x = np.linspace(-2, 2, 14)
    y = x**2 + np.random.default_rng(3).normal(0, 0.35, size=x.size)
    xs = np.linspace(-2.1, 2.1, 300)
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    for deg, color, label in [(1, RED, "linear (underfits)"),
                              (2, GREEN, "quadratic (right shape)"),
                              (10, ORANGE, "degree 10 (overfits)")]:
        coef = np.polyfit(x, y, deg)
        ax.plot(xs, np.polyval(coef, xs), color=color, lw=1.8, label=label)
    ax.plot(x, y, "o", color="k", ms=5, label="data")
    ax.set_ylim(-1.5, 6)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Same data, three model complexities")
    ax.legend(fontsize=8)
    save(fig, "chart-regularization-models.png")


# 16: three priors, same data (8 heads, 2 tails), three posteriors.
# Illustrative Beta priors: strong Beta(50,50), mild Beta(10,10),
# flat Beta(1,1). Posterior = Beta(a+8, b+2); MAP = posterior mode.
def chart_map_priors():
    theta = np.linspace(0.001, 0.999, 600)
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharex=True)
    cases = [(50, 50, "strong prior Beta(50,50)", RED),
             (10, 10, "mild prior Beta(10,10)", ORANGE),
             (1, 1, "flat prior Beta(1,1)", GREEN)]
    for ax, (a, b, title, color) in zip(axes, cases):
        ax.plot(theta, stats.beta.pdf(theta, a, b), color=color, ls="--",
                lw=1.6, label="prior")
        post = stats.beta.pdf(theta, a + 8, b + 2)
        ax.plot(theta, post, color=color, lw=2.2, label="posterior")
        mode = (a + 8 - 1) / (a + b + 10 - 2)
        ax.axvline(mode, color="k", lw=1.2)
        ax.set_title(f"{title}\nMAP = {mode:.3f}", fontsize=10)
        ax.set_xlabel("theta = P(heads)")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("density")
    fig.suptitle("Same data (8 heads, 2 tails), different priors")
    fig.tight_layout()
    save(fig, "chart-map-priors.png")


# 18: sequential updating - uniform prior, then Beta(9,3) after
# 8H/2T, then Beta(15,7) after 6H/4T more. Modes 0.8 then 0.7.
def chart_prior_posterior_updating():
    theta = np.linspace(0.001, 0.999, 600)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.plot(theta, np.ones_like(theta), color=RED, ls="--", lw=1.6,
            label="prior: Uniform(0,1)")
    ax.plot(theta, stats.beta.pdf(theta, 9, 3), color=ORANGE, lw=2.2,
            label="after 8H/2T: Beta(9,3), MAP = 0.8")
    ax.plot(theta, stats.beta.pdf(theta, 15, 7), color=GREEN, lw=2.2,
            label="after 6H/4T more: Beta(15,7), MAP = 0.7")
    ax.axvline(0.8, color=ORANGE, lw=1, ls=":")
    ax.axvline(0.7, color=GREEN, lw=1, ls=":")
    ax.set_xlabel("theta = P(heads)")
    ax.set_ylabel("density")
    ax.set_title("Posterior becomes the next prior")
    ax.legend(fontsize=8)
    save(fig, "chart-prior-posterior-updating.png")


# 19: MAP with Gaussian prior = ridge: coefficients shrink toward 0
# as lambda grows; lambda = 0 is plain MLE / least squares.
def chart_map_vs_mle_ridge():
    Xr = rng.normal(size=(30, 3))
    yr = Xr @ np.array([2.0, -1.0, 0.5]) + rng.normal(0, 1.0, size=30)
    lambdas = np.concatenate([[0], np.logspace(-1, 2.5, 60)])
    paths = []
    for lam in lambdas:
        w = np.linalg.solve(Xr.T @ Xr + lam * np.eye(3), Xr.T @ yr)
        paths.append(w)
    paths = np.array(paths)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    for j, color in enumerate([BLUE, ORANGE, GREEN]):
        ax.plot(lambdas, paths[:, j], color=color, lw=2,
                label=f"coefficient a{j+1} (MLE = {paths[0, j]:.2f})")
    ax.axhline(0, color="k", lw=1)
    ax.set_xscale("symlog", linthresh=0.1)
    ax.set_xlabel("regularization strength lambda (0 = MLE)")
    ax.set_ylabel("coefficient value")
    ax.set_title("Ridge / MAP shrinkage toward 0")
    ax.legend(fontsize=8)
    save(fig, "chart-map-vs-mle-ridge.png")


if __name__ == "__main__":
    chart_population_vs_sample()
    chart_sampling_distribution_mean()
    chart_sample_variance_bias()
    chart_lln_convergence()
    chart_clt_coin_sums()
    chart_clt_uniform_means()
    chart_likelihood_bernoulli()
    chart_gaussian_mle()
    chart_mle_linear_regression()
    chart_regularization_models()
    chart_map_priors()
    chart_prior_posterior_updating()
    chart_map_vs_mle_ridge()
