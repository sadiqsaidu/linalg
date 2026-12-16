"""Chapter 6 -- The matrix.

Reference solutions for CH06-PY01 (three products), CH06-PY02 (Gauss-Jordan
inverse), CH06-PY03 (2D transformations), CH06-PY04 (colour matrices) and
CH06-CHAL01 (3D rotations and drift).  Matrices are lists of rows unless
stated otherwise.
"""
from __future__ import annotations

import math

import numpy as np


# ---------------------------------------------------------------- CH06-PY01
def transpose(A):
    """CH06-PY01: transpose of a list-of-rows matrix."""
    return [list(col) for col in zip(*A)]


def _check(A, B):
    if len(A[0]) != len(B):
        raise ValueError("inner dimensions differ")


def matmul_triple(A, B):
    """CH06-PY01: product by three nested loops, p_ij = sum_k a_ik b_kj."""
    _check(A, B)
    n, m, p = len(A), len(B), len(B[0])
    C = [[0.0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            s = 0.0
            # HINT: accumulate a_ik * b_kj over k.
            for k in range(m):
                s += A[i][k] * B[k][j]
            C[i][j] = s
    return C


def matmul_dots(A, B):
    """CH06-PY01: product via dot products of rows of A with columns of B."""
    _check(A, B)
    BT = transpose(B)
    # HINT: entry (i, j) is (row i of A) . (column j of B).
    return [[sum(a * b for a, b in zip(row, col)) for col in BT] for row in A]


def matmul_columns(A, B):
    """CH06-PY01: column j of AB is the combination sum_k b_kj * (column k of A)."""
    _check(A, B)
    cols = []
    for j in range(len(B[0])):
        col = [0.0] * len(A)
        for k in range(len(B)):
            # HINT: add b_kj times column k of A.
            col = [c + B[k][j] * A[i][k] for i, c in enumerate(col)]
        cols.append(col)
    return transpose(cols)


matmul = matmul_dots


# ---------------------------------------------------------------- CH06-PY02
def inverse(A, tol=1e-12):
    """CH06-PY02: inverse by Gauss-Jordan on (A | I) with partial pivoting.
    Raises ValueError("singular")."""
    n = len(A)
    # HINT: build the augmented matrix (A | I).
    M = [list(map(float, row)) + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(A)]
    scale = max(abs(x) for row in A for x in row) or 1.0
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(M[i][k]))
        if abs(M[p][k]) <= tol * scale:
            raise ValueError("singular")
        M[k], M[p] = M[p], M[k]
        piv = M[k][k]
        M[k] = [x / piv for x in M[k]]
        for i in range(n):
            # HINT: eliminate column k in ALL other rows (above and below).
            if i != k and M[i][k] != 0.0:
                f = M[i][k]
                M[i] = [a - f * b for a, b in zip(M[i], M[k])]
    return [row[n:] for row in M]


# ---------------------------------------------------------------- CH06-PY03
def rotation(phi):
    """CH06-PY03: 2D rotation matrix R(phi) (ILA Def. 6.10)."""
    c, s = math.cos(phi), math.sin(phi)
    return [[c, -s], [s, c]]


def scaling(fx, fy):
    """CH06-PY03: 2D scaling matrix S(fx, fy)."""
    return [[fx, 0.0], [0.0, fy]]


def shear_xy(s):
    """CH06-PY03: shear H_xy(s): x <- x + s*y."""
    return [[1.0, s], [0.0, 1.0]]


def apply(M, points):
    """CH06-PY03: images M p of a list of 2D points."""
    return [tuple(sum(M[i][k] * p[k] for k in range(2)) for i in range(2)) for p in points]


def compose(*Ms):
    """CH06-PY03: matrix of 'apply Ms[0] first, then Ms[1], ...', i.e. Ms[-1] ... Ms[0]."""
    result = [[1.0, 0.0], [0.0, 1.0]]
    for M in Ms:
        # HINT: a later transformation multiplies from the LEFT.
        result = matmul(M, result)
    return result


def house():
    """[provided] A small house-shaped polygon (closed list of 2D points)."""
    return [(0, 0), (1, 0), (1, 1), (0.5, 1.5), (0, 1), (0, 0)]


def plot_shapes(shapes, labels=None, ax=None):
    """[provided] Plot several polygons with equal axis scaling."""
    import matplotlib.pyplot as plt

    if ax is None:
        _, ax = plt.subplots(figsize=(5, 5))
    for k, pts in enumerate(shapes):
        xs, ys = zip(*pts)
        ax.plot(xs, ys, marker="o", label=None if labels is None else labels[k])
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    if labels:
        ax.legend()
    return ax


# ---------------------------------------------------------------- CH06-PY04
def synthetic_image(h=64, w=96):
    """[provided] A reproducible RGB test image with gradients and patches (H x W x 3, floats in [0,1])."""
    y, x = np.mgrid[0:h, 0:w]
    img = np.zeros((h, w, 3))
    img[..., 0] = x / (w - 1)
    img[..., 1] = y / (h - 1)
    img[..., 2] = 0.5 + 0.5 * np.sin(x / 7.0) * np.cos(y / 5.0)
    img[h // 4: h // 2, w // 4: w // 2] = [0.9, 0.2, 0.1]
    return np.clip(img, 0, 1)


def greyscale_matrix():
    """CH06-PY04: matrix giving r' = g' = b' = 0.3 r + 0.6 g + 0.1 b (ILA Sec. 6.1)."""
    return [[0.3, 0.6, 0.1]] * 3


def sepia_matrix():
    """CH06-PY04: the classic sepia-tone matrix."""
    return [[0.393, 0.769, 0.189], [0.349, 0.686, 0.168], [0.272, 0.534, 0.131]]


def channel_swap_matrix():
    """CH06-PY04: permutation sending R -> G, G -> B, B -> R."""
    # HINT: new G = old R, new B = old G, new R = old B.
    return [[0.0, 0.0, 1.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]]


def apply_colour_matrix(img, M):
    """CH06-PY04: apply M to every pixel of an (H, W, 3) array and clip to [0, 1]."""
    # HINT: pixels are rows here, so use img @ M^T.
    return np.clip(np.asarray(img) @ np.asarray(M, dtype=float).T, 0.0, 1.0)


# --------------------------------------------------------------- CH06-CHAL01
def rot_x(phi):
    """CH06-CHAL01: rotation about the x-axis (ILA Def. 6.13)."""
    c, s = math.cos(phi), math.sin(phi)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rot_y(phi):
    """CH06-CHAL01: rotation about the y-axis (note the sign pattern)."""
    c, s = math.cos(phi), math.sin(phi)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_z(phi):
    """CH06-CHAL01: rotation about the z-axis."""
    c, s = math.cos(phi), math.sin(phi)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def orthonormalize(R):
    """CH06-CHAL01: repair a nearly orthogonal 3x3 matrix with cross products
    (ILA Ex. 4.5): keep column 1's direction, c3 = c1 x c2 normalised, c2 = c3 x c1."""
    R = np.asarray(R, dtype=float)
    c1 = R[:, 0] / np.linalg.norm(R[:, 0])
    # HINT: build c3 from c1 and the old c2, then recompute c2.
    c3 = np.cross(c1, R[:, 1])
    c3 /= np.linalg.norm(c3)
    c2 = np.cross(c3, c1)
    return np.column_stack([c1, c2, c3])


def drift_experiment(steps=100_000, delta=1e-3, repair_every=None, dtype=np.float32):
    """CH06-CHAL01: max |R^T R - I| after repeated small rotations."""
    step = (rot_z(delta) @ rot_x(delta)).astype(dtype)
    R = np.eye(3, dtype=dtype)
    for k in range(1, steps + 1):
        R = (step @ R).astype(dtype)
        if repair_every and k % repair_every == 0:
            R = orthonormalize(R).astype(dtype)
    return float(np.abs(R.T.astype(np.float64) @ R.astype(np.float64) - np.eye(3)).max())


if __name__ == "__main__":
    A = [[1, 2, 0], [-1, 3, 4]]; B = [[2, 1], [0, -1], [3, 2]]
    print(matmul_triple(A, B), matmul_columns(A, B))
    print(inverse([[1, 2, 3], [0, 1, 4], [5, 6, 0]]))
    print("drift float32:", drift_experiment())
    print("drift repaired:", drift_experiment(repair_every=100))
