"""Tests for Chapter 4 (CH04-PY01..PY03, CH04-CHAL01).
Unimplemented functions are skipped; LA_IMPL=solutions tests the reference."""
import importlib.util
import math
import os
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load():
    sol = os.environ.get("LA_IMPL") == "solutions"
    path = (ROOT / "solutions" / "python" / HERE.name / "ch04_solutions.py") if sol else HERE / "ch04_exercises.py"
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
def test_py01_cross_values_and_numpy():
    assert call("cross", [1, 2, 3], [4, 5, 6]) == [-3, 6, -3]
    rng = np.random.default_rng(8)
    for _ in range(100):
        u, v, w = (rng.normal(size=3) for _ in range(3))
        c = np.array(call("cross", list(u), list(v)))
        assert np.allclose(c, np.cross(u, v))
        assert np.allclose(call("cross", list(v), list(u)), -c)
        assert abs(c @ u) < 1e-10
        assert math.isclose(c @ c + (u @ v) ** 2, (u @ u) * (v @ v), rel_tol=1e-10)
        assert math.isclose(call("triple", list(u), list(v), list(w)), np.linalg.det(np.column_stack([u, v, w])), rel_tol=1e-9, abs_tol=1e-12)


def test_py01_skew():
    rng = np.random.default_rng(9)
    u, v = rng.normal(size=3), rng.normal(size=3)
    S = np.array(call("skew", list(u)))
    assert np.allclose(S, -S.T)
    assert np.allclose(call("matvec", S.tolist(), list(v)), np.cross(u, v))
    assert np.allclose(S @ S, np.outer(u, u) - (u @ u) * np.eye(3))


# ------------------------------------------------------------------ PY02
def test_py02_cube():
    V, F = M.unit_cube_mesh()
    assert math.isclose(call("mesh_area", V, F), 6.0)
    assert math.isclose(call("signed_volume", V, F), 1.0)
    assert call("is_consistently_oriented", F) is True
    F2 = [F[2][::-1]] + F[:2] + F[3:]
    assert call("is_consistently_oriented", F2) is False
    assert math.isclose(call("signed_volume", V, F2), 2 / 3)


def test_py02_translation_and_tetrahedron():
    V, F = M.unit_cube_mesh()
    Vs = [[x + 5, y - 3, z + 2] for x, y, z in V]
    assert math.isclose(call("signed_volume", Vs, F), 1.0)
    T = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]
    # outward orientation for this regular tetrahedron
    TF = [(0, 2, 1), (0, 1, 3), (0, 3, 2), (1, 2, 3)]
    assert math.isclose(abs(call("signed_volume", T, TF)), 1 / 3)
    assert call("is_consistently_oriented", TF)


# ------------------------------------------------------------------ PY03
def test_py03_square_with_interior():
    pts = [(0, 0), (2, 0), (2, 2), (0, 2), (1, 1), (0.5, 1.5), (1, 0)]
    hull = call("convex_hull", pts)
    assert hull == [(0, 0), (2, 0), (2, 2), (0, 2)]


def test_py03_random_vs_scipy():
    from scipy.spatial import ConvexHull
    rng = np.random.default_rng(9)
    for _ in range(20):
        P = [tuple(p) for p in rng.uniform(-1, 1, size=(40, 2))]
        hull = call("convex_hull", P)
        ref = ConvexHull(np.array(P))
        assert set(hull) == {P[i] for i in ref.vertices}
        h = len(hull)
        for k in range(h):
            for r in P:
                assert call("orient2d", hull[k], hull[(k + 1) % h], r) >= -1e-12


# ---------------------------------------------------------------- CHAL01
def test_chal01_volume_centroid():
    V, F = M.unit_cube_mesh()
    vol, c = call("mesh_volume_centroid", V, F)
    assert math.isclose(vol, 1.0) and np.allclose(c, [0.5, 0.5, 0.5])
    Vs = [[x + 5, y - 3, z + 2] for x, y, z in V]
    vol, c = call("mesh_volume_centroid", Vs, F)
    assert math.isclose(vol, 1.0) and np.allclose(c, [5.5, -2.5, 2.5])
    vol, c = call("mesh_volume_centroid", *M.octahedron_mesh())
    assert math.isclose(vol, 4 / 3) and np.allclose(c, [0, 0, 0], atol=1e-12)


def test_chal01_torus_shading():
    V, F = M.torus_mesh()
    I = call("lambert_intensities", V, F, [1, 1, 1])
    assert len(I) == 576 and all(0 <= x <= 1 for x in I)
    assert sum(1 for x in I if x == 0) == 288
