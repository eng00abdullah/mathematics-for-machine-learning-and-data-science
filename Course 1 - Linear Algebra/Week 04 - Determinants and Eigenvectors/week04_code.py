"""
Week 04 - Determinants and Eigenvectors
Linear Algebra for Machine Learning and Data Science

Demos matching the lecture examples: determinant as area, det(AB),
det(A^-1), span / linear independence, eigenvalues and eigenvectors
(checked with A v = lambda v), repeated eigenvalues, projection,
variance / covariance, the covariance matrix, PCA, and a Markov
(discrete dynamical) system.

Run:  ~/venvs/ml/bin/python week04_code.py
Uses numpy and scikit-learn only.
"""

import numpy as np
from sklearn.decomposition import PCA

np.set_printoptions(precision=4, suppress=True)


def section(title):
    print("\n" + "=" * 64)
    print(title)
    print("=" * 64)


# ----------------------------------------------------------------------
section("1. Singularity, rank, determinant as area")
# Lecture matrix: sends the unit square to a parallelogram of area 5.
A = np.array([[3.0, 1.0],
              [1.0, 2.0]])
print("A =\n", A)
print("det(A) =", np.linalg.det(A), " (area of image of unit square)")
print("rank(A) =", np.linalg.matrix_rank(A), " (image is the whole plane)")

S = np.array([[1.0, 1.0],
              [2.0, 2.0]])
print("\nSingular S =\n", S)
print("det(S) =", np.linalg.det(S), " rank(S) =", np.linalg.matrix_rank(S))
print("S @ [1,0] =", S @ np.array([1.0, 0.0]),
      " S @ [0,1] =", S @ np.array([0.0, 1.0]),
      " S @ [1,1] =", S @ np.array([1.0, 1.0]), " (all on one line)")

Z = np.zeros((2, 2))
print("Zero matrix: det =", np.linalg.det(Z), " rank =", np.linalg.matrix_rank(Z))

# Swapping the columns flips the sign of the determinant (orientation).
A_swapped = A[:, ::-1]
print("\nA with columns swapped =\n", A_swapped)
print("det(swapped) =", np.linalg.det(A_swapped), " (same area, opposite orientation)")

# ----------------------------------------------------------------------
section("2. Determinant of a product: det(AB) = det(A) det(B)")
B = np.array([[1.0, 1.0],
              [-2.0, 1.0]])
print("B =\n", B, "\ndet(B) =", np.linalg.det(B))
print("A @ B =\n", A @ B)
print("det(A @ B) =", np.linalg.det(A @ B),
      " det(A) * det(B) =", np.linalg.det(A) * np.linalg.det(B))
print("det(A @ S) =", np.linalg.det(A @ S),
      " (one singular factor makes the product singular)")

# ----------------------------------------------------------------------
section("3. Determinant of an inverse: det(A^-1) = 1 / det(A)")
A_inv = np.linalg.inv(A)
print("A^-1 =\n", A_inv)
print("det(A^-1) =", np.linalg.det(A_inv), " 1/det(A) =", 1.0 / np.linalg.det(A))
print("det(I) =", np.linalg.det(np.eye(2)))

# A second lecture example: a matrix with determinant 8, inverse det 0.125.
C8 = np.array([[4.0, 0.0],
               [0.0, 2.0]])
print("\nExample det = 8 matrix: det =", np.linalg.det(C8),
      " det of its inverse =", np.linalg.det(np.linalg.inv(C8)))

# ----------------------------------------------------------------------
section("4. Span and linear independence (lecture example)")
v1 = np.array([-1.0, 1.0])
v2 = np.array([2.0, 1.0])
v3 = np.array([-5.0, 3.0])
# Solve alpha*v1 + beta*v2 = v3
alpha, beta = np.linalg.solve(np.column_stack([v1, v2]), v3)
print("v1 =", v1, " v2 =", v2, " v3 =", v3)
print(f"alpha = {alpha:.4f} (= 11/3), beta = {beta:.4f} (= -2/3)")
print("check alpha*v1 + beta*v2 =", alpha * v1 + beta * v2)
print("So {v1, v2, v3} is linearly dependent; {v1, v2} alone is a basis of R^2.")
print("rank of [v1 v2 v3] =", np.linalg.matrix_rank(np.column_stack([v1, v2, v3])))

