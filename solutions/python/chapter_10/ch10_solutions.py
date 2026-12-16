"""Chapter 10 -- Eigenvalues and eigenvectors.

Reference solutions for CH10-PY01 (2x2 eigen-solver), CH10-PY02 (power
iteration, PageRank), CH10-PY03 (normal modes), CH10-PY04 (PCA) and
CH10-CHAL01 (modal analysis and resonance).
"""
from __future__ import annotations

import cmath
import math

import numpy as np


# ---------------------------------------------------------------- CH10-PY01
def eig2x2(A, tol=1e-12):
    """CH10-PY01: eigenvalues and eigenvectors of a 2x2 matrix from the
    characteristic polynomial lambda^2 - tr(A) lambda + det(A).

    Returns (eigenvalues, eigenvectors): eigenvalues is a list of two numbers
    (complex if necessary, with repetition); eigenvectors is a list of
    vectors (one per independent eigenvector: 2, or 1 in the defective case).
    """
    (a, b), (c, d) = A
    t, det = a + d, a * d - b * c
    disc = t * t - 4 * det
    # HINT: stable quadratic formula -- larger-magnitude root first, other root from the product.
    sq = cmath.sqrt(disc) if disc < 0 else math.sqrt(disc)
    big = (t + (sq if (t.real if isinstance(t, complex) else t) >= 0 else -sq)) / 2
    if abs(big) < tol:            # both roots zero
        lams = [0.0, 0.0]
    else:
        lams = [big, det / big]
    lams = [complex(l) if isinstance(l, complex) and abs(l.imag) > tol else (l.real if isinstance(l, complex) else l)
            for l in lams]
    scale = max(1.0, abs(a), abs(b), abs(c), abs(d))
    vecs = []

    def vec_for(lam):
        # HINT: a non-zero row (p q) of (lam I - A) gives the eigenvector (q, -p).
        r1 = (lam - a, -b)
        r2 = (-c, lam - d)
        for p, q in (r1, r2):
            if abs(p) > tol * scale or abs(q) > tol * scale:
                return [[q, -p]]
        return [[1.0, 0.0], [0.0, 1.0]]  # lam I - A = 0: every vector

    if abs(lams[0] - lams[1]) <= 1e-9 * scale:
        vecs = vec_for(lams[0])
    else:
        vecs = vec_for(lams[0]) + vec_for(lams[1])
    return lams, vecs


# ---------------------------------------------------------------- CH10-PY02
def power_iteration(A, x0, iters=100):
    """CH10-PY02: (unit vector, Rayleigh-quotient eigenvalue estimate, list of
    successive differences |x_k - x_{k-1}|) after `iters` steps."""
    A = np.asarray(A, float)
    x = np.asarray(x0, float)
    x = x / np.linalg.norm(x)
    diffs = []
    for _ in range(iters):
        # HINT: y = A x, then normalise; fix the sign so consecutive iterates are comparable.
        y = A @ x
        y = y / np.linalg.norm(y)
        if y @ x < 0:
            y = -y
        diffs.append(float(np.linalg.norm(y - x)))
        x = y
    lam = float(x @ (A @ x))
    return x, lam, diffs


ILA_LINKS = np.array([[0, 1, 0.5, 1], [0.5, 0, 0.5, 0], [0.5, 0, 0, 0], [0, 0, 0, 0]])


def pagerank(links=ILA_LINKS, d=0.85, iters=200):
    """CH10-PY02: stationary vector of B = (1-d)/n * ones + d * links, by
    iterating w <- B w from the uniform distribution (ILA Ex. 10.12)."""
    links = np.asarray(links, float)
    n = links.shape[0]
    B = (1 - d) / n * np.ones((n, n)) + d * links
    w = np.ones(n) / n
    for _ in range(iters):
        w = B @ w
    return w / w.sum()


