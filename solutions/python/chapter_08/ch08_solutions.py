"""Chapter 8 -- Rank.

Reference solutions for CH08-PY01 (RREF and rank), CH08-PY02 (bases of the
fundamental subspaces), CH08-PY03 (numerical rank) and CH08-CHAL01
(structure from sound).
"""
from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------- CH08-PY01
def rref(A, tol=1e-10):
    """CH08-PY01: reduced row echelon form (R, pivot_columns) of a list-of-rows
    matrix; entries below tol * max|a_ij| count as zero."""
    R = [list(map(float, row)) for row in A]
    m = len(R)
    n = len(R[0]) if m else 0
    scale = max((abs(x) for row in R for x in row), default=0.0)
    if scale == 0.0:
        return R, []
    pivots, r = [], 0
    for c in range(n):
        if r == m:
            break
        # HINT: choose the largest |entry| in column c among rows r..m-1.
        p = max(range(r, m), key=lambda i: abs(R[i][c]))
        if abs(R[p][c]) <= tol * scale:
            continue
        R[r], R[p] = R[p], R[r]
        piv = R[r][c]
        R[r] = [x / piv for x in R[r]]
        for i in range(m):
            # HINT: clear column c in every other row (reduced form).
            if i != r and R[i][c] != 0.0:
                f = R[i][c]
                R[i] = [a - f * b for a, b in zip(R[i], R[r])]
        pivots.append(c)
        r += 1
    return R, pivots


def rank(A, tol=1e-10):
    """CH08-PY01: number of pivots (ILA Thm 8.5)."""
    return len(rref(A, tol)[1])


# ---------------------------------------------------------------- CH08-PY02
def null_space_basis(A, tol=1e-10):
    """CH08-PY02: basis of {x : A x = 0}, one vector per free variable."""
    R, piv = rref(A, tol)
    n = len(A[0])
    basis = []
    for f in (j for j in range(n) if j not in piv):
        # HINT: x_f = 1, other free variables 0, pivot variables from the RREF rows.
        v = [0.0] * n
        v[f] = 1.0
        for i, c in enumerate(piv):
            v[c] = -R[i][f]
        basis.append(v)
    return basis


def column_space_basis(A, tol=1e-10):
    """CH08-PY02: the columns of A (not of R!) at the pivot positions."""
    _, piv = rref(A, tol)
    return [[row[c] for row in A] for c in piv]


def row_space_basis(A, tol=1e-10):
    """CH08-PY02: the non-zero rows of the RREF (ILA Thm 8.3)."""
    R, piv = rref(A, tol)
    return [R[i] for i in range(len(piv))]


def left_null_space_basis(A, tol=1e-10):
    """CH08-PY02: basis of {y : y^T A = 0}, i.e. the null space of A^T."""
    AT = [list(col) for col in zip(*A)]
    return null_space_basis(AT, tol)


# ---------------------------------------------------------------- CH08-PY03
def low_rank_matrix(m=20, n=15, k=3, seed=18):
    """[provided] A random m x n matrix of exact rank k (as a NumPy array)."""
    rng = np.random.default_rng(seed)
    return rng.normal(size=(m, k)) @ rng.normal(size=(k, n))


def numerical_rank_table(sigmas=(0.0, 1e-10, 1e-6, 1e-2), tols=(1e-12, 1e-9, 1e-6, 1e-3, 1e-1), seed=18):
    """CH08-PY03: dict {(sigma, tol): rank} and dict {sigma: singular values}."""
    A0 = low_rank_matrix(seed=seed)
    rng = np.random.default_rng(seed + 1)
    noise = rng.normal(size=A0.shape)
    table, svals = {}, {}
    for s in sigmas:
        A = A0 + s * noise
        # HINT: the SVD is only a diagnostic here (enrichment).
        svals[s] = np.linalg.svd(A, compute_uv=False)
        for t in tols:
            table[(s, t)] = rank(A.tolist(), t)
    return table, svals


# --------------------------------------------------------------- CH08-CHAL01
def incidence_matrix(n_nodes, edges):
    """CH08-APP01 helper: node-branch incidence matrix (-1 at start, +1 at end)."""
    G = [[0.0] * len(edges) for _ in range(n_nodes)]
    for e, (a, b) in enumerate(edges):
        G[a][e] -= 1.0
        G[b][e] += 1.0
    return G


def compaction_matrix(r, s):
    """CH08-CHAL01: B with b_ij = -1/2 (d_ij^2 - d_i1^2 - d_1j^2 + d_11^2), i, j >= 2,
    from receiver positions r (m x 3) and sender positions s (n x 3)."""
    r, s = np.asarray(r, float), np.asarray(s, float)
    D2 = ((r[:, None, :] - s[None, :, :]) ** 2).sum(axis=2)
    return distances_to_compaction(np.sqrt(D2))


def distances_to_compaction(D):
    """CH08-CHAL01: compaction matrix from a measured distance matrix D (m x n)."""
    D2 = np.asarray(D, float) ** 2
    # HINT: double-difference against the first row and first column.
    return -0.5 * (D2[1:, 1:] - D2[1:, :1] - D2[:1, 1:] + D2[0, 0])


def simulate_sfs(m=8, n=12, room=(5.0, 4.0, 3.0), sigma=0.0, seed=19):
    """CH08-CHAL01: (B, r, s, singular values) for random positions and noisy distances."""
    rng = np.random.default_rng(seed)
    r = rng.uniform(0, 1, size=(m, 3)) * room
    s = rng.uniform(0, 1, size=(n, 3)) * room
    D = np.sqrt(((r[:, None, :] - s[None, :, :]) ** 2).sum(axis=2))
    D = D + sigma * rng.normal(size=D.shape)
    B = distances_to_compaction(D)
    return B, r, s, np.linalg.svd(B, compute_uv=False)


if __name__ == "__main__":
    A = [[1, 2, 0, 1], [2, 4, 1, 4], [3, 6, 2, 7]]
    print(rank(A), null_space_basis(A), column_space_basis(A), left_null_space_basis(A))
    print(rref([[1, 1, 1, 1, 1, 1], [1, 1, 1, 0, 1, 0], [1, 1, -1, 0, -1, 2], [1, 1, 1, 0, 1, 2]])[1])
    table, sv = numerical_rank_table()
    for (s, t), rk in sorted(table.items()):
        print(f"sigma={s:7.0e} tol={t:7.0e} rank={rk}")
    for sigma in (0, 0.001, 0.01, 0.05, 0.2, 0.5):
        print(sigma, np.round(simulate_sfs(sigma=sigma)[3][:6], 4))
