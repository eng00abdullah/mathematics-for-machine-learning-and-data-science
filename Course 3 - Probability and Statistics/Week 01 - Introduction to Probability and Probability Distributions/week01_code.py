"""
Week 01 - Introduction to Probability and Probability Distributions
Demos matching the examples from the lectures.

Run:  python week01_code.py
"""

from math import comb, prod

import numpy as np
from scipy import stats


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------------
# 1. Basics, complement, sum rules (Lectures 03-07)
#    Soccer 3/10; P(HH) = 1/4; P(HHH) = 1/8; P(6) = 1/6; P(6,6) = 1/36.
# ----------------------------------------------------------------------
show("1. Basics, complement and sum rules (Lectures 03-07)")

print("P(soccer) = 3/10 =", 3 / 10, "| P(not soccer) = 1 - 0.3 =", 1 - 0.3)
print("P(HH) = 1/4 =", 1 / 4, "| P(HHH) = 1/8 =", 1 / 8,
      "| P(not HHH) = 7/8 =", 7 / 8)
print("P(6) = 1/6 =", round(1 / 6, 4), "| P(not 6) = 5/6 =", round(5 / 6, 4),
      "| P(6,6) = 1/36 =", round(1 / 36, 4))

# disjoint: soccer 0.3, basketball 0.4, only one sport allowed
print("disjoint:  P(S or B) = 0.3 + 0.4 =", 0.3 + 0.4)
# joint: 6 soccer, 5 basketball, 3 both, out of 10
print("joint:     P(S or B) = 0.6 + 0.5 - 0.3 =", 0.6 + 0.5 - 0.3,
      "| count check (6 + 5 - 3)/10 =", (6 + 5 - 3) / 10)

# two dice, all 36 equally likely pairs
pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
count = lambda pred: sum(1 for a, b in pairs if pred(a, b))
print("P(even or 5) = 3/6 + 1/6 = 4/6 =", round(4 / 6, 4), "(one die)")
print("P(sum 7 or sum 10) =", count(lambda a, b: a + b in (7, 10)), "/ 36 =",
      count(lambda a, b: a + b in (7, 10)) / 36)
print("P(|diff| 2 or |diff| 1) =",
      count(lambda a, b: abs(a - b) in (1, 2)), "/ 36 =",
      count(lambda a, b: abs(a - b) in (1, 2)) / 36)
print("P(sum 7 or |diff| 1) =", count(lambda a, b: a + b == 7 or abs(a - b) == 1),
      "/ 36 =", round(count(lambda a, b: a + b == 7 or abs(a - b) == 1) / 36, 4),
      "= 6/36 + 10/36 - 2/36 =", round(6 / 36 + 10 / 36 - 2 / 36, 4))


# ----------------------------------------------------------------------
# 2. Independence and the birthday problem (Lectures 08-09)
# ----------------------------------------------------------------------
show("2. Independence and birthday problem (Lectures 08-09)")

print("P(soccer and room 1) = 0.4 * 0.3 =", 0.4 * 0.3,
      "-> expected kids in room 1 (of 30):", 0.4 * 30)
print("P(5 heads in a row) = (1/2)^5 = 1/32 =", 0.5**5)
print("P(10 sixes) = (1/6)^10 =", (1 / 6) ** 10)


def p_no_shared_birthday(n):
    """365 * 364 * ... * (365-n+1) / 365^n  (no Feb 29)."""
    return prod((365 - i) / 365 for i in range(n))


for n in [2, 9, 20, 23, 30, 50, 100]:
    p_none = p_no_shared_birthday(n)
    print(f"n = {n:>3}: P(no shared birthday) = {p_none:.4f}   "
          f"P(at least one match) = {1 - p_none:.4f}")

# simulation check for n = 23, fixed seed
rng = np.random.default_rng(7)
trials = 20000
groups = rng.integers(0, 365, size=(trials, 23))
matches = sum(len(set(row)) < 23 for row in groups)
print(f"simulation, 23 people, {trials} groups (seed 7): "
      f"match frequency = {matches / trials:.4f} "
      f"(exact {1 - p_no_shared_birthday(23):.4f})")


# ----------------------------------------------------------------------
# 3. Conditional probability (Lectures 10-11)
# ----------------------------------------------------------------------
show("3. Conditional probability (Lectures 10-11)")

