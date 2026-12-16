"""Chapter 9 -- Linear mappings.

Reference solutions for CH09-PY01 (visualising maps), CH09-PY02 (black-box
probing), CH09-PY03 (block-transform codec), CH09-APP01/APP02 helpers and
CH09-CHAL01 (graphics pipeline).
"""
from __future__ import annotations

import math
import random

import numpy as np


# ---------------------------------------------------------------- CH09-PY01
def transform_points(A, pts):
    """CH09-PY01: list of A p for 2D points p (A is a 2x2 list of rows)."""
    return [(A[0][0] * x + A[0][1] * y, A[1][0] * x + A[1][1] * y) for x, y in pts]


def grid_lines(n=5, extent=1.0, samples=50):
    """CH09-PY01: list of polylines (lists of points) forming a square grid."""
    lines = []
    ts = [-extent + 2 * extent * k / (samples - 1) for k in range(samples)]
    for i in range(n):
        c = -extent + 2 * extent * i / (n - 1)
        lines.append([(c, t) for t in ts])
        lines.append([(t, c) for t in ts])
    return lines


def circle_image_extremes(A, n=3600):
    """CH09-PY01: (max, min) of |A v| over n unit vectors v."""
    norms = []
    for k in range(n):
        t = 2 * math.pi * k / n
        # HINT: v = (cos t, sin t); record |A v|.
        x, y = math.cos(t), math.sin(t)
        norms.append(math.hypot(A[0][0] * x + A[0][1] * y, A[1][0] * x + A[1][1] * y))
    return max(norms), min(norms)


def plot_map(A, ax=None):
    """[provided] Draw the unit grid and circle before (grey) and after (blue) A."""
    import matplotlib.pyplot as plt

    if ax is None:
        _, ax = plt.subplots(figsize=(5, 5))
    for line in grid_lines():
        xs, ys = zip(*line)
        ax.plot(xs, ys, color="0.8", lw=0.8)
        xs, ys = zip(*transform_points(A, line))
        ax.plot(xs, ys, color="tab:blue", lw=0.8)
    circ = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 200)]
    xs, ys = zip(*transform_points(A, circ))
    ax.plot(xs, ys, color="tab:red", lw=2)
    ax.set_aspect("equal")
    return ax


# ---------------------------------------------------------------- CH09-PY02
def is_linear(F, n, trials=200, seed=0, tol=1e-9):
    """CH09-PY02: empirical test of additivity and homogeneity on random inputs."""
    rng = random.Random(seed)

    def close(a, b):
        scale = max(1.0, max(abs(x) for x in a), max(abs(x) for x in b))
        return all(abs(x - y) <= tol * scale for x, y in zip(a, b))

    for _ in range(trials):
        u = [rng.uniform(-10, 10) for _ in range(n)]
        v = [rng.uniform(-10, 10) for _ in range(n)]
        lam = rng.uniform(-5, 5)
        # HINT: compare F(u+v) with F(u)+F(v), and F(lam u) with lam F(u).
        Fu, Fv = F(u), F(v)
        if not close(F([a + b for a, b in zip(u, v)]), [a + b for a, b in zip(Fu, Fv)]):
            return False
        if not close(F([lam * a for a in u]), [lam * a for a in Fu]):
            return False
    return True


def matrix_of(F, n):
    """CH09-PY02: matrix (list of rows) whose columns are F(e_1), ..., F(e_n)."""
    cols = []
    for i in range(n):
        e = [0.0] * n
        e[i] = 1.0
        cols.append(list(F(e)))
    return [list(r) for r in zip(*cols)]


_HIDDEN = [[2.0, -1.0, 0.5], [0.0, 3.0, 1.0], [4.0, 0.0, -2.0]]


def box_a(x):
    """[provided] A black box: multiplication by a hidden 3x3 matrix."""
    return [sum(a * b for a, b in zip(row, x)) for row in _HIDDEN]


def box_b(x):
    """[provided] A black box that is *almost* linear (tiny quadratic term)."""
    y = box_a(x)
    return [y[0] + 1e-4 * x[0] * x[1], y[1], y[2]]


