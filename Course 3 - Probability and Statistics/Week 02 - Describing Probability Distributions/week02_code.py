"""
Week 02 - Describing Probability Distributions
NumPy / SciPy demos matching the examples from the lectures.
Expected value, variance, skewness, kurtosis, joint/marginal/conditional
distributions, covariance, correlation and the multivariate Gaussian.

Run:  python week02_code.py
"""

import numpy as np
from scipy import stats


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def expectation(values, probs):
    values = np.asarray(values, dtype=float)
    probs = np.asarray(probs, dtype=float)
    return float(np.sum(values * probs))


def variance(values, probs):
    mu = expectation(values, probs)
    return expectation((np.asarray(values, dtype=float) - mu) ** 2, probs)


# ----------------------------------------------------------------------
# 1. Expected value as a balance point (Lecture 01)
#    Kids: 3 of age 0, 2 of age 1, 4 of age 2, 1 of age 3.
# ----------------------------------------------------------------------
show("1. Expected value: kids, coin game, three coins (Lecture 01)")

ages = np.array([0, 1, 2, 3])
counts = np.array([3, 2, 4, 1])
print("mean age =", np.sum(ages * counts) / np.sum(counts))          # 13/10
print("same as weighted average =",
      expectation(ages, counts / counts.sum()))

print("coin game E[X] =", expectation([10, 0], [0.5, 0.5]))          # fair price 5
heads = np.array([0, 1, 2, 3])
p_heads = np.array([1, 3, 3, 1]) / 8
print("3 coins, P(heads) =", p_heads, " E[heads] =",
      expectation(heads, p_heads))                                    # 1.5

# Uniform(a, b) balances in the middle: bus wait ~ Uniform(0, 60) -> 30.
print("Uniform(0, 1) mean =", stats.uniform(0, 1).mean(),
      " Uniform(0, 60) mean =", stats.uniform(0, 60).mean())

# ----------------------------------------------------------------------
# 2. Mean / median / mode (Lecture 02)
#    Binomial(5, 0.5) and Binomial(5, 0.3); normal: all three coincide.
# ----------------------------------------------------------------------
show("2. Mean, median, mode (Lecture 02)")

for p in (0.5, 0.3):
    dist = stats.binom(5, p)
    pmf = dist.pmf(np.arange(6))
    print(f"Binomial(5, {p}): pmf = {np.round(pmf, 5)}")
    print(f"  mean = {dist.mean()}, median = {dist.median()}, "
          f"mode(s) = {np.arange(6)[pmf == pmf.max()]}")

# ----------------------------------------------------------------------
# 3. Expected value of a function, linearity (Lecture 03)
#    Die X: E[X] = 3.5, E[X^2] = 91/6.  Y = 2X - 5: E[Y] = 2.
# ----------------------------------------------------------------------
show("3. E[g(X)] and linearity (Lecture 03)")

die = np.arange(1, 7)
p_die = np.full(6, 1 / 6)
print("E[X]   =", expectation(die, p_die))
print("E[X^2] =", expectation(die ** 2, p_die), "= 91/6 =", 91 / 6)
y = 2 * die - 5
print("Y = 2X - 5 takes values", y, " E[Y] =", expectation(y, p_die),
      " and 2*E[X] - 5 =", 2 * expectation(die, p_die) - 5)

# ----------------------------------------------------------------------
# 4. Sum of expectations; matching names (Lecture 04)
# ----------------------------------------------------------------------
show("4. E[X + Y] = E[X] + E[Y]; matching names (Lecture 04)")

print("coin (0.5) + die (3.5) =", 0.5 + 3.5)
# n people, each matches own name with prob 1/n -> expected matches = 1.
for n in (3, 10, 8_000_000_000):
    print(f"n = {n}: n * (1/n) = {n * (1 / n)}")
# Simulation check for n = 100 (fixed seed).
rng = np.random.default_rng(42)
n, trials = 100, 20000
matches = np.array([np.sum(rng.permutation(n) == np.arange(n))
                    for _ in range(trials)])
print(f"simulation n=100, {trials} trials: mean matches = "
      f"{matches.mean():.4f} (theory: 1)")

# ----------------------------------------------------------------------
# 5. Variance (Lecture 05)
# ----------------------------------------------------------------------
show("5. Variance (Lecture 05)")

print("game +-1:   Var =", variance([-1, 1], [0.5, 0.5]))
print("game +-100: Var =", variance([-100, 100], [0.5, 0.5]))
print("game +-2:        E =", expectation([-2, 2], [0.5, 0.5]),
      " Var =", variance([-2, 2], [0.5, 0.5]))
