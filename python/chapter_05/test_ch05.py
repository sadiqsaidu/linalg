"""Tests for Chapter 5 (CH05-PY01..PY04, CH05-CHAL01).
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
    path = (ROOT / "solutions" / "python" / HERE.name / "ch05_solutions.py") if sol else HERE / "ch05_exercises.py"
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


def check_solutions(A, b, xp, basis, rng):
    A = np.array(A, float)
    for _ in range(5):
        t = rng.normal(size=len(basis))
        x = np.array(xp) + sum(ti * np.array(v) for ti, v in zip(t, basis))
        assert np.allclose(A @ x, b, atol=1e-8)


# ------------------------------------------------------------------ PY01
def test_py01_examples():
    assert np.allclose(call("gauss_solve", [[1, 1, 1], [2, -1, 3], [1, 2, -1]], [4, 14, -3]), [2, -1, 3])
    animals = call("gauss_solve", [[5, 4, 3, 2], [4, 2, 6, 3], [3, 1, 7, 5], [2, 3, 5, 1]], [1496, 1175, 958, 861])
    assert np.allclose(animals, [177, 121, 23, 29])


def test_py01_random_and_inputs_untouched():
    rng = np.random.default_rng(10)
    for _ in range(20):
        A = rng.normal(size=(10, 10)); b = rng.normal(size=10)
        Al, bl = A.tolist(), b.tolist()
        x = call("gauss_solve", Al, bl)
        assert np.allclose(x, np.linalg.solve(A, b), atol=1e-9)
        assert Al == A.tolist() and bl == b.tolist()


def test_py01_singular():
    try:
        M.gauss_solve([[1, 2], [2, 4]], [1, 2])
    except NotImplementedError:
        pytest.skip("gauss_solve not implemented yet")
    except ValueError:
        return
    pytest.fail("expected ValueError for a singular matrix")


# ------------------------------------------------------------------ PY02
def test_py02_ex02():
    st, xp, basis = call("solve_system", [[1, 2], [2, 4]], [3, 7])
    assert st == "none"
    st, xp, basis = call("solve_system", [[1, -1, 1], [2, 1, -1], [1, 2, -2]], [1, 2, 1])
    assert st == "infinite" and len(basis) == 1
    check_solutions([[1, -1, 1], [2, 1, -1], [1, 2, -2]], [1, 2, 1], xp, basis, np.random.default_rng(0))
    st, xp, basis = call("solve_system", [[1, 1], [1, -1], [2, 1]], [2, 0, 3])
    assert st == "unique" and np.allclose(xp, [1, 1])


def test_py02_ex04_and_ila_5_5():
    A = [[1, 2, -1, 1], [2, 4, -1, 3], [3, 6, -2, 4]]
    st, xp, basis = call("solve_system", A, [0, 0, 0])
    assert st == "infinite" and len(basis) == 2
    check_solutions(A, [0, 0, 0], xp, basis, np.random.default_rng(1))
    A = [[1, 1, 2, 3], [2, 2, 4, 7], [3, 3, 6, 10]]
    st, xp, basis = call("solve_system", A, [1, 1, 2])
    assert st == "infinite" and len(basis) == 2 and np.allclose(xp, [4, 0, 0, -1])


def test_py02_random_consistent():
    rng = np.random.default_rng(11)
    for _ in range(20):
        m, n = rng.integers(2, 6), rng.integers(2, 6)
        A = rng.integers(-3, 4, size=(m, n)).astype(float)
        b = A @ rng.normal(size=n)
        st, xp, basis = call("solve_system", A.tolist(), b.tolist())
        assert st in ("unique", "infinite")
        check_solutions(A, b, xp, basis, rng)


# ------------------------------------------------------------------ PY03
def test_py03_pivoting():
    rows = call("pivot_errors", [1e-17])
    eps, err_np, err_p = rows[0]
    assert err_np > 0.5 and err_p < 1e-12


# ------------------------------------------------------------------ PY04
def test_py04_circle():
    (u, v), r = call("circle_through", (-2, 3), (-1, 1), (-1, 2))
    assert math.isclose(u, -2.5) and math.isclose(v, 1.5) and math.isclose(r, math.sqrt(2.5))
    try:
        M.circle_through((0, 0), (1, 1), (2, 2))
    except NotImplementedError:
        pytest.skip("circle_through not implemented yet")
    except ValueError:
        return
    pytest.fail("collinear points should raise ValueError")


def test_py04_colour():
    rgb = call("ycbcr_to_rgb", [180, 80, 150])
    assert np.allclose(rgb, [210.8816, 180.7857, 94.9581], atol=1e-3)
    rng = np.random.default_rng(12)
    for _ in range(50):
        c = rng.uniform(0, 255, size=3).tolist()
        assert np.allclose(call("ycbcr_to_rgb", call("rgb_to_ycbcr", c)), c, atol=1e-9)


# ---------------------------------------------------------------- CHAL01
NODES = [(0, 0), (4, 0), (2, 2)]


def test_chal01_three_cases():
    A, b = call("truss_system", NODES, [(0, 1), (0, 2), (1, 2)],
                [(0, (1, 0)), (0, (0, 1)), (1, (0, 1))], {2: (0, -10)})
    st, x, _ = call("solve_system", A, b)
    assert st == "unique"
    assert np.allclose(x, [5, -5 * math.sqrt(2), -5 * math.sqrt(2), 0, 5, 5])
    nodes = NODES + [(2, -1)]
    A, b = call("truss_system", nodes, [(0, 1), (0, 2), (1, 2), (2, 3)],
                [(0, (1, 0)), (0, (0, 1)), (1, (0, 1)), (3, (1, 0)), (3, (0, 1))], {2: (0, -10)})
    assert call("solve_system", A, b)[0] == "infinite"
    A, b = call("truss_system", NODES, [(0, 1), (0, 2)],
                [(0, (1, 0)), (0, (0, 1)), (1, (0, 1))], {2: (0, -10)})
    assert call("solve_system", A, b)[0] == "none"
    A, b = call("truss_system", NODES, [(0, 1), (0, 2)],
                [(0, (1, 0)), (0, (0, 1)), (1, (0, 1))], {2: (-3, -3)})
    assert call("solve_system", A, b)[0] in ("unique", "infinite")
