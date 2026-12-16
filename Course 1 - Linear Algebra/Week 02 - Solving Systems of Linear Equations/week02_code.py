"""Week 02 demos: Gaussian elimination, rank, REF/RREF checks.

Examples follow the lectures: 5a+b=17 with 4a-3b=6, the singular
a+b=10 systems, and the 3x3 system from the Gaussian elimination video.
Run: python week02_code.py
"""
import numpy as np


def gaussian_elimination(A, b, tol=1e-10):
    """Solve Ax=b the course way on the augmented matrix.

    Forward phase: make each pivot 1, clear below it (row echelon form).
    Back phase: clear above each pivot (reduced row echelon form).
    Returns (status, x or None, final augmented matrix).
    status is 'unique', 'infinite', or 'none'.
    """
    M = np.hstack([np.array(A, dtype=float), np.array(b, dtype=float).reshape(-1, 1)])
    n_rows, n_cols = M.shape
    n_vars = n_cols - 1
    pivot_cols = []
    r = 0
    for c in range(n_vars):
        # find a row at or below r with a non-zero entry in column c
        piv = None
        for i in range(r, n_rows):
            if abs(M[i, c]) > tol:
                piv = i
                break
        if piv is None:
            continue  # free variable column, no pivot here
        M[[r, piv]] = M[[piv, r]]          # swap rows if needed
        M[r] = M[r] / M[r, c]              # pivot becomes 1
        for i in range(r + 1, n_rows):     # clear below the pivot
            if abs(M[i, c]) > tol:
                M[i] = M[i] - M[i, c] * M[r]
        pivot_cols.append(c)
        r += 1
        if r == n_rows:
            break

    # a row 0 ... 0 | k decides singular systems
    for i in range(n_rows):
        if np.all(np.abs(M[i, :n_vars]) < tol) and abs(M[i, n_vars]) > tol:
            return "none", None, M
    if len(pivot_cols) < n_vars:
        return "infinite", None, M

    # back substitution: clear above each pivot, bottom to top
    for i in reversed(range(len(pivot_cols))):
        c = pivot_cols[i]
        for j in range(i):
            if abs(M[j, c]) > tol:
                M[j] = M[j] - M[j, c] * M[i]
    return "unique", M[:, n_vars].copy(), M


def count_pivots(ref, tol=1e-10):
    """Rank from a row echelon form: number of pivot (leading non-zero) rows."""
    return sum(1 for row in np.asarray(ref, dtype=float)
               if np.any(np.abs(row) > tol))


def is_rref(M, tol=1e-10):
    """Check reduced row echelon form: pivots are 1, staircase, zeros above."""
    M = np.asarray(M, dtype=float)
    prev_pivot_col = -1
    seen_zero_row = False
    for i, row in enumerate(M):
        nz = np.where(np.abs(row) > tol)[0]
        if len(nz) == 0:
            seen_zero_row = True
            continue
        if seen_zero_row:
            return False  # zero rows must be at the bottom
        c = nz[0]
        if c <= prev_pivot_col or abs(row[c] - 1) > tol:
            return False
        if np.any(np.abs(M[:i, c]) > tol):
            return False  # something non-zero above a pivot
        prev_pivot_col = c
    return True


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True)

    print("== 1. Non-singular 2x2 from the lecture: 5a+b=17, 4a-3b=6 ==")
    status, x, M = gaussian_elimination([[5, 1], [4, -3]], [17, 6])
    print("status:", status, " solution [a, b] =", x)
    print("final augmented matrix:\n", M)
    print("check A @ x =", np.array([[5, 1], [4, -3]]) @ x)

    print("\n== 2. Quiz: 2a+5b=46, 8a+b=32 ==")
    status, x, _ = gaussian_elimination([[2, 5], [8, 1]], [46, 32])
    print("status:", status, " solution [a, b] =", x)

    print("\n== 3. Singular systems ==")
    for name, A, b in [
        ("redundant    a+b=10, 2a+2b=20", [[1, 1], [2, 2]], [10, 20]),
        ("contradictory a+b=10, 2a+2b=24", [[1, 1], [2, 2]], [10, 24]),
        ("quiz         5a+b=11, 10a+2b=22", [[5, 1], [10, 2]], [11, 22]),
    ]:
        status, x, M = gaussian_elimination(A, b)
        print(f"{name}: status={status}, last row of [A|b] after reduction = {M[-1]}")

    print("\n== 4. 3x3 from the Gaussian elimination video ==")
    A = [[2, -1, 1], [2, 2, 4], [4, 1, 0]]
    b = [1, -2, -1]
    status, x, M = gaussian_elimination(A, b)
    print("status:", status, " solution [a, b, c] =", x)
    print("final augmented matrix:\n", M)
    print("numpy cross-check:", np.linalg.solve(np.array(A, float), np.array(b, float)))

    print("\n== 5. Rank: independent pieces of information ==")
    examples = {
        "non-singular [[5,1],[4,-3]]": [[5, 1], [4, -3]],
        "singular     [[1,1],[2,2]]": [[1, 1], [2, 2]],
        "zero matrix  [[0,0],[0,0]]": [[0, 0], [0, 0]],
        "3x3 full rank (video system)": A,
        "3x3 rows are multiples": [[1, 2, 3], [2, 4, 6], [3, 6, 9]],
    }
    for name, mat in examples.items():
        mat = np.array(mat, dtype=float)
        print(f"{name}: rank = {np.linalg.matrix_rank(mat)}, "
              f"det = {np.linalg.det(mat):.4f}" if mat.shape[0] == mat.shape[1]
              else f"{name}: rank = {np.linalg.matrix_rank(mat)}")

    print("\n== 6. Row operations preserve singularity (det of [[5,1],[4,3]] = 11) ==")
    base = np.array([[5.0, 1.0], [4.0, 3.0]])
    swapped = base[[1, 0]]
    scaled = base.copy(); scaled[0] *= 10
    added = base.copy(); added[0] = added[0] + added[1]
    for name, mat in [("original", base), ("swap rows", swapped),
                      ("row1 x 10", scaled), ("row1 + row2", added)]:
        print(f"{name:12s} det = {np.linalg.det(mat):7.1f}  rank = {np.linalg.matrix_rank(mat)}")

    print("\n== 7. REF / RREF checks ==")
    ref = [[1, 0.2], [0, 1]]
    rref = [[1, 0], [0, 1]]
    singular_ref = [[1, 0.2], [0, 0]]
    print("REF [[1,0.2],[0,1]]: pivots =", count_pivots(ref), " is_rref =", is_rref(ref))
    print("RREF [[1,0],[0,1]]: pivots =", count_pivots(rref), " is_rref =", is_rref(rref))
    print("singular REF [[1,0.2],[0,0]]: pivots =", count_pivots(singular_ref),
          " is_rref =", is_rref(singular_ref))