print("game -1 / +3:    E =", expectation([-1, 3], [0.5, 0.5]),
      " Var =", variance([-1, 3], [0.5, 0.5]))
# Identity Var(X) = E[X^2] - E[X]^2 on the die, and Var(aX + b) = a^2 Var(X).
var_die = variance(die, p_die)
print("die: Var =", var_die, "= 35/12 =", 35 / 12,
      " E[X^2]-E[X]^2 =", expectation(die ** 2, p_die)
      - expectation(die, p_die) ** 2)
print("Y = 2X - 5: Var(Y) =", variance(y, p_die), "= 4 * Var(X) =",
      4 * var_die)

# ----------------------------------------------------------------------
# 6. Standard deviation and the empirical rule (Lecture 06)
# ----------------------------------------------------------------------
show("6. Standard deviation, 68-95-99.7 rule (Lecture 06)")

print("die sd =", np.sqrt(var_die), " Y sd =", np.sqrt(variance(y, p_die)))
for k in (1, 2, 3):
    inside = stats.norm.cdf(k) - stats.norm.cdf(-k)
    print(f"P(mu - {k}sigma < X < mu + {k}sigma) = {inside:.4f}")
print("strips: 1..2 sigma each side =",
      stats.norm.cdf(2) - stats.norm.cdf(1),
      " 2..3 =", stats.norm.cdf(3) - stats.norm.cdf(2),
      " beyond 3 =", 1 - stats.norm.cdf(3))

# ----------------------------------------------------------------------
# 7. Sum of independent Gaussians (Lecture 07)
#    T ~ N(10, 2^2), L ~ N(5, 1^2), independent -> R ~ N(15, 5).
# ----------------------------------------------------------------------
show("7. Sum of Gaussians (Lecture 07)")

print("mu_R = 10 + 5 = 15,  sigma_R = sqrt(2^2 + 1^2) = sqrt(5) =",
      np.sqrt(5))
rng = np.random.default_rng(7)
r = rng.normal(10, 2, 10000) + rng.normal(5, 1, 10000)
print(f"10000 samples: sample mean = {r.mean():.3f}, "
      f"sample sd = {r.std():.3f}")

# ----------------------------------------------------------------------
# 8. Standardizing (Lecture 08): Z = (X - mu) / sigma has mean 0, sd 1.
# ----------------------------------------------------------------------
show("8. Standardizing (Lecture 08)")

rng = np.random.default_rng(3)
x = rng.normal(50, 10, 100000)          # mean 50, sd 10
z = (x - 50) / 10
print(f"X: mean = {x.mean():.3f}, sd = {x.std():.3f}")
print(f"Z = (X-50)/10: mean = {z.mean():.3f}, sd = {z.std():.3f}")
print("die standardized values:", np.round((die - 3.5) / np.sqrt(var_die), 4))

# ----------------------------------------------------------------------
# 9. Moments (Lecture 09)
#    X = -2 (p 1/3), 0 (p 1/6), 1 (p 1/2).
# ----------------------------------------------------------------------
show("9. Moments (Lecture 09)")

vals, probs = [-2, 0, 1], [1 / 3, 1 / 6, 1 / 2]
for k in (1, 2, 3, 4):
    print(f"E[X^{k}] = {expectation(np.array(vals) ** k, probs):.4f}")

# ----------------------------------------------------------------------
# 10. Skewness (Lecture 10): lottery vs car insurance.
#     Both E = 0, Var = 99; third moments +9702 vs -9702.
# ----------------------------------------------------------------------
show("10. Skewness: lottery vs insurance (Lecture 10)")

lottery = ([-1, 99], [0.99, 0.01])
insurance = ([1, -99], [0.99, 0.01])
for name, (v, p) in (("lottery", lottery), ("insurance", insurance)):
    mu, var = expectation(v, p), variance(v, p)
    third = expectation((np.array(v) - mu) ** 3, p)
    skew = third / var ** 1.5
    print(f"{name}: E = {mu}, Var = {var}, E[(X-mu)^3] = {third}, "
          f"skewness = {skew:.4f}")

# ----------------------------------------------------------------------
# 11. Kurtosis (Lecture 11): two symmetric games, same mean/var/skew.
# ----------------------------------------------------------------------
show("11. Kurtosis (Lecture 11)")

