"""Chapter 1 -- Introduction: notation and trigonometry.

Reference solutions for the Python exercises CH01-PY01, CH01-PY02, CH01-PY03
and the computational part of CH01-CHAL01.  Only the ``math`` module is used
for the core algorithms; NumPy/Matplotlib appear only in the plotting helper.
"""
from __future__ import annotations

import math
from fractions import Fraction  # noqa: F401  (available for high-precision references)


# ---------------------------------------------------------------- CH01-PY01
def solve_sss(a: float, b: float, c: float) -> tuple[float, float, float]:
    """CH01-PY01: angles (alpha, beta, gamma) in radians of the triangle with
    sides a, b, c, where each angle is opposite the side with the same letter.

    Raises ValueError for non-positive sides or if the triangle inequality
    fails (degenerate triangles are rejected).
    """
    # HINT: validate the input first (positivity and the triangle inequality).
    if min(a, b, c) <= 0:
        raise ValueError("sides must be positive")
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("triangle inequality violated")

    def angle(opp: float, s1: float, s2: float) -> float:
        # HINT: law of cosines solved for the angle opposite `opp`.
        cos_val = (s1 * s1 + s2 * s2 - opp * opp) / (2 * s1 * s2)
        # Rounding can push cos_val just outside [-1, 1] for nearly degenerate
        # triangles; acos would then raise a domain error.
        # HINT: clip the cosine to [-1, 1] before calling math.acos.
        return math.acos(max(-1.0, min(1.0, cos_val)))

    return angle(a, b, c), angle(b, a, c), angle(c, a, b)


# ---------------------------------------------------------------- CH01-PY02
def my_atan2(y: float, x: float) -> float:
    """CH01-PY02: polar angle of (x, y) in (-pi, pi] using math.atan only.

    Returns 0.0 for (0, 0) by convention.  Must not call math.atan2.
    """
    # HINT: atan(y/x) is correct only in the right half-plane x > 0.
    if x > 0:
        return math.atan(y / x)
    # HINT: for x < 0 shift by +pi (y >= 0) or -pi (y < 0).
    if x < 0:
        return math.atan(y / x) + (math.pi if y >= 0 else -math.pi)
    # HINT: treat x == 0 separately.
    if y > 0:
        return math.pi / 2
    if y < 0:
        return -math.pi / 2
    return 0.0


# ---------------------------------------------------------------- CH01-PY03
def apex_angle_naive(d: float) -> float:
    """CH01-PY03: apex angle of the isosceles triangle with legs 1 and base d,
    computed as arccos(1 - d^2/2) (law of cosines).

    Your docstring should explain why this formula fails for tiny d.
    """
    # For tiny d the argument 1 - d^2/2 is rounded to a number whose distance
    # from 1 carries almost no correct digits; arccos is extremely sensitive
    # near 1, so the error is amplified (relative error ~ eps / d^2).
    # HINT: one line -- the law of cosines.
    return math.acos(1 - d * d / 2)


def apex_angle_stable(d: float) -> float:
    """CH01-PY03: the same angle computed as 2*arcsin(d/2), which avoids
    forming the difference 1 - (tiny number)."""
    # HINT: the half-angle lies in a right triangle with hypotenuse 1 and opposite side d/2.
    return 2 * math.asin(d / 2)


def relative_errors(ds: list[float]) -> list[tuple[float, float, float]]:
    """CH01-PY03: for each d return (d, rel_err_naive, rel_err_stable).

    The reference value is the series 2*asin(d/2) = d + d^3/24 + 3 d^5/640 + ...,
    evaluated to sufficient accuracy for d <= 0.1 (truncation < 1e-16 relative).
    """
    out = []
    for d in ds:
        # HINT: use a truncated Taylor series of 2*asin(d/2) as an accurate reference.
        ref = d + d**3 / 24 + 3 * d**5 / 640 + 5 * d**7 / 7168 + 35 * d**9 / 294912
        en = abs(apex_angle_naive(d) - ref) / ref
        es = abs(apex_angle_stable(d) - ref) / ref
        out.append((d, en, es))
    return out


# --------------------------------------------------------------- CH01-CHAL01
def fk_2r(l1: float, l2: float, t1: float, t2: float) -> tuple[float, float]:
    """CH01-CHAL01: forward kinematics of the planar two-link arm."""
    # HINT: the elbow is at angle t1, the second link at absolute angle t1 + t2.
    return (l1 * math.cos(t1) + l2 * math.cos(t1 + t2),
            l1 * math.sin(t1) + l2 * math.sin(t1 + t2))


def ik_2r(l1: float, l2: float, x: float, y: float,
          tol: float = 1e-12) -> list[tuple[float, float]]:
    """CH01-CHAL01: all inverse-kinematics solutions (t1, t2), t2 in (-pi, pi].

    Returns [] if (x, y) is unreachable, one solution on the boundary circles,
    two in the interior.  Raises ValueError if l1 == l2 and (x, y) == (0, 0)
    (infinitely many solutions).
    """
    r2 = x * x + y * y
    # HINT: law of cosines gives cos(t2) = (r^2 - l1^2 - l2^2) / (2 l1 l2).
    c2 = (r2 - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    if c2 > 1 + tol or c2 < -1 - tol:
        return []
    if r2 < tol and abs(l1 - l2) < tol:
        raise ValueError("infinitely many solutions at the shoulder")
    c2 = max(-1.0, min(1.0, c2))
    if c2 >= 1 - tol:
        t2s = [0.0]
    elif c2 <= -1 + tol:
        t2s = [math.pi]
    else:
        t2s = [math.acos(c2), -math.acos(c2)]
    sols = []
    for t2 in t2s:
        # HINT: t1 = (polar angle of target) - (angle of the target seen from link 1's frame).
        t1 = math.atan2(y, x) - math.atan2(l2 * math.sin(t2), l1 + l2 * math.cos(t2))
        sols.append((t1, t2))
    return sols


def sample_workspace(l1: float, l2: float, t2_min: float, t2_max: float,
                     n: int = 200) -> list[tuple[float, float]]:
    """CH01-CHAL01(d): end-effector positions for an n-by-n grid of joint
    angles t1 in [-pi, pi), t2 in [t2_min, t2_max]."""
    pts = []
    for i in range(n):
        t1 = -math.pi + 2 * math.pi * i / n
        for j in range(n):
            # HINT: sample t2 uniformly in [t2_min, t2_max] and apply fk_2r.
            t2 = t2_min + (t2_max - t2_min) * j / (n - 1)
            pts.append(fk_2r(l1, l2, t1, t2))
    return pts


def plot_workspace(points, ax=None):
    """[provided] Scatter-plot workspace points with equal axis scaling."""
    import matplotlib.pyplot as plt

    if ax is None:
        _, ax = plt.subplots(figsize=(5, 5))
    xs, ys = zip(*points)
    ax.scatter(xs, ys, s=0.5)
    ax.set_aspect("equal")
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    return ax


if __name__ == "__main__":
    print("solve_sss(3,4,5) =", [round(math.degrees(t), 4) for t in solve_sss(3, 4, 5)])
    for d, en, es in relative_errors([10.0**-k for k in range(1, 10)]):
        print(f"d={d:8.0e}  naive={en:9.2e}  stable={es:9.2e}")
    print("ik_2r(0.5,0.3,0.6,0.2) =",
          [tuple(round(math.degrees(t), 2) for t in s) for s in ik_2r(0.5, 0.3, 0.6, 0.2)])
