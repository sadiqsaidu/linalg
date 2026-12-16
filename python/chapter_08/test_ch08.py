"""Tests for Chapter 8 (CH08-PY01..PY03, CH08-CHAL01).
Unimplemented functions are skipped; LA_IMPL=solutions tests the reference."""
import importlib.util
import os
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load():
    sol = os.environ.get("LA_IMPL") == "solutions"
    path = (ROOT / "solutions" / "python" / HERE.name / "ch08_solutions.py") if sol else HERE / "ch08_exercises.py"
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


A3 = [[1, 2, 0, 1], [2, 4, 1, 4], [3, 6, 2, 7]]


# ------------------------------------------------------------------ PY01
def test_py01_examples():
    mats = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 2, 1, 0], [2, 4, 0, 2], [3, 6, 1, 2]],
            [[1, 1], [1, -1], [2, 0], [0, 2]], [[2, 4, 6], [1, 2, 3], [-1, -2, -3]]]
    assert [call("rank", A) for A in mats] == [2, 2, 2, 1]
    _, piv = call("rref", [[1, 1, 1, 1, 1, 1], [1, 1, 1, 0, 1, 0], [1, 1, -1, 0, -1, 2], [1, 1, 1, 0, 1, 2]])
    assert piv == [0, 2, 3, 5]


def test_py01_random():
    rng = np.random.default_rng(17)
    for _ in range(40):
        m, n = rng.integers(1, 7), rng.integers(1, 7)
        k = rng.integers(0, min(m, n) + 1)
        A = rng.integers(-3, 4, size=(m, k)) @ rng.integers(-3, 4, size=(k, n))
        r = call("rank", A.tolist())
        assert r == np.linalg.matrix_rank(A)
        assert r == call("rank", A.T.tolist())
        P = rng.normal(size=(m, m)) + 3 * np.eye(m)
        assert call("rank", (P @ A).tolist()) == r


# ------------------------------------------------------------------ PY02
def test_py02_bases():
    A = np.array(A3, float)
    N = call("null_space_basis", A3)
    C = call("column_space_basis", A3)
    Rw = call("row_space_basis", A3)
    L = call("left_null_space_basis", A3)
    assert len(N) == 2 and len(C) == 2 and len(Rw) == 2 and len(L) == 1
    for v in N:
        assert np.allclose(A @ v, 0)
    assert np.allclose(np.array(L[0]) @ A, 0)
    assert np.allclose(C, [[1, 2, 3], [0, 1, 2]])
    for r in Rw:
        for v in N:
            assert abs(np.dot(r, v)) < 1e-10


def test_py02_random_dimensions():
    rng = np.random.default_rng(170)
    for _ in range(20):
        m, n = rng.integers(2, 6), rng.integers(2, 6)
        A = rng.integers(-2, 3, size=(m, 2)) @ rng.integers(-2, 3, size=(2, n))
        r = np.linalg.matrix_rank(A)
        N = call("null_space_basis", A.tolist())
        C = call("column_space_basis", A.tolist())
        assert len(N) + r == n and len(C) == r
        if C:
            Cm = np.array(C, float).T
            coef, *_ = np.linalg.lstsq(Cm, A, rcond=None)
            assert np.allclose(Cm @ coef, A)


# ------------------------------------------------------------------ PY03
def test_py03_numerical_rank():
    table, svals = call("numerical_rank_table")
    assert table[(0.0, 1e-9)] == 3
    assert table[(1e-2, 1e-9)] == 15
    A0 = M.low_rank_matrix()
    assert svals[1e-2][3] <= 10 * 1e-2 * np.linalg.norm(A0, 2)


# ---------------------------------------------------------------- CHAL01
def test_chal01_incidence():
    G = call("incidence_matrix", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)])
    assert np.linalg.matrix_rank(np.array(G)) == 3
    assert np.allclose(np.array(G) @ [1, 1, 0, 0, -1], 0) and np.allclose(np.array(G) @ [0, 0, 1, 1, 1], 0)


def test_chal01_sfs_rank3():
    B, r, s, sv = call("simulate_sfs")
    assert B.shape == (7, 11)
    assert sv[2] > 1e-3 and sv[3] < 1e-9 * sv[0]
    R = (r[1:] - r[0]).T; S = (s[1:] - s[0]).T
    assert np.allclose(B, R.T @ S)


def test_chal01_planar_microphones():
    rng = np.random.default_rng(3)
    r = rng.uniform(size=(6, 3)); r[:, 2] = 1.0
    s = rng.uniform(size=(9, 3))
    B = call("compaction_matrix", r, s)
    assert np.linalg.matrix_rank(B, tol=1e-9) == 2