game1 = ([-1, 1], [0.5, 0.5])
game2 = ([-10, -0.1, 0.1, 10], [1 / 202, 100 / 202, 100 / 202, 1 / 202])
for name, (v, p) in (("game 1", game1), ("game 2", game2)):
    mu, var = expectation(v, p), variance(v, p)
    fourth = expectation((np.array(v) - mu) ** 4, p)
    print(f"{name}: E = {mu}, Var = {var:.4f}, E[X^4] = {fourth:.4f}, "
          f"kurtosis = {fourth / var ** 2:.4f} "
          f"(excess = {fourth / var ** 2 - 3:.4f})")
print("normal kurtosis (raw) =", stats.norm.stats(moments='k') + 3,
      " excess =", stats.norm.stats(moments='k'))

# ----------------------------------------------------------------------
# 12-13. Quantiles and box plots (Lectures 12-13)
#        12 newspaper budgets: Q1 = 18.35, median = 27.8, Q3 = 52.95,
#        min = 8.7, max = 75 (raw 12 values are screen-only).
# ----------------------------------------------------------------------
show("12-13. Quantiles / box plot numbers (Lectures 12-13)")

q1, med, q3 = 18.35, 27.8, 52.95
iqr = q3 - q1
print(f"Q1 = (18.3+18.4)/2 = {(18.3 + 18.4) / 2}, "
      f"median = (25.9+29.7)/2 = {(25.9 + 29.7) / 2}, "
      f"Q3 = (51.2+54.7)/2 = {(51.2 + 54.7) / 2}")
print(f"IQR = {iqr}, fences: [{q1 - 1.5 * iqr}, {q3 + 1.5 * iqr}] "
      f"-> whiskers cut at min 8.7 / max 75, no outliers")
print("Q3 - median =", q3 - med, " median - Q1 =", med - q1,
      " (right side much wider: right skew)")
# Quantile definition check on a standard normal.
print("standard normal quartiles:",
      np.round(stats.norm.ppf([0.25, 0.5, 0.75]), 4))

# ----------------------------------------------------------------------
# 14-16. KDE, violin, QQ (Lectures 14-16): synthetic seeded data,
#        only to show the mechanics (not the advertising data).
# ----------------------------------------------------------------------
show("14-16. KDE / QQ mechanics on synthetic data (Lectures 14-16)")

rng = np.random.default_rng(11)
normal_sample = rng.normal(0, 1, 500)
skewed_sample = rng.exponential(1.0, 500)
for name, s in (("normal sample", normal_sample),
                ("exponential sample", skewed_sample)):
    print(f"{name}: mean = {s.mean():.3f}, median = {np.median(s):.3f}, "
          f"skew = {stats.skew(s):.3f}")
kde = stats.gaussian_kde(normal_sample)
grid = np.linspace(-4, 4, 801)
print("KDE integrates to about", np.trapezoid(kde(grid), grid))

# ----------------------------------------------------------------------
# 17-21. Joint, marginal, conditional: children age/height table.
#        Rows = age 7..10, columns = height 45..50 (counts, total 10).
# ----------------------------------------------------------------------
show("17-21. Joint / marginal / conditional (Lectures 17-21)")

counts_table = np.array([
    [1, 2, 0, 0, 0, 0],   # age 7
    [0, 0, 2, 0, 0, 0],   # age 8
    [0, 0, 0, 0, 3, 1],   # age 9
    [0, 0, 0, 0, 0, 1],   # age 10
])
joint = counts_table / counts_table.sum()
ages_c, heights_c = [7, 8, 9, 10], [45, 46, 47, 48, 49, 50]
print("joint P(age, height):\n", joint)
print("P(age 9, height 49) =", joint[2, 4],
      " P(age 8, height 48) =", joint[1, 3],
      " P(age 7, height 46) =", joint[0, 1])
print("marginal age    =", joint.sum(axis=1), " for ages", ages_c)
print("marginal height =", joint.sum(axis=0), " for heights", heights_c)
print("P(height | age 9) =", joint[2] / joint[2].sum(),
      " so P(49 | age 9) =", joint[2, 4] / joint[2].sum())

# Two dice: independent joint is 1/36 everywhere; X = first die,
# Y = sum: joint is 1/36 on y = x+1..x+6 and 0 elsewhere.
show("18. Two dice joints (Lecture 18)")
print("P(X=2, Y=5) independent dice =", (1 / 6) * (1 / 6))
sum_pmf = np.array([1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]) / 36
print("P(sum = 2..12) =", np.round(sum_pmf, 4),
      " P(sum=7) =", sum_pmf[5], " P(sum=10) =", sum_pmf[8])