print("P(HH) = 1/4 =", 1 / 4, "| P(HH | first H) = 1/2 | P(HH | first T) = 0")
print("P(sum 10) = 3/36 =", round(3 / 36, 4),
      "| P(sum 10 | first 6) = 1/6 =", round(1 / 6, 4),
      "| P(sum 10 | first 1) = 0")
print("P(first 6 and sum 10) = P(first 6) * P(sum 10 | first 6) =",
      "(6/36) * (1/6) =", round((6 / 36) * (1 / 6), 4), "= 1/36")

# soccer / running shoes tree: P(S)=0.4, P(R|S)=0.8, P(R|not S)=0.5
for label, p in [("soccer and shoes", 0.4 * 0.8),
                 ("soccer, no shoes", 0.4 * 0.2),
                 ("no soccer, shoes", 0.6 * 0.5),
                 ("no soccer, no shoes", 0.6 * 0.5)]:
    print(f"P({label}) = {p:.2f}  ({p * 100:.0f} of 100 kids)")


# ----------------------------------------------------------------------
# 4. Bayes theorem: disease, spam, naive Bayes (Lectures 12-16)
# ----------------------------------------------------------------------
show("4. Bayes theorem (Lectures 12-16)")

# 1,000,000 people, 1 in 10,000 sick, test 99% correct both ways
sick, healthy = 100, 999_900
true_pos, false_pos = 0.99 * sick, 0.01 * healthy
print(f"disease: {true_pos:.0f} true positives, {false_pos:.0f} false positives")
print("P(sick | positive) = 99 / (99 + 9999) =",
      round(99 / (99 + 9999), 4))
p_bayes = (0.0001 * 0.99) / (0.0001 * 0.99 + 0.9999 * 0.01)
print("same by formula: 0.0001*0.99 / (0.0001*0.99 + 0.9999*0.01) =",
      round(p_bayes, 4))

# spam: prior 20/100; "lottery" in 14/20 spam, 10/80 ham
p_spam_lottery = (0.2 * 0.7) / (0.2 * 0.7 + 0.8 * 0.125)
print("spam: prior P(spam) = 0.2 -> P(spam | lottery) = 14/24 =",
      round(14 / 24, 4), "| by formula:", round(p_spam_lottery, 4))

# add "winning": 15/20 spam, 8/80 ham; naive independence assumption
p_naive = (0.2 * 0.7 * 0.75) / (0.2 * 0.7 * 0.75 + 0.8 * 0.125 * 0.1)
print("naive Bayes, lottery + winning: P(spam | both words) =",
      round(p_naive, 4))


# ----------------------------------------------------------------------
# 5. Random variables, binomial, Bernoulli (Lectures 18-22)
# ----------------------------------------------------------------------
show("5. Binomial and Bernoulli distributions (Lectures 18-22)")

# heads in 3, 4, 5 fair tosses: counts 1-3-3-1, 1-4-6-4-1, 1-5-10-10-5-1
for n in [3, 4, 5]:
    pmf = [comb(n, k) / 2**n for k in range(n + 1)]
    print(f"n = {n}: counts {[comb(n, k) for k in range(n + 1)]}, "
          f"PMF {[round(p, 4) for p in pmf]}, sum = {sum(pmf):.4f}")

print("C(5,2) = 5! / (2! 3!) =", comb(5, 2), "| C(5,0) =", comb(5, 0),
      "| C(5,2) = C(5,3):", comb(5, 2) == comb(5, 3))
print("P(2 heads in 5 fair tosses) = C(5,2) (1/2)^5 = 10/32 =",
      comb(5, 2) / 32)

# biased coin p = 0.3, n = 5 (Lecture 21 numbers)
for k in range(6):
    print(f"  Bin(5, 0.3): P(X = {k}) = {stats.binom.pmf(k, 5, 0.3):.5f}")

# die as a biased coin: success = rolling a 1, p = 1/6
print("P(three 1s in 5 rolls) = C(5,3) (1/6)^3 (5/6)^2 =",
      round(stats.binom.pmf(3, 5, 1 / 6), 5))
print("Bin(10, 1/6): P(X = 0) =", round(stats.binom.pmf(0, 10, 1 / 6), 4),
      "| P(X = 2) =", round(stats.binom.pmf(2, 10, 1 / 6), 4),
      "| mean np =", round(10 / 6, 4))

