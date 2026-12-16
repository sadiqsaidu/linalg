"""Chapter 5 -- Gaussian elimination.

Reference solutions for CH05-PY01 (partial pivoting), CH05-PY02 (full
solution sets via RREF), CH05-PY03 (pivoting experiment), CH05-PY04 (circle
fit and colour conversion) and CH05-CHAL01 (truss equilibrium).
Matrices are lists of rows; no numpy.linalg is used.
"""
from __future__ import annotations

import math


# ---------------------------------------------------------------- CH05-PY01
def gauss_solve(A, b, tol=1e-12):
    """CH05-PY01: solve the square system A x = b by elimination with partial
    pivoting and back-substitution.  Raises ValueError("singular")."""
    n = len(A)
    # HINT: work on an augmented copy [A | b] so the inputs are not modified.
    M = [list(map(float, row)) + [float(bi)] for row, bi in zip(A, b)]
    scale = max((abs(x) for row in A for x in row), default=1.0) or 1.0
    for k in range(n):
        # HINT: partial pivoting -- bring the largest |entry| of column k (rows k..n-1) to row k.
        p = max(range(k, n), key=lambda i: abs(M[i][k]))
        if abs(M[p][k]) <= tol * scale:
            raise ValueError("singular")
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, n):
            # HINT: eliminate below the pivot with rule 3 (add a multiple of row k).
            f = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= f * M[k][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        # HINT: back-substitution from the last row upwards.
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


# ---------------------------------------------------------------- CH05-PY02
def rref(A, tol=1e-10):
    """CH05-PY02: reduced row echelon form of a list-of-rows matrix.
    Returns (R, pivot_columns)."""
    R = [list(map(float, row)) for row in A]
    m = len(R)
    n = len(R[0]) if m else 0
    scale = max((abs(x) for row in R for x in row), default=1.0) or 1.0
    pivots = []
    r = 0
    for c in range(n):
        if r == m:
            break
        p = max(range(r, m), key=lambda i: abs(R[i][c]))
        if abs(R[p][c]) <= tol * scale:
            continue  # HINT: no usable pivot in this column -- skip it (ILA Ex. 5.5).
        R[r], R[p] = R[p], R[r]
        piv = R[r][c]
        R[r] = [x / piv for x in R[r]]
        for i in range(m):
            if i != r and R[i][c] != 0.0:
                f = R[i][c]
                R[i] = [a - f * b for a, b in zip(R[i], R[r])]
        pivots.append(c)
        r += 1
    return R, pivots


def solve_system(A, b, tol=1e-10):
    """CH05-PY02: complete solution set of A x = b for rectangular A.
    Returns (status, xp, basis) with status in {"none","unique","infinite"}."""
    m, n = len(A), len(A[0])
    # HINT: row-reduce the augmented matrix [A | b].
    aug = [list(row) + [bi] for row, bi in zip(A, b)]
    R, piv = rref(aug, tol)
    if n in piv:  # HINT: a pivot in the last column means a row 0 = c, c != 0.
        return "none", None, []
    xp = [0.0] * n
    for i, c in enumerate(piv):
        xp[c] = R[i][n]
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        # HINT: one basis vector per free variable (set it to 1, the others to 0).
        v = [0.0] * n
        v[f] = 1.0
        for i, c in enumerate(piv):
            v[c] = -R[i][f]
        basis.append(v)
    return ("unique" if not free else "infinite"), xp, basis


# ---------------------------------------------------------------- CH05-PY03
def solve_no_pivot(A, b):
    """CH05-PY03: Gaussian elimination WITHOUT row swaps (for comparison).
    Docstring for students: explain why a tiny pivot ruins the result."""
    n = len(A)
    M = [list(map(float, row)) + [float(bi)] for row, bi in zip(A, b)]
    for k in range(n):
        # HINT: same as gauss_solve but never swap rows.
        for i in range(k + 1, n):
            f = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= f * M[k][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def pivot_errors(eps_values):
    """CH05-PY03: for each eps return (eps, err_no_pivot, err_pivot), the
    absolute errors in x1 for [[eps,1],[1,1]] x = [1,2]."""
    out = []
    for eps in eps_values:
        A, b = [[eps, 1.0], [1.0, 1.0]], [1.0, 2.0]
        exact = 1.0 / (1.0 - eps)
        out.append((eps, abs(solve_no_pivot(A, b)[0] - exact), abs(gauss_solve(A, b)[0] - exact)))
    return out


# ---------------------------------------------------------------- CH05-PY04
def circle_through(P1, P2, P3):
    """CH05-PY04: ((u, v), r) of the circle through three points (ILA Ex. 5.3)."""
    # HINT: unknowns (w, u, v) with w = r^2 - u^2 - v^2; one linear equation per point.
    A = [[1.0, 2 * x, 2 * y] for x, y in (P1, P2, P3)]
    b = [x * x + y * y for x, y in (P1, P2, P3)]
    try:
        w, u, v = gauss_solve(A, b)
    except ValueError as exc:
        raise ValueError("points are collinear") from exc
    return (u, v), math.sqrt(w + u * u + v * v)


YCBCR = [[0.299, 0.587, 0.114], [-0.169, -0.331, 0.500], [0.500, -0.419, -0.081]]


def rgb_to_ycbcr(rgb):
    """CH05-PY04: forward transform of ILA Eq. (5.4)."""
    y = [sum(a * c for a, c in zip(row, rgb)) for row in YCBCR]
    return [y[0], y[1] + 128, y[2] + 128]


def ycbcr_to_rgb(ycc):
    """CH05-PY04: inverse transform by solving the 3x3 system."""
    # HINT: subtract the offsets 128 first, then solve with gauss_solve.
    return gauss_solve(YCBCR, [ycc[0], ycc[1] - 128, ycc[2] - 128])


# --------------------------------------------------------------- CH05-CHAL01
def truss_system(nodes, members, supports, loads):
    """CH05-CHAL01: equilibrium equations of a pin-jointed planar truss.

    nodes:    list of (x, y)
    members:  list of (i, j) node index pairs
    supports: list of (node, direction) with direction (dx, dy) of a reaction
    loads:    dict node -> (Fx, Fy)
    Returns (A, b): rows = (node, x/y), columns = member forces then reactions.
    Tension is positive (a member pulls each end towards the other end)."""
    nrow = 2 * len(nodes)
    ncol = len(members) + len(supports)
    A = [[0.0] * ncol for _ in range(nrow)]
    for k, (i, j) in enumerate(members):
        (xi, yi), (xj, yj) = nodes[i], nodes[j]
        L = math.hypot(xj - xi, yj - yi)
        ux, uy = (xj - xi) / L, (yj - yi) / L
        # HINT: member k pulls node i towards j (+u) and node j towards i (-u).
        A[2 * i][k] += ux
        A[2 * i + 1][k] += uy
        A[2 * j][k] -= ux
        A[2 * j + 1][k] -= uy
    for s, (node, (dx, dy)) in enumerate(supports):
        A[2 * node][len(members) + s] += dx
        A[2 * node + 1][len(members) + s] += dy
    b = [0.0] * nrow
    for node, (fx, fy) in loads.items():
        b[2 * node] -= fx
        b[2 * node + 1] -= fy
    return A, b


if __name__ == "__main__":
    print(gauss_solve([[1, 1, 1], [2, -1, 3], [1, 2, -1]], [4, 14, -3]))
    print(gauss_solve([[5, 4, 3, 2], [4, 2, 6, 3], [3, 1, 7, 5], [2, 3, 5, 1]], [1496, 1175, 958, 861]))
    print(solve_system([[1, -1, 1], [2, 1, -1], [1, 2, -2]], [1, 2, 1]))
    for e, a, p in pivot_errors([10.0**-k for k in (1, 4, 7, 10, 13, 15, 16, 17)]):
        print(f"eps={e:7.0e}  no-pivot err={a:9.2e}  pivot err={p:9.2e}")
    print(circle_through((-2, 3), (-1, 1), (-1, 2)))
    print(ycbcr_to_rgb([180, 80, 150]))
    nodes = [(0, 0), (4, 0), (2, 2)]
    A, b = truss_system(nodes, [(0, 1), (0, 2), (1, 2)], [(0, (1, 0)), (0, (0, 1)), (1, (0, 1))], {2: (0, -10)})
    print("truss:", solve_system(A, b)[:2])