# ----------------------------------------------------------------------
section("5. Eigenvalues / eigenvectors of [[2, 1], [0, 3]]")
M = np.array([[2.0, 1.0],
              [0.0, 3.0]])
vals, vecs = np.linalg.eig(M)
vals, vecs = vals.real, vecs.real  # eigenvalues are real here
order = np.argsort(vals)
vals, vecs = vals[order], vecs[:, order]
for i in range(2):
    v = vecs[:, i]
    print(f"lambda = {vals[i]:.4f}, v = {v}, A v = {M @ v}, "
          f"lambda v = {vals[i] * v}, match = {np.allclose(M @ v, vals[i] * v)}")
print("Lecture pairs: lambda=2 with (1,0); lambda=3 with (1,1) (up to scale).")
print("Non-eigenvector (-1,2) ->", M @ np.array([-1.0, 2.0]),
      " (direction changes)")
print("Same via eigenbasis: (-1,2) = -3*(1,0) + 2*(1,1), so")
print("  image = -3*2*(1,0) + 2*3*(1,1) =", -6 * np.array([1.0, 0.0]) + 6 * np.array([1.0, 1.0]))

# Characteristic polynomial: det(M - lambda I) = (2-lambda)(3-lambda)
for lam in [0.0, 2.0, 3.0, 5.0]:
    print(f"  det(M - {lam} I) = {np.linalg.det(M - lam * np.eye(2)):.4f}"
          f"   (2-lambda)(3-lambda) = {(2 - lam) * (3 - lam):.4f}")

# ----------------------------------------------------------------------
section("6. Quiz matrix [[9, 4], [4, 3]] (also the PCA covariance matrix)")
Q = np.array([[9.0, 4.0],
              [4.0, 3.0]])
vals, vecs = np.linalg.eig(Q)
vals, vecs = vals.real, vecs.real
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]
for i in range(2):
    v = vecs[:, i]
    print(f"lambda = {vals[i]:.4f}, unit v = {v}, A v = {Q @ v}, "
          f"lambda v = {vals[i] * v}, match = {np.allclose(Q @ v, vals[i] * v)}")
print("Lecture pairs (unnormalised): lambda=11 with (2,1); lambda=1 with (-1,2).")
print("Check Q @ (2,1) =", Q @ np.array([2.0, 1.0]), "= 11*(2,1)")
print("Check Q @ (-1,2) =", Q @ np.array([-1.0, 2.0]), "= 1*(-1,2)")
print("Characteristic polynomial: lambda^2 - 12 lambda + 11 = (lambda-11)(lambda-1)")
print("Explained variance if this is a covariance matrix:",
      vals / vals.sum(), " (11/12 and 1/12)")

# ----------------------------------------------------------------------
section("7. 3x3 example from the lecture")
A3 = np.array([[2.0, 1.0, -1.0],
               [1.0, 0.0, -3.0],
               [-1.0, -3.0, 0.0]])
# Lecture eigenvectors, with the pairing corrected (see notes):
pairs = [(4.0, np.array([1.0, 1.0, -1.0])),
         (1.0, np.array([2.0, -1.0, 1.0])),
         (-3.0, np.array([0.0, 1.0, 1.0]))]
for lam, v in pairs:
    print(f"lambda = {lam:5.1f}, v = {v}, A v = {A3 @ v}, "
          f"lambda v = {lam * v}, match = {np.allclose(A3 @ v, lam * v)}")
print("np.linalg.eig eigenvalues:", np.sort(np.linalg.eigvals(A3).real))

# ----------------------------------------------------------------------
section("8. Repeated eigenvalues: enough eigenvectors or not?")
# First lecture matrix: eigenvalue 2 repeated, but two directions for it.
R1 = np.array([[2.0, 0.0, 0.0],
               [-1.0, 4.0, -0.5],
               [0.0, 0.0, 2.0]])
# Second: one entry changed (bottom-left 0 -> 4); only one direction for 2.
R2 = np.array([[2.0, 0.0, 0.0],
               [-1.0, 4.0, -0.5],
               [4.0, 0.0, 2.0]])
for name, R in [("R1 (bottom-left 0)", R1), ("R2 (bottom-left 4)", R2)]:
    print(f"\n{name}: eigenvalues = {np.sort(np.linalg.eigvals(R).real)}")
    for lam in [4.0, 2.0]:
        # dimension of eigenspace = 3 - rank(R - lambda I)
        dim = 3 - np.linalg.matrix_rank(R - lam * np.eye(3))
        print(f"  lambda = {lam}: eigenspace dimension = {dim}")