def box_c(x):
    """[provided] A black box: cross product with the fixed vector (1, 2, 3)."""
    a = (1.0, 2.0, 3.0)
    return [a[1] * x[2] - a[2] * x[1], a[2] * x[0] - a[0] * x[2], a[0] * x[1] - a[1] * x[0]]


# ---------------------------------------------------------------- CH09-PY03
H4 = 0.5 * np.array([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]], dtype=float)


def block_transform(X):
    """CH09-PY03: Y = H X H^T for a 4x4 block."""
    return H4 @ np.asarray(X, float) @ H4.T


def inverse_block_transform(Y):
    """CH09-PY03: X = H^T Y H (H is orthogonal)."""
    return H4.T @ np.asarray(Y, float) @ H4


def compress(img, keep):
    """CH09-PY03: keep the `keep` largest-magnitude coefficients in every 4x4 block."""
    img = np.asarray(img, float)
    out = np.empty_like(img)
    for i in range(0, img.shape[0], 4):
        for j in range(0, img.shape[1], 4):
            Y = block_transform(img[i:i + 4, j:j + 4])
            # HINT: zero all but the `keep` largest |coefficients|.
            if keep < 16:
                thresh_idx = np.argsort(np.abs(Y).ravel())[: 16 - keep]
                Yf = Y.ravel().copy()
                Yf[thresh_idx] = 0.0
                Y = Yf.reshape(4, 4)
            out[i:i + 4, j:j + 4] = inverse_block_transform(Y)
    return out


def psnr(a, b, peak=1.0):
    """CH09-PY03: peak signal-to-noise ratio in dB (inf if identical)."""
    mse = float(np.mean((np.asarray(a, float) - np.asarray(b, float)) ** 2))
    return float("inf") if mse == 0 else 10 * math.log10(peak ** 2 / mse)


def smooth_test_image(h=64, w=64):
    """[provided] A smooth synthetic grey-scale image in [0, 1]."""
    y, x = np.mgrid[0:h, 0:w]
    return 0.5 + 0.25 * np.sin(x / 9.0) + 0.2 * np.cos(y / 13.0) * np.sin((x + y) / 17.0)


# ------------------------------------------------------- CH09-APP / CHAL01
def shadow_matrix(r):
    """CH09-EX06/CHAL01: projection onto z = 0 along direction r (r_z != 0)."""
    rx, ry, rz = r
    return np.array([[1, 0, -rx / rz], [0, 1, -ry / rz], [0, 0, 0]], dtype=float)


def cube_vertices():
    """[provided] The 8 vertices of the unit cube as an (8, 3) array."""
    return np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], dtype=float)


def cube_edges():
    """[provided] Index pairs of the 12 cube edges."""
    V = cube_vertices()
    return [(i, j) for i in range(8) for j in range(i + 1, 8) if np.abs(V[i] - V[j]).sum() == 1]


def shadow_area(r, M=None):
    """CH09-APP02/CHAL01: area of the shadow of the (rotated) unit cube."""
    from scipy.spatial import ConvexHull

    M = np.eye(3) if M is None else np.asarray(M, float)
    P = (shadow_matrix(r) @ M @ cube_vertices().T).T[:, :2]
    return float(ConvexHull(P).volume)


def render_cube_and_shadow(r=(1.0, 2.0, 4.0), angle_deg=30.0, tilt_deg=-30.0):
    """CH09-CHAL01: (cube image points, shadow image points), each (8, 2).
    Model: R_z(angle); camera: rows (1,0,0),(0,0,1) after tilting by R_x(tilt)."""
    a, t = math.radians(angle_deg), math.radians(tilt_deg)
    M = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]])
    C = np.array([[1.0, 0, 0], [0, 0, 1.0]]) @ Rx
    V = cube_vertices().T
    # HINT: the first stage applied is the rightmost factor.
    return (C @ M @ V).T, (C @ shadow_matrix(r) @ M @ V).T


if __name__ == "__main__":
    print(circle_image_extremes([[1, 1], [0, 1]]))
    print(is_linear(box_a, 3), is_linear(box_b, 3), is_linear(box_c, 3))
    img = smooth_test_image()
    for k in (16, 8, 4, 2, 1):
        print(k, round(psnr(img, compress(img, k)), 2))
    print(shadow_area((1, 2, 4)))
