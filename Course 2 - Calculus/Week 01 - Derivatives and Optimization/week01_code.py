"""
Week 01 - Derivatives and Optimization
NumPy demos matching the examples from the lectures.

Run:  python week01_code.py
"""

import numpy as np


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def secant(f, x, dx):
    """Slope of the secant line of f between x and x + dx."""
    return (f(x + dx) - f(x)) / dx


# ----------------------------------------------------------------------
# 1. Average velocity from the speedometer table (Lecture 04)
#    10 s -> 122 m, 15 s -> 202 m : (202-122)/5 = 16 m/s
#    12 s -> 155 m, 13 s -> 170 m : (170-155)/1 = 15 m/s
#    19 s -> 265 m, 20 s -> 265 m : slope 0, car stopped (Lecture 06)
# ----------------------------------------------------------------------
show("1. Average velocity = secant slope (Lectures 04, 06)")

for t1, x1, t2, x2 in [(10, 122, 15, 202), (12, 155, 13, 170),
                       (19, 265, 20, 265)]:
    print(f"from {t1}s ({x1} m) to {t2}s ({x2} m): "
          f"average velocity = {(x2 - x1) / (t2 - t1):.1f} m/s")


# ----------------------------------------------------------------------
# 2. Secant slopes approaching the derivative (Lectures 09-11, 15)
#    x^2 at x=1 -> 2        x^3 at x=0.5 -> 0.75
#    1/x at x=1 -> -1       e^x at x=2   -> e^2 = 7.389...
# ----------------------------------------------------------------------
show("2. Shrinking the interval: secant slopes -> derivative")

cases = [
    ("x^2  at x = 1  ", lambda x: x**2, 1.0, 2.0),
    ("x^3  at x = 0.5", lambda x: x**3, 0.5, 0.75),
    ("1/x  at x = 1  ", lambda x: 1 / x, 1.0, -1.0),
    ("e^x  at x = 2  ", np.exp, 2.0, np.exp(2)),
]
for name, f, x, exact in cases:
    slopes = [secant(f, x, dx) for dx in [1, 0.5, 0.25, 0.125, 1 / 16, 0.001]]
    print(name, " ".join(f"{s:.4f}" for s in slopes),
          f"-> derivative {exact:.4f}")


# ----------------------------------------------------------------------
# 3. The number e as a limit (Lecture 14)
#    Bank n: (1 + 1/n)^n dollars after one year, starting from $1.
# ----------------------------------------------------------------------
show("3. Compounding: (1 + 1/n)^n -> e (Lecture 14)")

for n in [1, 2, 3, 10, 12, 100, 365, 1000]:
    print(f"bank {n:>5}: (1 + 1/{n})^{n} = {(1 + 1 / n) ** n:.6f}")
print("e =", np.e)
print("after 4 years: bank 1 =", 2.0**4,
      "| bank 2 =", round(2.25**4, 2),
      "| bank 3 =", round((64 / 27) ** 4, 2))


# ----------------------------------------------------------------------
# 4. Derivative rules checked numerically (Lectures 18-21)
#    Central difference as a stand-in for the true derivative.
# ----------------------------------------------------------------------
show("4. Scalar / sum / product / chain rules, numeric check")


def numeric_derivative(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


x = 1.3
# scalar: (2 x^2)' = 4x
print("scalar: (2x^2)' at 1.3 =", round(numeric_derivative(lambda t: 2 * t**2, x), 6),
      "| 4x =", 4 * x)
# sum: (x^2 + sin x)' = 2x + cos x
print("sum:    (x^2+sin x)' at 1.3 =",
      round(numeric_derivative(lambda t: t**2 + np.sin(t), x), 6),
      "| 2x+cos x =", round(2 * x + np.cos(x), 6))
# product: (x^2 e^x)' = 2x e^x + x^2 e^x
print("product:(x^2 e^x)' at 1.3 =",
      round(numeric_derivative(lambda t: t**2 * np.exp(t), x), 6),
      "| 2x e^x + x^2 e^x =", round(2 * x * np.exp(x) + x**2 * np.exp(x), 6))
# chain: ((x^2+1)^3)' = 3 (x^2+1)^2 * 2x
print("chain:  ((x^2+1)^3)' at 1.3 =",
      round(numeric_derivative(lambda t: (t**2 + 1) ** 3, x), 6),
      "| 3(x^2+1)^2 * 2x =", round(3 * (x**2 + 1) ** 2 * 2 * x, 6))
# trig + log spot checks (Lectures 13, 16)
print("trig:   (sin x)' at 0 =", round(numeric_derivative(np.sin, 0.0), 6),
      "| cos 0 = 1 ;  (cos x)' at pi/2 =",
      round(numeric_derivative(np.cos, np.pi / 2), 6), "| -sin(pi/2) = -1")
print("log:    (log y)' at y = e^2 =",
      round(numeric_derivative(np.log, np.exp(2)), 6),
      "| 1/e^2 =", round(np.exp(-2), 6))


# ----------------------------------------------------------------------
# 5. Squared loss: best house position is the average (Lectures 23-25)
#    Illustrative power lines at a=1, b=4, c=7 -> optimum x = 4.
#    Two lines at a, b -> optimum is the midpoint (a+b)/2.
# ----------------------------------------------------------------------
show("5. Squared loss optimum = average (Lectures 24-25)")

positions = np.array([1.0, 4.0, 7.0])
cost = lambda x: np.sum((x - positions) ** 2)
grid = np.linspace(-2, 10, 12001)
best = grid[np.argmin([cost(x) for x in grid])]
print("power lines at", positions, "-> average =", positions.mean())
print("grid search minimum at x =", best, "with cost", cost(best))
print("derivative 2*sum(x - a_i) at x = 4:",
      2 * np.sum(4.0 - positions), "(zero, as expected)")
print("two lines at 2 and 8 -> midpoint", (2 + 8) / 2)


# ----------------------------------------------------------------------
# 6. Log-loss coin game (Lecture 26)
#    Win = 7 heads then 3 tails. Coin 1 (p=0.7) beats fair and p=0.3,
#    and p = 0.7 is the best possible coin.
# ----------------------------------------------------------------------
show("6. Log-loss coin game: 7 heads, 3 tails (Lecture 26)")

for label, p in [("coin 1, p = 0.7", 0.7), ("coin 2, p = 0.5", 0.5),
                 ("coin 3, p = 0.3", 0.3)]:
    print(f"{label}: P(win) = p^7 (1-p)^3 = {p**7 * (1 - p)**3:.5f}")

grid = np.linspace(0.01, 0.99, 9801)
g = grid**7 * (1 - grid)**3
print("grid search: best p =", round(grid[np.argmax(g)], 3))
# derivative of G(p) = 7 log p + 3 log(1-p) is 7/p - 3/(1-p)
for p in [0.5, 0.7, 0.9]:
    print(f"G'({p}) = 7/p - 3/(1-p) = {7 / p - 3 / (1 - p):.4f}")
print("log-loss at p = 0.7:", round(-(7 * np.log(0.7) + 3 * np.log(0.3)), 4))
# why logs: a product of 1000 small probabilities underflows
print("0.5^1000 =", 0.5**1000, "| 1000*log(0.5) =", round(1000 * np.log(0.5), 1))
