"""Tests for Chapter 1 (CH01-PY01..PY03, CH01-CHAL01).

By default the tests exercise YOUR implementation in ch01_exercises.py.
Unimplemented functions are reported as *skipped*, not failed.
Set the environment variable LA_IMPL=solutions to test the reference code.
"""
import importlib.util
import math
import os
import random
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load():
    if os.environ.get("LA_IMPL") == "solutions":
        path = ROOT / "solutions" / "python" / HERE.name / "ch01_solutions.py"
    else:
        path = HERE / "ch01_exercises.py"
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


# ------------------------------------------------------------------ PY01
def test_py01_right_triangle():
    a, b, c = call("solve_sss", 3, 4, 5)
    assert math.isclose(c, math.pi / 2, abs_tol=1e-12)
    assert math.isclose(a, math.atan2(3, 4), abs_tol=1e-12)


def test_py01_equilateral_and_obtuse():
    for t in call("solve_sss", 1, 1, 1):
        assert math.isclose(t, math.pi / 3, abs_tol=1e-12)
    assert math.isclose(call("solve_sss", 3, 5, 7)[2], 2 * math.pi / 3, abs_tol=1e-12)


@pytest.mark.parametrize("sides", [(1, 2, 3), (0, 1, 1), (-1, 2, 2), (10, 1, 1)])
def test_py01_invalid(sides):
    try:
        M.solve_sss(*sides)
    except NotImplementedError:
        pytest.skip("solve_sss not implemented yet")
    except ValueError:
        return
    pytest.fail("expected ValueError")


def test_py01_angle_sum_random():
    rng = random.Random(0)
    for _ in range(200):
        a, b = rng.uniform(0.1, 5), rng.uniform(0.1, 5)
        c = rng.uniform(abs(a - b) + 1e-6, a + b - 1e-6)
        assert math.isclose(sum(call("solve_sss", a, b, c)), math.pi, abs_tol=1e-12)


def test_py01_nearly_degenerate_does_not_crash():
    angles = call("solve_sss", 1.0, 1.0, 2.0 - 1e-15)
    assert all(math.isfinite(t) for t in angles)


# ------------------------------------------------------------------ PY02
@pytest.mark.parametrize("pt", [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (-1, -1), (1, -1)])
def test_py02_special_points(pt):
    x, y = pt
    assert math.isclose(call("my_atan2", y, x), math.atan2(y, x), abs_tol=1e-12)


def test_py02_random_and_origin():
    rng = random.Random(1)
    for _ in range(400):
        x, y = rng.uniform(-5, 5), rng.uniform(-5, 5)
        assert math.isclose(call("my_atan2", y, x), math.atan2(y, x), abs_tol=1e-12)
    assert call("my_atan2", 0.0, 0.0) == 0.0


# ------------------------------------------------------------------ PY03
def test_py03_stable_is_accurate():
    rows = call("relative_errors", [10.0**-k for k in range(1, 10)])
    for _, _, es in rows:
        assert es < 1e-12


def test_py03_naive_collapses():
    assert call("apex_angle_naive", 1e-9) == 0.0
    assert math.isclose(call("apex_angle_naive", 0.5), call("apex_angle_stable", 0.5), rel_tol=1e-12)


# ---------------------------------------------------------------- CHAL01
def test_chal01_book_example():
    sols = call("ik_2r", 0.5, 0.3, 0.6, 0.2)
    assert len(sols) == 2
    for t1, t2 in sols:
        x, y = call("fk_2r", 0.5, 0.3, t1, t2)
        assert math.isclose(x, 0.6, abs_tol=1e-9) and math.isclose(y, 0.2, abs_tol=1e-9)


def test_chal01_random_roundtrip():
    rng = random.Random(7)
    l1, l2 = 0.5, 0.3
    for _ in range(300):
        r = rng.uniform(l1 - l2 + 1e-6, l1 + l2 - 1e-6)
        phi = rng.uniform(-math.pi, math.pi)
        x, y = r * math.cos(phi), r * math.sin(phi)
        sols = call("ik_2r", l1, l2, x, y)
        assert len(sols) == 2
        for t1, t2 in sols:
            fx, fy = call("fk_2r", l1, l2, t1, t2)
            assert math.isclose(fx, x, abs_tol=1e-9) and math.isclose(fy, y, abs_tol=1e-9)


def test_chal01_counts():
    assert call("ik_2r", 0.5, 0.3, 0.1, 0.1) == []          # too close
    assert call("ik_2r", 0.5, 0.3, 1.0, 0.0) == []          # too far
    assert len(call("ik_2r", 0.5, 0.3, 0.8, 0.0)) == 1      # outer boundary
    assert len(call("ik_2r", 0.5, 0.3, 0.0, 0.2)) == 1      # inner boundary


def test_chal01_joint_limited_workspace():
    pts = call("sample_workspace", 0.5, 0.3, 0.0, math.radians(150), n=60)
    radii = [math.hypot(x, y) for x, y in pts]
    assert math.isclose(min(radii), math.sqrt(0.34 + 0.3 * math.cos(math.radians(150))), abs_tol=1e-9)
    assert math.isclose(max(radii), 0.8, abs_tol=1e-9)
