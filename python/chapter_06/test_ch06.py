"""Tests for Chapter 6 (CH06-PY01..PY04, CH06-CHAL01).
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
    path = (ROOT / "solutions" / "python" / HERE.name / "ch06_solutions.py") if sol else HERE / "ch06_exercises.py"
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


A = [[1, 2, 0], [-1, 3, 4]]
B = [[2, 1], [0, -1], [3, 2]]


# ------------------------------------------------------------------ PY01
@pytest.mark.parametrize("fn", ["matmul_triple", "matmul_dots", "matmul_columns"])
def test_py01_products(fn):
    assert np.allclose(call(fn, A, B), [[2, -1], [10, 4]])
    assert np.allclose(call(fn, B, A), [[1, 7, 4], [1, -3, -4], [1, 12, 8]])
    rng = np.random.default_rng(13)
    X, Y = rng.normal(size=(3, 5)), rng.normal(size=(5, 2))
    assert np.allclose(call(fn, X.tolist(), Y.tolist()), X @ Y)


def test_py01_errors_and_rules():
    try:
        M.matmul_triple(A, A)
    except NotImplementedError:
        pytest.skip("matmul_triple not implemented yet")
    except ValueError:
        pass
    else:
        pytest.fail("expected ValueError")
    rng = np.random.default_rng(13)
    X, Y, Z = rng.normal(size=(3, 4)), rng.normal(size=(4, 2)), rng.normal(size=(2, 5))
    XY = call("matmul_dots", X.tolist(), Y.tolist())
    assert np.allclose(call("transpose", XY), call("matmul_dots", call("transpose", Y.tolist()), call("transpose", X.tolist())))
    assert np.allclose(call("matmul_dots", XY, Z.tolist()), call("matmul_dots", X.tolist(), call("matmul_dots", Y.tolist(), Z.tolist())))


# ------------------------------------------------------------------ PY02
def test_py02_inverse_examples():
    assert np.allclose(call("inverse", [[1, 2, 3], [0, 1, 4], [5, 6, 0]]), [[-24, 18, 5], [20, -15, -4], [-5, 4, 1]])
    assert np.allclose(call("inverse", [[5, 3, 1], [1, 0, -2], [1, 2, 5]]), [[4, -13, -6], [-7, 24, 11], [2, -7, -3]])


def test_py02_random_properties():
    rng = np.random.default_rng(14)
    for _ in range(10):
        X, Y = rng.normal(size=(6, 6)), rng.normal(size=(6, 6))
        Xi = np.array(call("inverse", X.tolist()))
        assert np.allclose(X @ Xi, np.eye(6), atol=1e-9) and np.allclose(Xi @ X, np.eye(6), atol=1e-9)
        Yi = np.array(call("inverse", Y.tolist()))
        assert np.allclose(call("inverse", (X @ Y).tolist()), Yi @ Xi, atol=1e-8)
        assert np.allclose(call("inverse", X.T.tolist()), Xi.T, atol=1e-9)


def test_py02_singular():
    try:
        M.inverse([[1, 2, 3], [2, 4, 6], [0, 1, 1]])
    except NotImplementedError:
        pytest.skip("inverse not implemented yet")
    except ValueError:
        return
    pytest.fail("expected ValueError")


# ------------------------------------------------------------------ PY03
def test_py03_compose_order():
    R, H = call("rotation", 0.7), call("shear_xy", 0.5)
    assert np.allclose(call("compose", R, H), np.array(H) @ np.array(R))
    assert np.allclose(call("compose", call("rotation", 0.3), call("rotation", 0.5)), call("rotation", 0.8))
    assert np.allclose(call("compose", call("shear_xy", 2.0), call("shear_xy", -2.0)), np.eye(2))


def test_py03_apply():
    pts = call("apply", call("scaling", 2, 3), [(0, 0), (1, 1), (-1, 2)])
    assert np.allclose(pts, [(0, 0), (2, 3), (-2, 6)])


# ------------------------------------------------------------------ PY04
def test_py04_colour():
    img = M.synthetic_image()
    g = call("apply_colour_matrix", img, call("greyscale_matrix"))
    assert g.shape == img.shape and np.allclose(g[..., 0], g[..., 1]) and np.allclose(g[..., 1], g[..., 2])
    S = call("channel_swap_matrix")
    out = img
    for _ in range(3):
        out = call("apply_colour_matrix", out, S)
    assert np.allclose(out, img)
    sep = call("apply_colour_matrix", img, call("sepia_matrix"))
    assert sep.min() >= 0 and sep.max() <= 1


def test_py04_invertibility():
    try:
        M.inverse(M.greyscale_matrix())
    except NotImplementedError:
        pytest.skip("not implemented yet")
    except ValueError:
        pass
    else:
        pytest.fail("greyscale should be singular")
    Si = np.array(call("inverse", call("sepia_matrix")))
    assert np.abs(Si).max() > 1e3


# ---------------------------------------------------------------- CHAL01
def test_chal01_order_and_orthogonality():
    zy = call("rot_z", math.pi / 2) @ call("rot_y", math.pi / 2) @ [1, 0, 0]
    yz = call("rot_y", math.pi / 2) @ call("rot_z", math.pi / 2) @ [1, 0, 0]
    assert np.allclose(zy, [0, 0, -1]) and np.allclose(yz, [0, 1, 0])
    R = call("rot_x", 0.3) @ call("rot_y", -1.1) @ call("rot_z", 2.0)
    assert np.allclose(R.T @ R, np.eye(3)) and math.isclose(np.linalg.det(R), 1.0)


def test_chal01_drift_and_repair():
    bad = call("drift_experiment", steps=20000)
    good = call("drift_experiment", steps=20000, repair_every=100)
    assert bad > 1e-5 and good < 1e-6
    Rn = call("orthonormalize", np.eye(3) + 1e-3 * np.random.default_rng(0).normal(size=(3, 3)))
    assert np.allclose(Rn.T @ Rn, np.eye(3)) and math.isclose(np.linalg.det(Rn), 1.0)
