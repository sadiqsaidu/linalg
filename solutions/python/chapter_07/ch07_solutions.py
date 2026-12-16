"""Chapter 7 -- Determinants.

Reference solutions for CH07-PY01 (Leibniz, Laplace), CH07-PY02
(elimination and timing), CH07-PY03 (area scaling) and CH07-CHAL01
(manipulability of a two-link arm).
"""
from __future__ import annotations

import itertools
import math
import random
import time


# ---------------------------------------------------------------- CH07-PY01
def inversions(p):
    """CH07-PY01: number of pairs i < j with p[i] > p[j] (ILA Sec. 7.3)."""
    n = len(p)
    return sum(1 for i in range(n) for j in range(i + 1, n) if p[i] > p[j])


def signature(p):
    """CH07-PY01: +1 for even, -1 for odd permutations."""
    return -1 if inversions(p) % 2 else 1


def compose_perm(p, q):
    """[provided] (p o q)(i) = p[q[i]] for 0-based permutation tuples."""
    return tuple(p[q[i]] for i in range(len(q)))


def det_leibniz(A):
    """CH07-PY01: determinant by the permutation (Leibniz) formula, Thm 7.3."""
    n = len(A)
    total = 0.0
    for p in itertools.permutations(range(n)):
        # HINT: term = sigma(p) * prod_j A[p[j]][j].
        term = float(signature(p))
        for j in range(n):
            term *= A[p[j]][j]
            if term == 0.0:
                break
        total += term
    return total


def det_cofactor(A):
    """CH07-PY01: recursive cofactor expansion along the row with most zeros."""
    n = len(A)
    if n == 1:
        return float(A[0][0])
    if n == 2:
        return float(A[0][0] * A[1][1] - A[0][1] * A[1][0])
    # HINT: choose the row with the most zeros, then sum (-1)^(i+j) a_ij D_ij.
    i = max(range(n), key=lambda r: sum(1 for x in A[r] if x == 0))
    total = 0.0
    for j in range(n):
        if A[i][j] == 0:
            continue
        minor = [row[:j] + row[j + 1:] for k, row in enumerate(A) if k != i]
        total += (-1) ** (i + j) * A[i][j] * det_cofactor(minor)
    return total


# ---------------------------------------------------------------- CH07-PY02
def det_elimination(A, tol=1e-14):
    """CH07-PY02: determinant = (-1)^swaps * product of pivots."""
    M = [list(map(float, r)) for r in A]
    n = len(M)
    sign = 1.0
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(M[i][k]))
        if abs(M[p][k]) <= tol:
            return 0.0
        if p != k:
            # HINT: every swap flips the sign.
            M[k], M[p] = M[p], M[k]
            sign = -sign
        for i in range(k + 1, n):
            f = M[i][k] / M[k][k]
            M[i] = [a - f * b for a, b in zip(M[i], M[k])]
    prod = sign
    for k in range(n):
        prod *= M[k][k]
    return prod


def timing_table(ns, seed=0):
    """CH07-PY02: list of (n, t_leibniz or None, t_elimination) in seconds.
    Leibniz is only timed for n <= 8."""
    rng = random.Random(seed)
    rows = []
    for n in ns:
        A = [[rng.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
        t0 = time.perf_counter()
        det_elimination(A)
        te = time.perf_counter() - t0
        tl = None
        if n <= 8:
            t0 = time.perf_counter()
            det_leibniz(A)
            tl = time.perf_counter() - t0
        rows.append((n, tl, te))
    return rows


# ---------------------------------------------------------------- CH07-PY03
def polygon_area(points):
    """CH07-PY03: signed shoelace area (positive for counter-clockwise)."""
    n = len(points)
    # HINT: sum of 2x2 determinants x_k y_{k+1} - x_{k+1} y_k, halved.
    return 0.5 * sum(points[k][0] * points[(k + 1) % n][1] - points[(k + 1) % n][0] * points[k][1]
                     for k in range(n))


def area_ratio(A, points):
    """CH07-PY03: signed area of the image polygon divided by the original area."""
    img = [(A[0][0] * x + A[0][1] * y, A[1][0] * x + A[1][1] * y) for x, y in points]
    return polygon_area(img) / polygon_area(points)


def monte_carlo_ellipse_area(A, n=200_000, seed=0):
    """CH07-PY03: Monte Carlo estimate of the area of A(unit disc)."""
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    det = det_elimination(A)
    # HINT: x is in the image iff |A^{-1} x| <= 1; sample a bounding box.
    R = math.hypot(a, c) + math.hypot(b, d)  # |A v| <= |a1| + |a2| for |v| <= 1
    rng = random.Random(seed)
    hits = 0
    for _ in range(n):
        x, y = rng.uniform(-R, R), rng.uniform(-R, R)
        u = (d * x - b * y) / det
        v = (-c * x + a * y) / det
        if u * u + v * v <= 1.0:
            hits += 1
    return hits / n * (2 * R) ** 2


# --------------------------------------------------------------- CH07-CHAL01
def jacobian_2r(l1, l2, t1, t2):
    """CH07-CHAL01: Jacobian of the planar two-link arm (list of rows)."""
    s1, c1 = math.sin(t1), math.cos(t1)
    s12, c12 = math.sin(t1 + t2), math.cos(t1 + t2)
    return [[-l1 * s1 - l2 * s12, -l2 * s12], [l1 * c1 + l2 * c12, l2 * c12]]


def manipulability(l1, l2, r):
    """CH07-CHAL01: w = |det J| as a function of the reach r only."""
    # HINT: w = 0.5 * sqrt((2 l1 l2)^2 - (r^2 - l1^2 - l2^2)^2).
    val = (2 * l1 * l2) ** 2 - (r * r - l1 * l1 - l2 * l2) ** 2
    return 0.5 * math.sqrt(max(0.0, val))


def joint_speeds_cramer(J, v):
    """CH07-CHAL01: solve the 2x2 system J q = v by Cramer's rule."""
    det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    return ((v[0] * J[1][1] - J[0][1] * v[1]) / det,
            (J[0][0] * v[1] - v[0] * J[1][0]) / det)


def manipulability_map(l1, l2, n=100):
    """CH07-CHAL01: lists (xs, ys, ws) sampling the workspace annulus."""
    xs, ys, ws = [], [], []
    for i in range(n):
        r = abs(l1 - l2) + (l1 + l2 - abs(l1 - l2)) * i / (n - 1)
        for j in range(n):
            phi = 2 * math.pi * j / n
            xs.append(r * math.cos(phi))
            ys.append(r * math.sin(phi))
            ws.append(manipulability(l1, l2, r))
    return xs, ys, ws


if __name__ == "__main__":
    print(det_leibniz([[1, 1, 1, 1], [1, 2, 3, 4], [1, 3, 6, 10], [1, 4, 10, 20]]))
    print(det_cofactor([[1, 2, 3, 3, math.pi], [4, 5, 0, 4, -912], [0, 0, 0, 0, 1],
                        [7, 8, 0, 5, -math.pi ** 2], [0, 2, 0, 0, 77]]))
    for row in timing_table(range(2, 9)):
        print(row)
    print(monte_carlo_ellipse_area([[2, 1], [0.5, 1.5]]), math.pi * 2.5)
