"""Tests for Chapter 9 (CH09-PY01..PY03, CH09-APP02, CH09-CHAL01).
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
    path = (ROOT / "solutions" / "python" / HERE.name / "ch09_solutions.py") if sol else HERE / "ch09_exercises.py"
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
def test_py01_extremes():
    c, s = math.cos(0.7), math.sin(0.7)
    assert np.allclose(call("circle_image_extremes", [[c, -s], [s, c]]), (1, 1), atol=1e-4)
    assert np.allclose(call("circle_image_extremes", [[3, 0], [0, 0.5]]), (3, 0.5), atol=1e-4)
    phi = (1 + math.sqrt(5)) / 2
    assert np.allclose(call("circle_image_extremes", [[1, 1], [0, 1]]), (phi, phi - 1), atol=1e-4)
    rng = np.random.default_rng(20)
    for _ in range(10):
        A = rng.normal(size=(2, 2))
        mx, mn = call("circle_image_extremes", A.tolist())
        assert math.isclose(mx * mn, abs(np.linalg.det(A)), rel_tol=1e-3)


def test_py01_transform_points():
    assert call("transform_points", [[0, -1], [1, 0]], [(1, 0), (0, 2)]) == [(0, 1), (-2, 0)]


# ------------------------------------------------------------------ PY02
def test_py02_black_boxes():
    assert call("is_linear", M.box_a, 3) is True
    assert call("is_linear", M.box_b, 3) is False
    assert call("is_linear", M.box_c, 3) is True
    A = np.array(call("matrix_of", M.box_a, 3))
    rng = np.random.default_rng(21)
    for _ in range(20):
        x = rng.normal(size=3)
        assert np.allclose(A @ x, M.box_a(list(x)))
    assert np.allclose(call("matrix_of", M.box_c, 3), [[0, -3, 2], [3, 0, -1], [-2, 1, 0]])


def test_py02_translation_not_linear():
    assert call("is_linear", lambda v: [v[0] + 1, v[1]], 2) is False


# ------------------------------------------------------------------ PY03
def test_py03_codec():
    H = M.H4
    assert np.allclose(H @ H.T, np.eye(4))
    img = M.smooth_test_image()
    assert call("psnr", img, call("compress", img, 16)) > 100
    vals = [call("psnr", img, call("compress", img, k)) for k in (16, 8, 4, 2, 1)]
    assert vals == sorted(vals, reverse=True)
    X = np.random.default_rng(22).normal(size=(4, 4))
    Y = call("block_transform", X)
    assert np.allclose(Y.flatten(order="F"), np.kron(H, H) @ X.flatten(order="F"))
    assert np.allclose(call("inverse_block_transform", Y), X)


# --------------------------------------------------------- APP02 / CHAL01
def test_app02_shadow_area_formula():
    for r in [(1, 2, 4), (-3, 1, 2), (0.5, -0.5, 1)]:
        assert math.isclose(call("shadow_area", r), sum(abs(x) for x in r) / abs(r[2]), rel_tol=1e-9)


def test_chal01_pipeline():
    a = math.radians(30)
    Mz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    r = np.array([1.0, 2.0, 4.0])
    assert math.isclose(call("shadow_area", r, Mz), np.abs(Mz.T @ r).sum() / 4, rel_tol=1e-9)
    S = call("shadow_matrix", r)
    assert np.allclose(S @ S, S) and np.linalg.matrix_rank(S) == 2
    cube, shadow = call("render_cube_and_shadow")
    assert cube.shape == (8, 2) and shadow.shape == (8, 2)
    assert np.linalg.matrix_rank(shadow - shadow[0]) == 2