# ---------------------------------------------------------------- CH10-PY03
def string_matrix(n):
    """CH10-PY03: n x n tridiagonal matrix with -2 on the diagonal, 1 beside it."""
    return -2 * np.eye(n) + np.eye(n, k=1) + np.eye(n, k=-1)


def normal_modes(n, q=1.0):
    """CH10-PY03: (omegas ascending, modes as columns) of x'' = q^2 K x."""
    lam, U = np.linalg.eigh(string_matrix(n))
    order = np.argsort(-lam)              # least negative first = lowest frequency
    lam, U = lam[order], U[:, order]
    return q * np.sqrt(-lam), U


def simulate_modes(x0, v0, q, t):
    """CH10-PY03: x(t) by modal decoupling (no ODE solver)."""
    x0, v0 = np.asarray(x0, float), np.asarray(v0, float)
    omegas, U = normal_modes(len(x0), q)
    z0, zd0 = U.T @ x0, U.T @ v0
    # HINT: z_k(t) = z_k(0) cos(w_k t) + z_k'(0)/w_k sin(w_k t); then x = U z.
    z = z0 * np.cos(omegas * t) + zd0 / omegas * np.sin(omegas * t)
    return U @ z


def energy(x, v, q):
    """[provided] 1/2 |x'|^2 - 1/2 q^2 x^T K x (conserved for free vibration)."""
    x, v = np.asarray(x, float), np.asarray(v, float)
    return 0.5 * v @ v - 0.5 * q * q * x @ string_matrix(len(x)) @ x


# ---------------------------------------------------------------- CH10-PY04
def sample_gaussian(n=500, sigmas=(3.0, 1.0), angle_deg=30.0, seed=24):
    """[provided] n points with the given standard deviations along axes rotated by angle_deg."""
    rng = np.random.default_rng(seed)
    a = math.radians(angle_deg)
    R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    return (R @ (rng.normal(size=(2, n)) * np.array(sigmas)[:, None])).T + np.array([2.0, -1.0])


def covariance(points):
    """CH10-PY04: (1/n) sum (x_i - m)(x_i - m)^T (ILA Eq. 10.135)."""
    P = np.asarray(points, float)
    m = P.mean(axis=0)
    D = P - m
    return (D.T @ D) / len(P)


def pca2d(points):
    """CH10-PY04: (mean, eigenvalues descending, unit eigenvectors as rows)."""
    P = np.asarray(points, float)
    C = covariance(P)
    lams, vecs = eig2x2(C.tolist())
    lams = [float(np.real(l)) for l in lams]
    if len(vecs) == 1:  # only if C is a multiple of I
        vecs = [[1.0, 0.0], [0.0, 1.0]]
    vecs = [np.array(v, float) / np.linalg.norm(v) for v in vecs]
    order = np.argsort(lams)[::-1]
    return P.mean(axis=0), [lams[i] for i in order], [vecs[i] for i in order]


# --------------------------------------------------------------- CH10-CHAL01
def forced_amplitude(A, u0, omega):
    """CH10-CHAL01: x0 = (-omega^2 I - A)^{-1} u0 (ILA Eq. 10.133)."""
    A = np.asarray(A, float)
    return np.linalg.solve(-omega ** 2 * np.eye(len(A)) - A, np.asarray(u0, float))


def response_curve(u0, omegas, q=1.0):
    """CH10-CHAL01: |x0(omega)| for the three-bead string."""
    A = q * q * string_matrix(3)
    return np.array([np.linalg.norm(forced_amplitude(A, u0, w)) for w in omegas])


if __name__ == "__main__":
    print(eig2x2([[4, 1], [2, 3]]))
    print(eig2x2([[1, 1], [0, 1]]))
    print(eig2x2([[0, -1], [1, 0]]))
    print(pagerank())
    print(normal_modes(3)[0])
    m, l, v = pca2d(sample_gaussian())
    print(l, math.degrees(math.atan2(v[0][1], v[0][0])))
