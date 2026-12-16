"""
Week 04 - Confidence Intervals and Hypothesis Testing
Demos matching the lecture examples, using NumPy and SciPy.

Run:  python week04_code.py
"""

import math

import numpy as np
from scipy import stats


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def ci_mean_known_sigma(xbar, sigma, n, level=0.95):
    alpha = 1 - level
    z = stats.norm.ppf(1 - alpha / 2)
    moe = z * sigma / math.sqrt(n)
    return z, moe, (xbar - moe, xbar + moe)


def ci_mean_unknown_sigma(xbar, s, n, level=0.95):
    alpha = 1 - level
    t = stats.t.ppf(1 - alpha / 2, df=n - 1)
    moe = t * s / math.sqrt(n)
    return t, moe, (xbar - moe, xbar + moe)


# ----------------------------------------------------------------------
# 1. Statistopia example (Lecture 05): n = 49, xbar = 170 cm,
#    sigma = 25 cm, 95% confidence.
# ----------------------------------------------------------------------
show("1. Confidence interval for a mean, sigma known (Lecture 05)")
z, moe, ci = ci_mean_known_sigma(170, 25, 49)
print(f"z_(0.975) = {z:.4f}")
print(f"standard error = 25/sqrt(49) = {25 / 7:.4f} cm")
print(f"margin of error = {z:.4f} * {25 / 7:.4f} = {moe:.4f} cm")
print(f"95% CI = ({ci[0]:.2f}, {ci[1]:.2f}) cm")

print("\nSame data, different confidence levels:")
for level in (0.70, 0.90, 0.95, 0.99):
    z_l, moe_l, ci_l = ci_mean_known_sigma(170, 25, 49, level)
    print(f"  {level:.0%}: z = {z_l:.4f}, MOE = {moe_l:.3f} cm, "
          f"CI = ({ci_l[0]:.2f}, {ci_l[1]:.2f})")

print("\nSame 95% level, different sample sizes (sigma = 25):")
for n in (1, 2, 10, 49, 267):
    _, moe_n, _ = ci_mean_known_sigma(170, 25, n)
    print(f"  n = {n:3d}: MOE = {moe_n:.3f} cm")


# ----------------------------------------------------------------------
# 2. Coverage simulation (Lectures 01-02, 07). True mu = 170, sigma = 25,
#    n = 49. Each simulated sample gives one interval; about 95% of the
#    intervals should contain mu. Fixed seed so the result is repeatable.
# ----------------------------------------------------------------------
show("2. Coverage simulation: 10,000 intervals (Lectures 01, 07)")
rng = np.random.default_rng(42)
mu, sigma, n, reps = 170.0, 25.0, 49, 10_000
sample_means = rng.normal(mu, sigma / math.sqrt(n), reps)
moe = stats.norm.ppf(0.975) * sigma / math.sqrt(n)
covered = np.abs(sample_means - mu) <= moe
print(f"margin of error = {moe:.4f} cm")
print(f"intervals containing mu: {covered.sum()} / {reps} "
      f"= {covered.mean():.4f}")


# ----------------------------------------------------------------------
# 3. Sample size for a target margin of error (Lecture 06).
#    Want MOE <= 3 cm with sigma = 25 at 95% confidence.
# ----------------------------------------------------------------------
show("3. Sample size for MOE <= 3 cm (Lecture 06)")
n_exact = (stats.norm.ppf(0.975) * 25 / 3) ** 2
n_needed = math.ceil(n_exact)
print(f"n >= (1.96 * 25 / 3)^2 = {n_exact:.2f}, so n = {n_needed}")
_, moe_check, _ = ci_mean_known_sigma(170, 25, n_needed)
print(f"check: MOE at n = {n_needed} is {moe_check:.4f} cm (<= 3)")


