"""Tests for Chapter 2 (CH02-PY01..PY03, CH02-CHAL01).

Unimplemented functions are reported as skipped.  LA_IMPL=solutions tests the
reference implementation instead of ch02_exercises.py.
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
    name = "ch02_solutions.py" if os.environ.get("LA_IMPL") == "solutions" else "ch02_exercises.py"
    base = ROOT / "solutions" / "python" / HERE.name if name.endswith("solutions.py") else HERE
    spec = importlib.util.spec_from_file_location(f"impl_{HERE.name}", base / name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load()


def call(name, *args, **kwargs):
    try:
        return getattr(M, name)(*args, **kwargs)
    except NotImplementedError:
        pytest.skip(f"{name} not implemented yet")


def V(xs):
    return call("Vector", xs)


# ------------------------------------------------------------------ PY01
def test_py01_ila_example_2_6():
    try:
        u, v, w = M.Vector((3, -4, 7)), M.Vector((1, 2, 5)), M.Vector((2, -1, 6))
        r = u + v - 2 * w
    except NotImplementedError:
        pytest.skip("Vector not implemented yet")
    assert r.isclose(M.Vector((0, 0, 0)))


def test_py01_axioms_random():
    rng = random.Random(2)
    try:
        for _ in range(100):
            u, v, w = (M.Vector(rng.uniform(-5, 5) for _ in range(4)) for _ in range(3))
            k, l = rng.uniform(-3, 3), rng.uniform(-3, 3)
            z = M.Vector((0, 0, 0, 0))
            assert (u + v).isclose(v + u)
            assert ((u + v) + w).isclose(u + (v + w), 1e-10)
            assert (v + z).isclose(v)
            assert (v + (-v)).isclose(z)
            assert (k * (l * v)).isclose((k * l) * v, 1e-10)
            assert (1 * v).isclose(v)
            assert (0 * v).isclose(z)
            assert (k * z).isclose(z)
            assert (k * (u + v)).isclose(k * u + k * v, 1e-10)
            assert ((k + l) * v).isclose(k * v + l * v, 1e-10)
    except NotImplementedError:
        pytest.skip("Vector not implemented yet")


def test_py01_errors():
    try:
        a, b = M.Vector((1, 2)), M.Vector((1, 2, 3))
        with pytest.raises(ValueError):
            a + b
        with pytest.raises(TypeError):
            a * a
        assert len(b) == 3 and b[2] == 3.0
    except NotImplementedError:
        pytest.skip("Vector not implemented yet")


# ------------------------------------------------------------------ PY02
A, B, C = (0.0, 0.0), (1.0, 0.0), (0.3, 0.8)


@pytest.mark.parametrize("depth", range(6))
def test_py02_counts_and_area(depth):
    tris = call("sierpinski", A, B, C, depth)
    assert len(tris) == 3 ** depth
    total = sum(M.triangle_area(*t) for t in tris)
    assert math.isclose(total, (0.75 ** depth) * M.triangle_area(A, B, C), rel_tol=1e-12)


def test_py02_chaos_inside():
    pts = call("chaos_game", A, B, C, 2000, seed=5)
    assert len(pts) == 2000
    # barycentric coordinates for this triangle
    for (x, y) in pts:
        lc = y / 0.8
        lb = x - 0.3 * lc
        la = 1 - lb - lc
        assert min(la, lb, lc) >= -1e-12


# ------------------------------------------------------------------ PY03
def test_py03_example():
    x, y = call("coords_2d", (2, 1), (1, 3), (4, 7))
    assert math.isclose(x, 1) and math.isclose(y, 2)


def test_py03_roundtrip_random():
    rng = random.Random(3)
    for _ in range(200):
        e1 = (rng.uniform(-3, 3), rng.uniform(-3, 3))
        e2 = (rng.uniform(-3, 3), rng.uniform(-3, 3))
        if abs(e1[0] * e2[1] - e1[1] * e2[0]) < 1e-3:
            continue
        v = (rng.uniform(-3, 3), rng.uniform(-3, 3))
        x, y = call("coords_2d", e1, e2, v)
        assert math.isclose(x * e1[0] + y * e2[0], v[0], abs_tol=1e-9)
        assert math.isclose(x * e1[1] + y * e2[1], v[1], abs_tol=1e-9)


def test_py03_parallel_raises():
    try:
        M.coords_2d((2, 1), (-4, -2), (1, 1))
    except NotImplementedError:
        pytest.skip("coords_2d not implemented yet")
    except ValueError:
        return
    pytest.fail("expected ValueError for parallel basis")


def test_py03_amplification():
    a = call("amplification", 1e-3)
    assert abs(a - math.sqrt(2) * 1e3) / (math.sqrt(2) * 1e3) < 0.01


# ---------------------------------------------------------------- CHAL01
def test_chal01_speed_components_invariant():
    traj = call("simulate", (1.0, 1.0), (0.7, 0.3), 4.0, 3.0, 0.1, 500)
    assert all(0 <= x <= 4.0 and 0 <= y <= 3.0 for x, y in traj)
    vx, vy = call("final_velocity", (1.0, 1.0), (0.7, 0.3), 4.0, 3.0, 0.1, 500)
    assert math.isclose(abs(vx), 0.7) and math.isclose(abs(vy), 0.3)


def test_chal01_corner_reverses():
    # aim exactly at the corner (2, 2) from (1, 1): after 2 steps of length 0.5 it bounces back
    vx, vy = call("final_velocity", (1.0, 1.0), (1.0, 1.0), 2.0, 2.0, 0.5, 3)
    assert (vx, vy) == (-1.0, -1.0)


def test_chal01_speedup():
    traj = call("simulate", (1.0, 1.0), (0.1, 0.0), 100.0, 3.0, 1.0, 4, speedup_every=2)
    # steps: +0.1, +0.1, then speed 0.15: +0.15, +0.15
    assert math.isclose(traj[-1][0], 1.5)


def test_chal01_centre_of_mass():
    g = call("centre_of_mass", [(0, 0), (4, 0), (0, 4)], [1, 1, 2])
    assert g == (1.0, 2.0)
