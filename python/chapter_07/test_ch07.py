"""Tests for Chapter 7 (CH07-PY01..PY03, CH07-CHAL01).
Unimplemented functions are skipped; LA_IMPL=solutions tests the reference."""
import importlib.util
import itertools
import math
import os
import random
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load():
    sol = os.environ.get("LA_IMPL") == "solutions"
    path = (ROOT / "solutions" / "python" / HERE.name / "ch07_solutions.py") if sol else HERE / "ch07_exercises.py"
    spec = importlib.util.spec_from_file_location(f"impl_{HERE.name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load()


def call(name, *args, **kwargs):
    try:
        return getattr(M, name)(*args, **kwargs)
    except NotImplementedError:
        pytest.skip(f"{name} not implemented yet")


EX02 = [([[1, 1, 1, 1], [1, 2, 3, 4], [1, 3, 6, 10], [1, 4, 10, 20]], 1),
        ([[2, 1, 0, 0], [1, 2, 1, 0], [0, 1, 2, 1], [0, 0, 1, 2]], 5),
        ([[1, 23, 2], [5, 12, 10], [4, 72, 8]], 0)]


# ------------------------------------------------------------------ PY01
@pytest.mark.parametrize("fn", ["det_leibniz", "det_cofactor"])
def test_py01_examples(fn):
    for A, d in EX02:
        assert math.isclose(call(fn, A), d, abs_tol=1e-9)
    ila78 = [[1, 2, 3, 3, math.pi], [4, 5, 0, 4, -912], [0, 0, 0, 0, 1], [7, 8, 0, 5, -math.pi ** 2], [0, 2, 0, 0, 77]]
    assert math.isclose(call(fn, ila78), 48, rel_tol=1e-9)


def test_py01_random_vs_numpy():
    rng = np.random.default_rng(15)
    for _ in range(10):
        A = rng.normal(size=(5, 5))
        assert math.isclose(call("det_leibniz", A.tolist()), np.linalg.det(A), rel_tol=1e-9, abs_tol=1e-12)
        assert math.isclose(call("det_cofactor", A.tolist()), np.linalg.det(A), rel_tol=1e-9, abs_tol=1e-12)


def test_py01_signature():
    assert call("inversions", (2, 0, 3, 1)) == 3  # [3 1 4 2] in 0-based form
    assert call("signature", (1, 2, 3, 0)) == -1
    rng = random.Random(15)
    perms = list(itertools.permutations(range(5)))
    for _ in range(100):
        p, q = rng.choice(perms), rng.choice(perms)
        assert call("signature", M.compose_perm(p, q)) == call("signature", p) * call("signature", q)


# ------------------------------------------------------------------ PY02
def test_py02_elimination():
    rng = np.random.default_rng(15)
    for n in range(1, 7):
        A = rng.normal(size=(n, n)).tolist()
        assert math.isclose(call("det_elimination", A), call("det_leibniz", A), rel_tol=1e-9, abs_tol=1e-12)
    A = rng.normal(size=(50, 50))
    assert math.isclose(call("det_elimination", A.tolist()), np.linalg.det(A), rel_tol=1e-8)
    P = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]
    assert call("det_elimination", P) == 1.0
    assert call("det_elimination", [[1, 2], [2, 4]]) == 0.0


def test_py02_timing_table_shape():
    rows = call("timing_table", range(2, 6))
    assert [r[0] for r in rows] == [2, 3, 4, 5] and all(r[1] is not None for r in rows)


# ------------------------------------------------------------------ PY03
def test_py03_area_ratio():
    rng = np.random.default_rng(16)
    for _ in range(20):
        A = rng.normal(size=(2, 2))
        ang = np.sort(rng.uniform(0, 2 * np.pi, size=7))
        poly = [(math.cos(a), math.sin(a)) for a in ang]
        assert math.isclose(call("area_ratio", A.tolist(), poly), np.linalg.det(A), rel_tol=1e-9)
    assert math.isclose(call("polygon_area", [(0, 0), (1, 0), (1, 1), (0, 1)]), 1.0)


def test_py03_monte_carlo():
    A = [[2, 1], [0.5, 1.5]]
    est = call("monte_carlo_ellipse_area", A, 200_000, 3)
    assert abs(est - math.pi * 2.5) / (math.pi * 2.5) < 0.02


# ---------------------------------------------------------------- CHAL01
def test_chal01_det_and_w():
    for t1, t2 in [(0.3, 0.7), (-1.0, 2.0), (2.0, -0.4)]:
        J = call("jacobian_2r", 0.5, 0.3, t1, t2)
        assert math.isclose(np.linalg.det(J), 0.15 * math.sin(t2), abs_tol=1e-12)
        r = math.sqrt(0.34 + 0.3 * math.cos(t2))
        assert math.isclose(call("manipulability", 0.5, 0.3, r), abs(0.15 * math.sin(t2)), abs_tol=1e-12)
    assert math.isclose(call("manipulability", 0.5, 0.3, math.sqrt(0.34)), 0.15)


def test_chal01_speeds_blow_up():
    speeds = []
    for deg in (90, 30, 5, 1):
        t2 = math.radians(deg)
        J = call("jacobian_2r", 0.5, 0.3, 0.0, t2)
        p = (0.5 + 0.3 * math.cos(t2), 0.3 * math.sin(t2))
        n = math.hypot(*p)
        q = call("joint_speeds_cramer", J, (0.1 * p[0] / n, 0.1 * p[1] / n))
        assert np.allclose(np.array(J) @ q, (0.1 * p[0] / n, 0.1 * p[1] / n))
        speeds.append(abs(q[1]))
    assert speeds == sorted(speeds) and speeds[-1] > 30