print("P(X=3, sum=7) = 1/36 =", 1 / 36, " P(X=1, sum=1) = 0")

# ----------------------------------------------------------------------
# 19. Continuous joint: phone waiting time / rating (Lecture 19).
#     Numbers as read out in the lecture.
# ----------------------------------------------------------------------
show("19. Phone-call joint moments (Lecture 19)")

print("Var(X) = 32.561 - 4.903^2 =", 32.561 - 4.903 ** 2,
      "(lecture: 8.526, difference is rounding of the inputs)")
print("Var(Y) = 38.037 - 5.280^2 =", 38.037 - 5.280 ** 2,
      "(lecture: 10.163, same rounding note)")

# ----------------------------------------------------------------------
# 22-25. Covariance and correlation (Lectures 22-25).
#        Age data (10 kids, tables screen-only): means/vars/covs given.
# ----------------------------------------------------------------------
show("22-25. Covariance and correlation (Lectures 22-25)")

var_age = 9.17
for name, var_y, cov in (("age vs height", 39.56, 17.0),
                         ("age vs grades", 9.78, 0.1),
                         ("age vs naps", 7.57, -7.45)):
    r = cov / np.sqrt(var_age * var_y)
    print(f"{name}: cov = {cov}, correlation = {r:.4f}")
print("phone: cov = 18.014 - 4.903*5.280 =", 18.014 - 4.903 * 5.280,
      "(lecture: -7.878, rounding)")
print("phone correlation = -7.878 / sqrt(8.526*10.163) =",
      -7.878 / np.sqrt(8.526 * 10.163))

# Three +/-1 games (Lecture 23) and game 4.
for name, outcomes, p in (
        ("game 1 both win/lose", [(1, 1), (-1, -1)], [0.5, 0.5]),
        ("game 2 opposite", [(1, -1), (-1, 1)], [0.5, 0.5]),
        ("game 3 independent", [(1, 1), (1, -1), (-1, 1), (-1, -1)],
         [0.25] * 4),
        ("game 4 unequal probs", [(1, 1), (0, 0), (-1, -1)],
         [1 / 2, 1 / 6, 1 / 3])):
    xs = np.array([o[0] for o in outcomes], dtype=float)
    ys = np.array([o[1] for o in outcomes], dtype=float)
    cov = expectation((xs - expectation(xs, p)) * (ys - expectation(ys, p)), p)
    print(f"{name}: E[X] = {expectation(xs, p):.4f}, "
          f"Var(X) = {variance(xs, p):.4f}, Cov(X, Y) = {cov:.4f}")

# Zero covariance does not imply independence: Y = X^2, X symmetric.
xs = np.array([-2, -1, 0, 1, 2], dtype=float)
ys = xs ** 2
p = np.full(5, 0.2)
cov = expectation((xs - expectation(xs, p)) * (ys - expectation(ys, p)), p)
print("Y = X^2 with X uniform on -2..2: Cov =", cov,
      "but Y is fully determined by X")

# Covariance matrices (Lecture 24), rebuilt from the numbers above.
print("age-height covariance matrix:\n",
      np.array([[9.17, 17.0], [17.0, 39.56]]))
print("game 1 matrix:\n", np.array([[1, 1], [1, 1]]),
      "\ngame 2 matrix:\n", np.array([[1, -1], [-1, 1]]))

# ----------------------------------------------------------------------
# 26. Multivariate Gaussian (Lecture 26): sample and check moments.
# ----------------------------------------------------------------------
show("26. Multivariate Gaussian sampling (Lecture 26)")

mu = np.array([68.0, 170.0])                    # height (in), weight (lb)
sigma = np.array([[9.0, 24.0],
                  [24.0, 225.0]])               # sd 3 in, 15 lb, rho = 24/45
print("correlation implied by Sigma =", 24 / (3 * 15))
rng = np.random.default_rng(5)
samples = rng.multivariate_normal(mu, sigma, size=20000)
print("sample mean =", np.round(samples.mean(axis=0), 3), " (mu =", mu, ")")
print("sample covariance:\n", np.round(np.cov(samples, rowvar=False), 2))
print("density at the mean =",
      stats.multivariate_normal(mu, sigma).pdf(mu),
      " formula 1/(2*pi*sqrt(det Sigma)) =",
      1 / (2 * np.pi * np.sqrt(np.linalg.det(sigma))))
