"""Chapter 2 -- Vectors.

Reference solutions for CH02-PY01 (Vector class), CH02-PY02 (Sierpinski),
CH02-PY03 (coordinates in a 2D basis) and CH02-CHAL01 (particle simulator).
Pure Python: no NumPy is needed or allowed in the core functions.
"""
from __future__ import annotations

import math
import random


# ---------------------------------------------------------------- CH02-PY01
class Vector:
    """CH02-PY01: an element of R^n with componentwise operations (ILA Def. 2.9)."""

    def __init__(self, components):
        """Store the components as a tuple of floats."""
        # HINT: convert every component to float and store them in a tuple.
        self._c = tuple(float(x) for x in components)

    def __len__(self):
        """Dimension n of the vector."""
        return len(self._c)

    def __getitem__(self, i):
        """Component i (0-based)."""
        return self._c[i]

    def __repr__(self):
        """Readable representation, e.g. Vector((1.0, 2.0))."""
        return f"Vector({self._c})"

    def __add__(self, other):
        """Componentwise sum; ValueError on dimension mismatch."""
        if not isinstance(other, Vector):
            return NotImplemented
        # HINT: check that the dimensions agree, then add componentwise.
        if len(self) != len(other):
            raise ValueError("dimension mismatch")
        return Vector(a + b for a, b in zip(self._c, other._c))

    def __mul__(self, k):
        """Scalar multiple k*v; TypeError if k is a Vector."""
        # HINT: vector*vector is not defined in Chapter 2 -- raise TypeError.
        if isinstance(k, Vector):
            raise TypeError("product of two vectors is not defined here")
        return Vector(k * a for a in self._c)

    def __rmul__(self, k):
        """Allow k * v as well as v * k."""
        return self.__mul__(k)

    def __neg__(self):
        """The negative vector -v = (-1) v."""
        return self * (-1)

    def __sub__(self, other):
        """u - v = u + (-1) v (ILA Ex. 2.1)."""
        if not isinstance(other, Vector):
            return NotImplemented
        return self + (-other)

    def isclose(self, other, tol=1e-12):
        """True if same dimension and all components agree to relative tol."""
        # HINT: compare componentwise with a tolerance scaled by max(1, |a|, |b|).
        return len(self) == len(other) and all(
            abs(a - b) <= tol * max(1.0, abs(a), abs(b)) for a, b in zip(self._c, other._c))


# ---------------------------------------------------------------- CH02-PY02
def midpoint(P, Q):
    """Middle-point formula M = (P + Q)/2 for 2D points given as pairs."""
    return ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)


def sierpinski(A, B, C, depth):
    """CH02-PY02: list of the 3**depth filled triangles after `depth`
    subdivision steps, each triangle a tuple (P, Q, R) of 2D points."""
    # HINT: base case depth == 0 returns [(A, B, C)].
    if depth == 0:
        return [(A, B, C)]
    # HINT: recurse on the three corner triangles built from the edge midpoints.
    AB, BC, CA = midpoint(A, B), midpoint(B, C), midpoint(C, A)
    return (sierpinski(A, AB, CA, depth - 1)
            + sierpinski(AB, B, BC, depth - 1)
            + sierpinski(CA, BC, C, depth - 1))


def triangle_area(P, Q, R):
    """[provided] Area of a 2D triangle (formula derived in Chapters 3/4)."""
    return abs((Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0])) / 2


def chaos_game(A, B, C, n, seed=0):
    """CH02-PY02: start at A and n times move halfway towards a uniformly
    random vertex; return the list of the n visited points."""
    rng = random.Random(seed)
    X, pts = A, []
    for _ in range(n):
        # HINT: X <- midpoint(X, random vertex).
        X = midpoint(X, rng.choice((A, B, C)))
        pts.append(X)
    return pts


# ---------------------------------------------------------------- CH02-PY03
def coords_2d(e1, e2, v):
    """CH02-PY03: coordinates (x, y) with x*e1 + y*e2 = v, from a formula
    derived by hand.  Raise ValueError if e1 and e2 are (nearly) parallel."""
    # HINT: eliminate y (or x) by hand; the common denominator is D = e1x*e2y - e1y*e2x.
    D = e1[0] * e2[1] - e1[1] * e2[0]
    # HINT: use a scale-invariant parallelism test |D| <= 1e-12*|e1|*|e2|.
    if abs(D) <= 1e-12 * math.hypot(*e1) * math.hypot(*e2):
        raise ValueError("basis vectors are parallel")
    return ((v[0] * e2[1] - v[1] * e2[0]) / D, (e1[0] * v[1] - e1[1] * v[0]) / D)


def amplification(eps, delta=1e-6):
    """CH02-PY03: |change in coordinates| / |change in v| for the basis
    e1=(1,0), e2=(1,eps) and the perturbation (0, delta) of v=(0,1)."""
    e1, e2 = (1.0, 0.0), (1.0, eps)
    # HINT: compute coordinates of v and of the perturbed v, and compare.
    x0, y0 = coords_2d(e1, e2, (0.0, 1.0))
    x1, y1 = coords_2d(e1, e2, (0.0, 1.0 + delta))
    return math.hypot(x1 - x0, y1 - y0) / delta


# --------------------------------------------------------------- CH02-CHAL01
def simulate(P0, v0, W, H, dt, steps, speedup_every=None):
    """CH02-CHAL01: positions of a ball in the box [0,W]x[0,H] with wall
    reflections; optional 50% speed-up every `speedup_every` steps."""
    (x, y), (vx, vy) = P0, v0
    traj = [(x, y)]
    for k in range(1, steps + 1):
        # HINT: Euler step P <- P + dt*v, then reflect position and velocity component at walls.
        x, y = x + dt * vx, y + dt * vy
        if x < 0:
            x, vx = -x, -vx
        elif x > W:
            x, vx = 2 * W - x, -vx
        if y < 0:
            y, vy = -y, -vy
        elif y > H:
            y, vy = 2 * H - y, -vy
        if speedup_every and k % speedup_every == 0:
            vx, vy = 1.5 * vx, 1.5 * vy
        traj.append((x, y))
    return traj


def final_velocity(P0, v0, W, H, dt, steps):
    """CH02-CHAL01: the velocity after `steps` steps (same rules, no speed-up)."""
    (x, y), (vx, vy) = P0, v0
    for _ in range(steps):
        x, y = x + dt * vx, y + dt * vy
        if x < 0:
            x, vx = -x, -vx
        elif x > W:
            x, vx = 2 * W - x, -vx
        if y < 0:
            y, vy = -y, -vy
        elif y > H:
            y, vy = 2 * H - y, -vy
    return (vx, vy)


def centre_of_mass(points, masses):
    """CH02-CHAL01(e): G = sum(m_i P_i) / sum(m_i) for points of any dimension."""
    # HINT: weighted average, component by component.
    M = sum(masses)
    return tuple(sum(m * p[k] for p, m in zip(points, masses)) / M
                 for k in range(len(points[0])))


if __name__ == "__main__":
    u, v, w = Vector((3, -4, 7)), Vector((1, 2, 5)), Vector((2, -1, 6))
    print("ILA Ex. 2.6:", u + v - 2 * w)
    print("coords:", coords_2d((2, 1), (1, 3), (4, 7)))
    for k in range(1, 6):
        print(f"amplification(1e-{k}) = {amplification(10.0**-k):.4g}")