print("R1: lambda=4 -> (0,1,0); lambda=2 -> (2,1,0) and (1,1,2): eigenbasis exists.")
print("R2: lambda=4 -> (0,1,0); lambda=2 -> only direction (0,1,4): no eigenbasis.")

# ----------------------------------------------------------------------
section("9. Projection onto the line y = x")
pts = np.array([[1.0, 1.0],
                [1.2, 1.6]])
u = np.array([1.0, 1.0]) / np.sqrt(2)     # unit vector along the line
print("unit direction u =", u)
print("projected coordinates (distance along line) =", pts @ u)
print("Lecture values for its four points: 1.4142, 1.9799, -0.2121, -1.344")
print("General rule: A_p = A V, columns of V are unit direction vectors.")

# ----------------------------------------------------------------------
section("10. Variance and covariance")
# A 5-value example with the same totals as the lecture (sum 45, mean 9,
# squared differences summing to 64, variance 16).
x = np.array([3.0, 8.0, 10.0, 10.0, 14.0])
print("x =", x, " mean =", x.mean())
print("squared differences sum =", np.sum((x - x.mean()) ** 2))
print("sample variance (divide by n-1) =", x.var(ddof=1))
print("population variance (divide by n) =", x.var(ddof=0))

# ----------------------------------------------------------------------
section("11. Covariance matrix from data")
rng = np.random.default_rng(7)
n = 200
base = rng.normal(0, 1, n)
X = np.column_stack([2.0 * base + rng.normal(0, 0.6, n),
                     1.0 * base + rng.normal(0, 0.6, n)])
Xc = X - X.mean(axis=0)
C = Xc.T @ Xc / (n - 1)
print("data shape:", X.shape, " column means:", X.mean(axis=0))
print("covariance matrix C = (1/(n-1)) Xc^T Xc =\n", C)
print("np.cov(X, rowvar=False) matches:", np.allclose(C, np.cov(X, rowvar=False)))
print("C is symmetric:", np.allclose(C, C.T))

# ----------------------------------------------------------------------
section("12. PCA by hand (covariance eigenvectors) and with sklearn")
vals, vecs = np.linalg.eig(C)
vals, vecs = vals.real, vecs.real
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]
print("eigenvalues of C:", vals)
print("eigenvectors (columns, unit length):\n", vecs)
print("orthogonal? dot of the two eigenvectors =", vecs[:, 0] @ vecs[:, 1])
print("explained variance ratio:", vals / vals.sum())
Z = Xc @ vecs[:, :1]
print("projected data shape (200 x 1):", Z.shape,
      " variance of projection:", Z.var(ddof=1), " (= largest eigenvalue)")

pca = PCA(n_components=2).fit(X)
print("\nsklearn PCA components:\n", pca.components_)
print("sklearn explained_variance_:", pca.explained_variance_)
print("sklearn explained_variance_ratio_:", pca.explained_variance_ratio_)
print("(component signs may flip; the direction/line is what matters)")

# Lecture covariance matrix [[9,4],[4,3]]: keep PC1 only.
print("\nLecture C = [[9,4],[4,3]]: eigenvalues 11 and 1,")
print("keeping PC1 keeps 11/12 =", 11 / 12, "of the total variance.")

# ----------------------------------------------------------------------
section("13. Discrete dynamical system (Markov weather model)")
# Columns = today's weather (sunny, cloudy, rainy); each column sums to 1.
P = np.array([[0.80, 0.45, 0.30],
              [0.15, 0.35, 0.40],
              [0.05, 0.20, 0.30]])
print("transition matrix P (columns sum to 1):\n", P)
print("column sums:", P.sum(axis=0))
state = np.array([0.0, 1.0, 0.0])        # today: cloudy for sure
for day in range(0, 12):
    print(f"x_{day:<2d} = {state}  sum = {state.sum():.4f}")
    state = P @ state
print("equilibrium (exact): [2/3, 2/9, 1/9] =",
      np.array([2 / 3, 2 / 9, 1 / 9]))
eq = np.array([2 / 3, 2 / 9, 1 / 9])
print("P @ equilibrium =", P @ eq, " = 1 * equilibrium:",
      np.allclose(P @ eq, eq))
vals, vecs = np.linalg.eig(P)
print("eigenvalues of P:", np.sort(vals.real))
