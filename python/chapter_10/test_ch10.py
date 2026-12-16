"""Tests for Chapter 10 (CH10-PY01..PY04, CH10-CHAL01).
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
    path = (ROOT / "solutions" / "python" / HERE.name / "ch10_solutions.py") if sol else HERE / "ch10_exercises.py"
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


def check_pairs(A, lams, vecs):
    A = np.array(A, dtype=complex)
    for v in vecs:
        v = np.array(v, dtype=complex)
        assert np.linalg.norm(v) > 0
        Av = A @ v
        assert any(np.allclose(Av, l * v, atol=1e-8) for l in lams)


# ------------------------------------------------------------------ PY01
def test_py01_examples():
    lams, vecs = call("eig2x2", [[4, 1], [2, 3]])
    assert sorted(np.real(lams)) == pytest.approx([2, 5])
    assert len(vecs) == 2
    check_pairs([[4, 1], [2, 3]], lams, vecs)
    lams, vecs = call("eig2x2", [[1, 1], [0, 1]])
    assert np.allclose(lams, [1, 1]) and len(vecs) == 1
    lams, vecs = call("eig2x2", [[3, 0], [0, 3]])
    assert np.allclose(lams, [3, 3]) and len(vecs) == 2
    th = 0.6
    lams, vecs = call("eig2x2", [[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    assert sorted(lams, key=lambda z: complex(z).imag) == pytest.approx([complex(math.cos(th), -math.sin(th)), complex(math.cos(th), math.sin(th))])
    check_pairs([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]], lams, vecs)


def test_py01_random():
    rng = np.random.default_rng(23)
    for _ in range(200):
        A = rng.normal(size=(2, 2))
        lams, vecs = call("eig2x2", A.tolist())
        ref = np.linalg.eigvals(A)
        assert sorted(np.array(lams, complex), key=lambda z: (round(z.real, 8), z.imag)) == pytest.approx(
            sorted(ref, key=lambda z: (round(z.real, 8), z.imag)), abs=1e-9)
        check_pairs(A, lams, vecs)


# ------------------------------------------------------------------ PY02
def test_py02_pagerank():
    p = call("pagerank")
    assert np.allclose(p, [0.42920899, 0.31337719, 0.21991382, 0.0375], atol=1e-6)
    assert math.isclose(p.sum(), 1.0)


def test_py02_rate():
    A = np.diag([2.0, 1.0]) + 0.01 * np.array([[0, 1], [1, 0]])
    x, lam, diffs = call("power_iteration", A, [1.0, 1.0], 40)
    l1, l2 = sorted(np.linalg.eigvalsh(A))[::-1]
    assert math.isclose(lam, l1, rel_tol=1e-9)
    ratio = diffs[25] / diffs[24]
    assert abs(ratio - l2 / l1) < 0.01


# ------------------------------------------------------------------ PY03
@pytest.mark.parametrize("n", [3, 10])
def test_py03_modes(n):
    om, U = call("normal_modes", n, 1.0)
    k = np.arange(1, n + 1)
    assert np.allclose(om, 2 * np.sin(k * np.pi / (2 * (n + 1))))
    for j in range(n):
        ref = np.sin((np.arange(1, n + 1)) * (j + 1) * np.pi / (n + 1))
        ref /= np.linalg.norm(ref)
        assert np.allclose(np.abs(U[:, j] @ ref), 1.0)


def test_py03_simulation():
    om, U = call("normal_modes", 3, 1.0)
    x0 = U[:, 1]
    for t in (0.3, 1.7, 5.0):
        xt = call("simulate_modes", x0, np.zeros(3), 1.0, t)
        assert np.allclose(xt, math.cos(om[1] * t) * x0, atol=1e-12)
    x0, v0 = np.array([0.1, 0.3, -0.2]), np.array([0.0, 0.5, 0.1])
    E0 = M.energy(x0, v0, 1.0)
    dt = 1e-6
    for t in (0.5, 2.0):
        x = call("simulate_modes", x0, v0, 1.0, t)
        v = (call("simulate_modes", x0, v0, 1.0, t + dt) - call("simulate_modes", x0, v0, 1.0, t - dt)) / (2 * dt)
        assert math.isclose(M.energy(x, v, 1.0), E0, rel_tol=1e-6)


# ------------------------------------------------------------------ PY04
def test_py04_pca():
    P = M.sample_gaussian()
    C = call("covariance", P)
    assert np.allclose(C, np.cov(P.T, bias=True))
    mean, lams, vecs = call("pca2d", P)
    assert lams[0] >= lams[1] >= 0
    assert abs(lams[0] - 9) < 1.0 and abs(lams[1] - 1) < 0.2
    ang = math.degrees(math.atan2(vecs[0][1], vecs[0][0])) % 180
    assert abs(ang - 30) < 4
    U = np.array(vecs).T
    W = (P - mean) @ U
    Cw = W.T @ W / len(W)
    assert abs(Cw[0, 1]) < 1e-10


# ---------------------------------------------------------------- CHAL01
def test_chal01_resonance():
    om, _ = call("normal_modes", 3, 1.0)
    near = om[1] + 1e-4
    r_end = call("response_curve", [1, 0, 0], [near])[0]
    r_mid = call("response_curve", [0, 1, 0], [near])[0]
    assert r_end > 1000 and r_mid < 10
    A = np.array(M.string_matrix(3))
    x0 = call("forced_amplitude", A, [1, 0, 0], 1.4)
    assert np.allclose((-1.96 * np.eye(3) - A) @ x0, [1, 0, 0])