# 500 repeats of 10 fair tosses (Lecture 18 histogram; own simulation,
# fixed seed -- the lecture's exact bar heights are screen-only)
rng = np.random.default_rng(42)
heads = rng.binomial(10, 0.5, size=500)
freq = np.bincount(heads, minlength=11) / 500
exact = [stats.binom.pmf(k, 10, 0.5) for k in range(11)]
print("10 tosses x 500 repeats (seed 42), frequency vs exact PMF:")
for k in range(11):
    print(f"  X = {k:>2}: freq {freq[k]:.3f}   exact {exact[k]:.4f}")

# Bernoulli: one trial, P(X = 1) = p, P(X = 0) = 1 - p
for label, p in [("fair coin", 0.5), ("roll a 1", 1 / 6)]:
    print(f"Bernoulli({label}, p = {p:.4f}): P(X=1) = {p:.4f}, "
          f"P(X=0) = {1 - p:.4f}")


# ----------------------------------------------------------------------
# 6. Continuous distributions: uniform, normal, chi-squared (23-28)
# ----------------------------------------------------------------------
show("6. Uniform, normal and chi-squared (Lectures 23-28)")

# uniform call wait 0-5 min: height 1/5; 0-15 min: height 1/15
print("Uniform(0,5): height =", 1 / 5, "| P(2 <= T <= 3) =", 1 / 5,
      "| P(2 <= T <= 2.5) =", 0.5 / 5)
print("Uniform(0,15): height = 1/15 =", round(1 / 15, 4),
      "| P(T <= 5) = 5/15 =", round(5 / 15, 4))
print("Uniform(a,b) CDF at x: (x - a) / (b - a); "
      "Uniform(0,1) CDF is just F(x) = x")

# normal: mu = 2, sigma = 2.5 standardization example; 68-95-99.7 rule
print("standardize x = 7 with mu = 2, sigma = 2.5: z = (7-2)/2.5 =",
      (7 - 2) / 2.5)
for k in [1, 2, 3]:
    print(f"P(mu - {k} sigma <= X <= mu + {k} sigma) =",
          round(stats.norm.cdf(k) - stats.norm.cdf(-k), 4))
print("P(Z > 1.96) =", round(1 - stats.norm.cdf(1.96), 4),
      "| P(X <= 7) for N(2, 2.5^2) =",
      round(stats.norm.cdf(7, loc=2, scale=2.5), 4))
print("binomial approx: Bin(100, 0.5) P(X = 50) =",
      round(stats.binom.pmf(50, 100, 0.5), 4),
      "| normal approx height 1/(sigma sqrt(2 pi)), sigma = 5:",
      round(1 / (5 * np.sqrt(2 * np.pi)), 4))

# chi-squared: W = Z1^2 + ... + Zk^2, Zi standard normal
print("Chi2(1): P(W <= 1) = P(-1 <= Z <= 1) =",
      round(stats.chi2.cdf(1, df=1), 4))
for k in [1, 2, 5, 10]:
    print(f"Chi2({k}): mean = {k}, median = "
          f"{stats.chi2.median(df=k):.3f}, P(W <= {k}) = "
          f"{stats.chi2.cdf(k, df=k):.4f}")


# ----------------------------------------------------------------------
# 7. Sampling from a distribution (Lecture 29)
# ----------------------------------------------------------------------
show("7. Sampling via the CDF / inverse CDF (Lecture 29)")

# colors: green 0.3, blue 0.5, orange 0.2 -> strip [0,.3) [.3,.8) [.8,1)
rng = np.random.default_rng(42)
u = rng.random(10000)
colors = np.where(u < 0.3, "green", np.where(u < 0.8, "blue", "orange"))
for c, p in [("green", 0.3), ("blue", 0.5), ("orange", 0.2)]:
    print(f"{c}: sampled frequency {np.mean(colors == c):.4f} "
          f"(target {p})")

# continuous: x = F^{-1}(u) with u uniform(0,1) gives normal samples
u = rng.random(10000)
x = stats.norm.ppf(u)  # inverse CDF of the standard normal
print(f"normal samples via inverse CDF (seed 42): mean = {x.mean():.4f}, "
      f"std = {x.std():.4f} (target 0 and 1)")
print("fraction within 1 sigma:", round(np.mean(np.abs(x) <= 1), 4),
      "(exact 0.6827)")