# ----------------------------------------------------------------------
# 4. Unknown sigma: use s and a t critical value (Lecture 08).
#    Illustration with the height sample: xbar = 68.442, s = 3.113, n = 10.
# ----------------------------------------------------------------------
show("4. Confidence interval with unknown sigma (Lecture 08)")
t_crit, moe_t, ci_t = ci_mean_unknown_sigma(68.442, 3.113, 10)
print(f"t_(0.975, df=9) = {t_crit:.4f}   (z would be 1.9600)")
print(f"margin of error = {moe_t:.4f} inches")
print(f"95% CI = ({ci_t[0]:.3f}, {ci_t[1]:.3f}) inches")
for df in (1, 5, 9, 10, 30):
    print(f"  t critical value (95%, df={df:2d}) = "
          f"{stats.t.ppf(0.975, df):.4f}")


# ----------------------------------------------------------------------
# 5. Confidence interval for a proportion (Lecture 09).
#    24 of 30 people own a car, so p_hat = 0.80.
# ----------------------------------------------------------------------
show("5. Confidence interval for a proportion (Lecture 09)")
p_hat, n_prop = 24 / 30, 30
se_prop = math.sqrt(p_hat * (1 - p_hat) / n_prop)
moe_prop = stats.norm.ppf(0.975) * se_prop
print(f"p_hat = {p_hat:.2f}, standard error = {se_prop:.4f}")
print(f"margin of error = {moe_prop:.4f}")
print(f"95% CI = ({p_hat - moe_prop:.3f}, {p_hat + moe_prop:.3f})")


# ----------------------------------------------------------------------
# 6. Height hypothesis test, sigma known (Lectures 12-14).
#    H0: mu = 66.7, sigma = 3, n = 10, xbar = 68.442.
# ----------------------------------------------------------------------
show("6. z-test for heights, sigma known (Lectures 12-14)")
mu0, sigma_h, n_h, xbar_h = 66.7, 3.0, 10, 68.442
se_h = sigma_h / math.sqrt(n_h)
z_obs = (xbar_h - mu0) / se_h
print(f"standard error = 3/sqrt(10) = {se_h:.4f}")
print(f"z observed = ({xbar_h} - {mu0}) / {se_h:.4f} = {z_obs:.4f}")
print(f"right-tailed p-value  = {stats.norm.sf(z_obs):.4f}")
print(f"two-tailed p-value    = {2 * stats.norm.sf(abs(z_obs)):.4f}")
z_left = (64.252 - mu0) / se_h
print(f"left-tailed example xbar = 64.252: z = {z_left:.4f}, "
      f"p = {stats.norm.cdf(z_left):.4f}")
for alpha in (0.05, 0.01):
    crit = mu0 + stats.norm.ppf(1 - alpha) * se_h
    print(f"critical value at alpha = {alpha}: xbar > {crit:.3f} "
          f"rejects H0 (observed {xbar_h})")


# ----------------------------------------------------------------------
# 7. Power (Lecture 15). Right-tailed test, alpha = 0.05, critical
#    value 68.260. If the true mu were 70, beta and power are:
# ----------------------------------------------------------------------
show("7. Type II error and power (Lecture 15)")
crit_05 = mu0 + stats.norm.ppf(0.95) * se_h
for mu_true in (66.7, 68.0, 70.0):
    power = stats.norm.sf((crit_05 - mu_true) / se_h)
    print(f"true mu = {mu_true}: power = {power:.4f}, "
          f"beta = {1 - power:.4f}")
print("power at mu = 70 for different alpha:")
for alpha in (0.01, 0.05, 0.10):
    crit = mu0 + stats.norm.ppf(1 - alpha) * se_h
    power = stats.norm.sf((crit - 70.0) / se_h)
    print(f"  alpha = {alpha}: critical value {crit:.3f}, "
          f"power = {power:.4f}")


# ----------------------------------------------------------------------
# 8. One-sample t-test, sigma unknown (Lecture 18).
#    Same heights, but s = 3.113 instead of known sigma = 3.
# ----------------------------------------------------------------------
show("8. One-sample t-test (Lecture 18)")
s_h = 3.113
t_obs = (xbar_h - mu0) / (s_h / math.sqrt(n_h))
print(f"t observed = {t_obs:.4f} on df = {n_h - 1}")
print(f"right-tailed p-value = {stats.t.sf(t_obs, 9):.4f}")
print(f"two-tailed p-value   = {2 * stats.t.sf(abs(t_obs), 9):.4f}")
t_left = (64.252 - mu0) / (s_h / math.sqrt(n_h))
print(f"left-tailed example: t = {t_left:.4f}, "
      f"p = {stats.t.cdf(t_left, 9):.4f}")


