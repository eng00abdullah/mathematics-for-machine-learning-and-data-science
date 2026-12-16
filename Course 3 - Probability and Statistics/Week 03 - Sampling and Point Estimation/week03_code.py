"""
Week 03 - Sampling and Point Estimation
NumPy / SciPy demos matching the examples from the lectures.

Run:  python week03_code.py
"""

import itertools

import numpy as np
from scipy import stats

rng = np.random.default_rng(42)


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------------
# 1. Sample mean / proportion / variance (Lectures 02-04)
#    Lecture numbers: population mean mu = 160 cm, sample means
#    160.97 (n=6, random), 156 (n=6, six shortest), 158 (n=2).
#    Bicycles: population proportion 4/10 = 0.40, sample 2/6 = 0.333.
#    The individual heights were only shown on screen, so below is a
#    small made-up sample just to show the formulas working.
# ----------------------------------------------------------------------
show("1. Sample mean, proportion, variance (Lectures 02-04)")

heights = np.array([152.0, 158.0, 161.0, 165.0, 170.0, 154.0])
print("sample heights:", heights)
print(f"sample mean x-bar      = {heights.mean():.2f}")
print(f"sample proportion 2/6  = {2/6:.4f}   (population 4/10 = {4/10:.2f})")
print(f"variance, divide by n  = {heights.var(ddof=0):.4f}  (biased, sigma-hat^2)")
print(f"variance, divide by n-1= {heights.var(ddof=1):.4f}  (unbiased, s^2)")

# The lecture's two 5-point datasets (mean 160 both): dividing by n
# gives 1.7 and 50.8; dividing by n-1 gives 2.125 and 63.5.
for var_n in (1.7, 50.8):
    print(f"lecture dataset: var/n = {var_n}  ->  s^2 = {var_n * 5 / 4}")


# ----------------------------------------------------------------------
# 2. Why n-1? The 1-2-3 hat game (Lecture 04)
#    Population {1,2,3}: mu = 2, sigma^2 = 2/3.
#    Enumerate all 9 samples of size 2 (with replacement) and average
#    the two variance estimators over all of them.
# ----------------------------------------------------------------------
show("2. Bias of dividing by n: the {1,2,3} game (Lecture 04)")

pop = np.array([1.0, 2.0, 3.0])
print(f"population mean = {pop.mean()}, population variance = {pop.var():.4f} (= 2/3)")

est_n, est_n1 = [], []
for sample in itertools.product(pop, repeat=2):
    s = np.array(sample)
    est_n.append(s.var(ddof=0))
    est_n1.append(s.var(ddof=1))
print(f"average of /n   estimates over 9 samples = {np.mean(est_n):.4f}  (= 1/3, too low)")
print(f"average of /(n-1) estimates              = {np.mean(est_n1):.4f}  (= 2/3, unbiased)")


# ----------------------------------------------------------------------
# 3. Law of large numbers (Lecture 05)
#    Fair 4-sided die {1,2,3,4}, mean 2.5. Running mean of many rolls.
# ----------------------------------------------------------------------
show("3. Law of large numbers: 4-sided die, mean 2.5 (Lecture 05)")

rolls = rng.integers(1, 5, size=10000)
running = np.cumsum(rolls) / np.arange(1, len(rolls) + 1)
for n in (2, 9, 100, 1000, 10000):
    print(f"running mean after {n:>5} rolls = {running[n-1]:.4f}")


# ----------------------------------------------------------------------
# 4. Central limit theorem (Lectures 06-07)
#    Coin sums: Binomial(n, 0.5), mean np, variance np(1-p).
#    Wait times Uniform(0,15): mean 7.5, variance 18.75;
#    mean of n waits has variance 18.75/n.
# ----------------------------------------------------------------------
show("4. CLT: coin sums and uniform wait times (Lectures 06-07)")

for n in (1, 2, 3, 4, 10):
    print(f"n={n:>2} coins: mean = {n*0.5:.1f}, variance = {n*0.25:.2f}")

for n in (1, 2, 5, 30):
    means = rng.uniform(0, 15, size=(20000, n)).mean(axis=1)
    print(f"mean of {n:>2} waits: simulated mean = {means.mean():.3f} (theory 7.5), "
          f"simulated var = {means.var():.3f} (theory {18.75/n:.3f})")


# ----------------------------------------------------------------------
# 5. MLE for a Bernoulli coin (Lecture 10)
#    8 heads, 2 tails. Likelihood p^8 (1-p)^2, maximised at p = 0.8.
# ----------------------------------------------------------------------
show("5. MLE Bernoulli: 8 heads, 2 tails (Lecture 10)")

for p in (0.3, 0.5, 0.7, 0.8):
    print(f"p = {p}: likelihood p^8(1-p)^2 = {p**8 * (1-p)**2:.5f}, "
          f"log-likelihood = {8*np.log(p) + 2*np.log(1-p):.4f}")
print("MLE p-hat = 8/10 = 0.8  (in general k/n, the sample mean)")


# ----------------------------------------------------------------------
# 6. MLE for a Gaussian (Lecture 11)
#    Observations 1 and -1. Best mu = sample mean = 0,
#    best sigma^2 = average squared distance = 1 (divide by n!).
# ----------------------------------------------------------------------
show("6. MLE Gaussian: observations 1 and -1 (Lecture 11)")

