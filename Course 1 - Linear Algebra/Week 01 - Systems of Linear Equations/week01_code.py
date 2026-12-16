"""
Week 01 - Systems of Linear Equations
NumPy demos matching the examples from the lectures.

Run:  python week01_code.py
"""

import numpy as np


def show(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------------
# 1. Solving the apple / banana system (Lecture 08)
#    a + b = 10
#    a + 2b = 12        ->  a = 8, b = 2
# ----------------------------------------------------------------------
show("1. Apple and banana: a + b = 10, a + 2b = 12")

A = np.array([[1, 1],
              [1, 2]], dtype=float)
y = np.array([10, 12], dtype=float)

x = np.linalg.solve(A, y)
print("A =\n", A)
print("y =", y)
print("solution [a, b] =", x)          # [8. 2.]
print("check A @ x =", A @ x)          # should give back y
print("det(A) =", round(np.linalg.det(A), 10))   # 1.0 -> non-singular


# ----------------------------------------------------------------------
# 2. Three fruits (Lecture 08)
#    a + b + c = 10, a + 2b + c = 15, a + b + 2c = 12
#    -> a = 3, b = 5, c = 2
# ----------------------------------------------------------------------
show("2. Apple, banana, cherry (3x3 system)")

A3 = np.array([[1, 1, 1],
               [1, 2, 1],
               [1, 1, 2]], dtype=float)
y3 = np.array([10, 15, 12], dtype=float)

x3 = np.linalg.solve(A3, y3)
print("solution [a, b, c] =", x3)      # [3. 5. 2.]
print("check A3 @ x3 =", A3 @ x3)
print("det(A3) =", round(np.linalg.det(A3), 10))  # 1.0


# ----------------------------------------------------------------------
# 3. The course-scores system (Lecture 06)
#    a + c - p = 6, a - c + 2p = 4, 4a - 2c + p = 10
#    -> a = 4, c = 4, p = 2
# ----------------------------------------------------------------------
show("3. Course scores: a + c - p = 6, a - c + 2p = 4, 4a - 2c + p = 10")

As = np.array([[1, 1, -1],
               [1, -1, 2],
               [4, -2, 1]], dtype=float)
ys = np.array([6, 4, 10], dtype=float)

xs = np.linalg.solve(As, ys)
print("solution [a, c, p] =", xs)      # [4. 4. 2.]
print("check As @ xs =", As @ xs)
print("det(As) =", round(np.linalg.det(As), 10))  # 8.0 -> non-singular


# ----------------------------------------------------------------------
# 4. Singular systems: redundant and contradictory (Lectures 08, 11)
#    a + b = 10, 2a + 2b = 20   (redundant, infinitely many solutions)
#    a + b = 10, 2a + 2b = 24   (contradictory, no solution)
#    Both share the same coefficient matrix, and it is singular.
# ----------------------------------------------------------------------
show("4. Singular matrix: rows [1, 1] and [2, 2]")

S = np.array([[1, 1],
              [2, 2]], dtype=float)
print("S =\n", S)
print("det(S) =", round(np.linalg.det(S), 10))    # 0.0 -> singular
print("rank(S) =", np.linalg.matrix_rank(S))      # 1, less than 2

for label, rhs in [("redundant   (2a + 2b = 20)", np.array([10, 20], dtype=float)),
                   ("contradictory (2a + 2b = 24)", np.array([10, 24], dtype=float))]:
    try:
        print(label, "->", np.linalg.solve(S, rhs))
    except np.linalg.LinAlgError as e:
        print(label, "-> np.linalg.solve fails:", e)


# ----------------------------------------------------------------------
# 5. Linear dependence of rows (Lecture 12)
#    Rows are dependent if one row is a linear combination of the others.
#    Quick check: rank < number of rows  <=>  dependent (square matrix).
# ----------------------------------------------------------------------
show("5. Linear dependence checks")

examples = {
    "rows [1,1] / [1,2] (independent)": np.array([[1, 1], [1, 2]], dtype=float),
    "rows [1,1] / [2,2] (row2 = 2*row1)": np.array([[1, 1], [2, 2]], dtype=float),
    "row3 = row1 + row2": np.array([[1, 0, 0],
                                    [0, 1, 0],
                                    [1, 1, 0]], dtype=float),
    "rows [1,1,1] / [2,2,2] / [3,3,3]": np.array([[1, 1, 1],
                                                  [2, 2, 2],
                                                  [3, 3, 3]], dtype=float),
    "row2 = average of row1 and row3": np.array([[1, 1, 1],
                                                 [1, 1, 2],
                                                 [1, 1, 3]], dtype=float),
    "fruit matrix (independent)": A3,
}

for name, M in examples.items():
    rank = np.linalg.matrix_rank(M)
    det = round(np.linalg.det(M), 10)
    kind = "dependent / singular" if rank < M.shape[0] else "independent / non-singular"
    print(f"{name:42s} rank = {rank}, det = {det:>5}  -> {kind}")


# ----------------------------------------------------------------------
# 6. Determinants (Lecture 13)
#    2x2: det = a*d - b*c
#    3x3: Sarrus rule (diagonals with wrap-around) - only works for 3x3.
#    Upper triangular: det = product of the diagonal.
# ----------------------------------------------------------------------
show("6. Determinants from the lecture quiz")


def det2(M):
    return M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]


quiz = [
    np.array([[5, 1], [-1, 3]], dtype=float),    # 5*3 - 1*(-1) = 16
    np.array([[2, -1], [-6, 3]], dtype=float),   # 2*3 - (-1)*(-6) = 0
]
for M in quiz:
    print("M =\n", M)
    print("  det by hand ad - bc =", det2(M),
          "| np.linalg.det =", round(np.linalg.det(M), 10),
          "|", "non-singular" if det2(M) != 0 else "singular")

tri = np.array([[1, 5, 7],
                [0, 2, 9],
                [0, 0, 3]], dtype=float)
print("\nupper triangular matrix:\n", tri)
print("det =", round(np.linalg.det(tri), 10),
      "= product of diagonal 1*2*3 =", 1 * 2 * 3)

tri_singular = np.array([[1, 5, 7],
                         [0, 2, 9],
                         [0, 0, 0]], dtype=float)
print("same but last diagonal entry 0 -> det =",
      round(np.linalg.det(tri_singular), 10), "(singular)")


# ----------------------------------------------------------------------
# 7. The lines quiz (Lecture 09): 3a + 2b = 8, 2a - b = 3 -> a = 2, b = 1
# ----------------------------------------------------------------------
show("7. Lines quiz: 3a + 2b = 8, 2a - b = 3")

Aq = np.array([[3, 2],
               [2, -1]], dtype=float)
xq = np.linalg.solve(Aq, np.array([8, 3], dtype=float))
print("solution [a, b] =", xq)         # [2. 1.]
print("det =", round(np.linalg.det(Aq), 10))  # -7.0, non-zero -> lines cross once