# ----------------------------------------------------------------------
# 9. Two-sample (Welch) t-test: US vs Argentina heights (Lecture 19).
#    US: n=10, mean 68.442, s=3.113. Argentina: n=9, mean 65.949, s=3.106.
# ----------------------------------------------------------------------
show("9. Two-sample t-test, US vs Argentina (Lecture 19)")
mx, sx, nx = 68.442, 3.113, 10
my, sy, ny = 65.949, 3.106, 9
se_diff = math.sqrt(sx**2 / nx + sy**2 / ny)
t_two = (mx - my) / se_diff
# Welch-Satterthwaite degrees of freedom (the "cumbersome" formula)
df_welch = ((sx**2 / nx + sy**2 / ny) ** 2
            / ((sx**2 / nx) ** 2 / (nx - 1)
               + (sy**2 / ny) ** 2 / (ny - 1)))
print(f"difference of means = {mx - my:.3f} inches")
print(f"standard error of difference = {se_diff:.4f}")
print(f"t observed = {t_two:.4f}, Welch df = {df_welch:.2f}")
print(f"right-tailed p-value = {stats.t.sf(t_two, df_welch):.4f}")
print(f"two-tailed p-value   = {2 * stats.t.sf(abs(t_two), df_welch):.4f}")


# ----------------------------------------------------------------------
# 10. Paired t-test: weight loss (Lecture 20).
#     Differences D = before - after: mean 1.09, s = 1.485, n = 10.
# ----------------------------------------------------------------------
show("10. Paired t-test, weight loss (Lecture 20)")
d_bar, s_d, n_d = 1.09, 1.485, 10
t_paired = d_bar / (s_d / math.sqrt(n_d))
print(f"t observed = {t_paired:.4f} on df = {n_d - 1}")
print(f"right-tailed p-value = {stats.t.sf(t_paired, 9):.4f}")


# ----------------------------------------------------------------------
# 11. A/B test on mean purchase (Lecture 21).
#     A: n=80, mean $50, s=$10. B: n=20, mean $55, s=$15.
#     Statistic is (A - B), so a better B gives a negative value and
#     the test is left-tailed.
# ----------------------------------------------------------------------
show("11. A/B test, mean purchase (Lecture 21)")
ma, sa, na = 50.0, 10.0, 80
mb, sb, nb = 55.0, 15.0, 20
se_ab = math.sqrt(sa**2 / na + sb**2 / nb)
t_ab = (ma - mb) / se_ab
df_ab = ((sa**2 / na + sb**2 / nb) ** 2
         / ((sa**2 / na) ** 2 / (na - 1) + (sb**2 / nb) ** 2 / (nb - 1)))
print(f"standard error = {se_ab:.4f}, t observed = {t_ab:.4f}, "
      f"Welch df = {df_ab:.2f}")
print(f"left-tailed p-value (t distribution) = "
      f"{stats.t.cdf(t_ab, df_ab):.4f}")


# ----------------------------------------------------------------------
# 12. A/B test on conversion rate (Lecture 21).
#     A: 20 of 80 convert. B: 8 of 20 convert.
#     Pooled proportion under H0: p_hat = 28/100 = 0.28.
# ----------------------------------------------------------------------
show("12. A/B test, conversion rate (Lecture 21)")
pa, pb = 20 / 80, 8 / 20
p_pool = (20 + 8) / (80 + 20)
se_pool = math.sqrt(p_pool * (1 - p_pool) * (1 / 80 + 1 / 20))
z_ab = (pa - pb) / se_pool
print(f"p_A = {pa:.2f}, p_B = {pb:.2f}, pooled p_hat = {p_pool:.2f}")
print(f"standard error = {se_pool:.4f}, z observed = {z_ab:.4f}")
print(f"left-tailed p-value = {stats.norm.cdf(z_ab):.4f}")
print("p > 0.05, so do not reject H0: not enough evidence that B "
      "converts better.")
