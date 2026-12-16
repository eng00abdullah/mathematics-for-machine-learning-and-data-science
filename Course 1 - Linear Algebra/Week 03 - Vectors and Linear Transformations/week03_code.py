"""Week 03 - Vectors and Linear Transformations.

Small numpy demos following the examples from the lectures.
Run: python week03_code.py
"""
import numpy as np


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# 1) Vector norms and direction: v = (4, 3)
section("1) Norms and direction of v = (4, 3)")
v = np.array([4.0, 3.0])
print("v =", v)
print("L1 norm |4| + |3| =", np.linalg.norm(v, ord=1))
print("L2 norm sqrt(4^2 + 3^2) =", np.linalg.norm(v))
theta = np.arctan2(3, 4)
print(f"angle theta = arctan(3/4) = {theta:.4f} rad = {np.degrees(theta):.2f} degrees")
print("(2, 1.5) has norm", np.linalg.norm([2, 1.5]), "but the same direction")

# 2) Vector addition, subtraction, distance, scaling
section("2) Vector operations")
u = np.array([4.0, 1.0])
w = np.array([1.0, 3.0])
print("u + w =", u + w)          # (5, 4)
print("u - w =", u - w)          # (3, -2)
a = np.array([1.0, 5.0])
b = np.array([6.0, 2.0])
print("distance (1,5) to (6,2): L1 =", np.linalg.norm(a - b, ord=1),
      " L2 =", round(np.linalg.norm(a - b), 2))
x = np.array([1.0, 2.0])
print("3 * (1, 2) =", 3 * x)
print("-2 * (1, 2) =", -2 * x)

# 3) Dot product: the fruit example
section("3) Dot product (fruit example)")
amounts = np.array([2, 4, 1])    # apples, bananas, cherries
prices = np.array([3, 5, 2])     # dollars each
print("amounts . prices = 2*3 + 4*5 + 1*2 =", amounts @ prices)
print("v . v =", v @ v, " and ||v||^2 =", np.linalg.norm(v) ** 2)
print("transpose of amounts (column -> row):", amounts.reshape(1, -1))
M = np.array([[2, 1], [4, 0], [1, 5]])
print("3x2 matrix:\n", M)
print("its transpose is 2x3:\n", M.T)

# 4) Geometric dot product: angle, projection, orthogonality
section("4) Geometric dot product")
u = np.array([6.0, 2.0])
for name, other in [("(-1, 3) orthogonal", [-1, 3]),
                    ("(2, 4)  acute", [2, 4]),
                    ("(-4, 1) obtuse", [-4, 1])]:
    other = np.array(other, dtype=float)
    cos_theta = (u @ other) / (np.linalg.norm(u) * np.linalg.norm(other))
    angle = np.degrees(np.arccos(np.clip(cos_theta, -1, 1)))
    print(f"u . {name}: dot = {u @ other:.0f}, angle = {angle:.2f} degrees")
proj = (np.array([2.0, 4.0]) @ u) / (u @ u) * u
print("projection of (2, 4) onto (6, 2) =", proj)

# 5) Matrix times vector = stacked dot products
section("5) Matrix times vector (system of equations)")
A = np.array([[1, 1, 1],
              [1, 2, 1],
              [1, 1, 2]], dtype=float)
rhs = np.array([10, 15, 12], dtype=float)
sol = np.linalg.solve(A, rhs)
print("A =\n", A)
print("solution of A x = (10, 15, 12): x =", sol)
print("check A @ x =", A @ sol)
A4 = np.vstack([A, [2, 1, 1]])   # a fourth equation: 4x3 times length-3 vector
print("4x3 matrix times the same vector gives length", len(A4 @ sol), ":", A4 @ sol)

# 6) Matrices as linear transformations
section("6) Linear transformation A = [[3, 1], [1, 2]]")
A = np.array([[3.0, 1.0], [1.0, 2.0]])
for p in [(0, 0), (1, 0), (0, 1), (1, 1), (-2, 3)]:
    print(p, "->", tuple((A @ np.array(p, dtype=float)).astype(int)))

# 7) Transformation -> matrix: columns are where e1, e2 land
section("7) Reading a matrix off a transformation")
B = np.column_stack([[3, -1], [2, 3]])   # e1 -> (3, -1), e2 -> (2, 3)
print("matrix with those columns:\n", B)
print("B @ (1, 1) =", B @ [1, 1], " (lecture: (5, 2))")

# 8) Matrix multiplication = composing transformations
section("8) Matrix multiplication")
A = np.array([[3.0, 1.0], [1.0, 2.0]])     # first transformation
B = np.array([[2.0, -1.0], [0.0, 2.0]])    # second transformation
print("B @ A (apply A first, then B) =\n", B @ A)
print("A @ B (the other order, different!) =\n", A @ B)
# Rectangular example: only the entries given in the lecture are checked
row1 = np.array([3, 1, 4])
row2 = np.array([2, -1, 2])
col1 = np.array([3, 1, -2])
col2 = np.array([0, 5, 1])
print("row1 . col1 =", row1 @ col1, " row1 . col2 =", row1 @ col2,
      " row2 . col1 =", row2 @ col1)

# 9) Identity matrix
section("9) Identity matrix")
I = np.eye(5)
vec = np.array([1, 2, 3, 4, 5], dtype=float)
print("I @ (1,2,3,4,5) =", I @ vec)

# 10) Matrix inverse
section("10) Matrix inverse")
A = np.array([[3.0, 1.0], [1.0, 2.0]])
Ainv = np.linalg.inv(A)
print("A =\n", A)
print("A^-1 =\n", Ainv, " (= 1/5 * [[2, -1], [-1, 3]])")
print("A @ A^-1 =\n", np.round(A @ Ainv, 10))
print("det(A) =", np.linalg.det(A))

# 11) Which matrices have an inverse?
section("11) Singular vs non-singular")
S = np.array([[1.0, 2.0], [2.0, 4.0]])   # second row = 2 * first row
print("S =\n", S, " det(S) =", np.linalg.det(S))
try:
    np.linalg.inv(S)
except np.linalg.LinAlgError as e:
    print("inv(S) fails:", e)

# 12) Neural network layer / spam classifier as a matrix product
section("12) Spam classifier and AND perceptron")
# Rows are emails: [count of 'lottery', count of 'win'].
# Two rows are named in the lecture; the rest here are the AND table.
emails = np.array([[2, 1],    # lecture row 2 -> spam
                   [0, 1]])   # lecture row 5 -> not spam
weights = np.array([1.0, 1.0])
threshold = 1.5
scores = emails @ weights
print("scores =", scores, " spam?", scores > threshold)
print("with bias b = -1.5 instead: scores + b =", scores - 1.5,
      " spam?", scores - 1.5 > 0)

and_inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
and_scores = and_inputs @ weights - 1.5
print("AND inputs scores (with bias):", and_scores)
print("AND predictions (score > 0):", (and_scores > 0).astype(int))

# A tiny two-layer forward pass: each layer is W @ a + b, then activation
section("13) Tiny neural-net forward pass (matrices only)")
rng = np.random.default_rng(0)
x = np.array([2.0, 1.0])                    # one email: lottery x2, win x1
W1 = rng.normal(size=(3, 2))                # 3 hidden neurons, 2 inputs
b1 = np.zeros(3)
h = np.maximum(0, W1 @ x + b1)              # ReLU activation
W2 = rng.normal(size=(1, 3))
b2 = np.zeros(1)
out = W2 @ h + b2
print("input x =", x)
print("hidden activations h = relu(W1 @ x + b1) =", np.round(h, 3))
print("output = W2 @ h + b2 =", np.round(out, 3))