x = np.array([1.0, -1.0])
for mu in (-1.0, 0.0, 1.0):
    lik = np.prod(stats.norm.pdf(x, loc=mu, scale=1.0))
    print(f"mu = {mu:+.0f}, sigma = 1: likelihood = {lik:.4f}")
for sigma in (0.5, 1.0, 2.0):
    lik = np.prod(stats.norm.pdf(x, loc=0.0, scale=sigma))
    print(f"mu = 0, sigma = {sigma}: likelihood = {lik:.4f}")
print(f"MLE: mu-hat = {x.mean()}, sigma-hat^2 = {x.var(ddof=0)} (divide by n), "
      f"s^2 = {x.var(ddof=1)} (divide by n-1)")


# ----------------------------------------------------------------------
# 7. MLE linear regression = least squares (Lecture 12)
#    Gaussian noise around the line: maximising the likelihood is the
#    same as minimising the sum of squared residuals.
# ----------------------------------------------------------------------
show("7. MLE linear regression = least squares (Lecture 12)")

x = np.linspace(0, 5, 12)
y = 2.0 * x + 1.0 + np.random.default_rng(7).normal(0, 0.8, size=x.size)
X = np.column_stack([x, np.ones_like(x)])
coef, *_ = np.linalg.lstsq(X, y, rcond=None)
resid = y - X @ coef
print(f"least-squares line: y = {coef[0]:.4f} x + {coef[1]:.4f}")
print(f"sum of squared residuals = {np.sum(resid**2):.4f}")
# log-likelihood (sigma = 1) for this line vs a worse line y = 1.5x + 2
for name, (m, b) in {"best line": coef, "worse line y=1.5x+2": (1.5, 2.0)}.items():
    d = y - (m * x + b)
    loglik = np.sum(stats.norm.logpdf(d, loc=0, scale=1.0))
    print(f"{name}: SSE = {np.sum(d**2):.4f}, log-likelihood = {loglik:.4f}")


# ----------------------------------------------------------------------
# 8. Regularization example (Lecture 13)
#    Losses 10 / 2 / 0.1; L2 penalties 16 / 20 / 262 (lambda = 1).
# ----------------------------------------------------------------------
show("8. L2 regularization flips the winner (Lecture 13)")

models = [("linear 4x+3", 10.0, 4.0**2),
          ("quadratic 2x^2-4x+5", 2.0, 2.0**2 + (-4.0)**2),
          ("degree-10 polynomial", 0.1, 262.0)]
for name, loss, penalty in models:
    print(f"{name:>22}: loss {loss:>5} + penalty {penalty:>6.0f} = {loss+penalty}")


# ----------------------------------------------------------------------
# 9. Bayesian updating (Lectures 15-18)
#    Fair (p=0.5) vs biased (p=0.8), priors 0.75 / 0.25, one head.
#    Then the Beta posterior: uniform prior + 8H/2T -> Beta(9,3),
#    mode 0.8; + 6H/4T more -> Beta(15,7), mode 0.7.
# ----------------------------------------------------------------------
show("9. Bayesian updating (Lectures 15-18)")

p_head = 0.5 * 0.75 + 0.8 * 0.25
post_fair = 0.5 * 0.75 / p_head
print(f"P(head) = {p_head:.3f}")
print(f"P(fair | head)   = {post_fair:.4f}  (prior was 0.75)")
print(f"P(biased | head) = {1-post_fair:.4f}  (prior was 0.25)")

for a, b, label in [(9, 3, "after 8H/2T"), (15, 7, "after 14H/6T total")]:
    mode = (a - 1) / (a + b - 2)
    print(f"Beta({a},{b}) {label}: MAP (mode) = {mode:.4f}, mean = {a/(a+b):.4f}")


# ----------------------------------------------------------------------
# 10. MAP with a Gaussian prior = ridge regression (Lecture 19)
#     Prior a_i ~ N(0, 1) on coefficients + Gaussian noise (sigma=1):
#     maximising posterior = minimising SSE + sum of a_i^2.
#     Checked numerically against the closed-form ridge solution.
# ----------------------------------------------------------------------
show("10. MAP (Gaussian prior) = ridge regression (Lecture 19)")

Xr = rng.normal(size=(30, 3))
true_w = np.array([2.0, -1.0, 0.5])
yr = Xr @ true_w + rng.normal(0, 1.0, size=30)

w_mle, *_ = np.linalg.lstsq(Xr, yr, rcond=None)
lam = 5.0
w_ridge = np.linalg.solve(Xr.T @ Xr + lam * np.eye(3), Xr.T @ yr)
print(f"MLE weights   (lambda=0) : {np.round(w_mle, 4)}")
print(f"ridge weights (lambda={lam}): {np.round(w_ridge, 4)}  (shrunk toward 0)")

# The ridge solution really does minimise SSE + lambda*||w||^2:
def objective(w):
    return np.sum((yr - Xr @ w) ** 2) + lam * np.sum(w ** 2)

print(f"objective at ridge w = {objective(w_ridge):.4f}, "
      f"at MLE w = {objective(w_mle):.4f}  (ridge wins on the penalised objective)")
