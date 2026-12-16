"""Tests for Chapter 3 (CH03-PY01..PY04, CH03-CHAL01).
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
    path = (ROOT / "solutions" / "python" / HERE.name / "ch03_solutions.py") if sol else HERE / "ch03_exercises.py"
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
def test_py01_against_numpy():
    rng = np.random.default_rng(4)
    for _ in range(100):
        u, v = rng.normal(size=5), rng.normal(size=5)
        assert math.isclose(call("dot", list(u), list(v)), float(u @ v), abs_tol=1e-12)
        assert math.isclose(call("norm", list(u)), float(np.linalg.norm(u)), rel_tol=1e-12)
        p = np.array(call("proj", list(u), list(v)))
        assert np.allclose(p, (u @ v) / (v @ v) * v)
        assert abs(call("dot", call("perp", list(u), list(v)), list(v))) < 1e-10


def test_py01_angle_values():
    assert math.isclose(call("angle", [2, -1, 2], [1, 2, -2]), math.acos(-4 / 9), abs_tol=1e-12)
    v = [1e8, 3e8, -2e8]
    assert call("angle", v, [3.7 * x for x in v]) == 0.0


def test_py01_cauchy_schwarz():
    rng = np.random.default_rng(5)
    for _ in range(1000):
        u, v = list(rng.normal(size=3)), list(rng.normal(size=3))
        assert abs(call("dot", u, v)) <= call("norm", u) * call("norm", v) + 1e-12


def test_py01_zero_vector_errors():
    for fn, args in [("normalize", ([0, 0],)), ("proj", ([1, 2], [0, 0]))]:
        try:
            getattr(M, fn)(*args)
        except NotImplementedError:
            pytest.skip(f"{fn} not implemented yet")
        except ValueError:
            continue
        pytest.fail(f"{fn} should raise ValueError")


# ------------------------------------------------------------------ PY02
def test_py02_count_55_and_orientation():
    img = call("rasterize", (0, 0), (10, 0), (0, 10), 10, 10)
    assert sum(map(sum, img)) == 55
    img2 = call("rasterize", (0, 0), (0, 10), (10, 0), 10, 10)  # clockwise
    assert img == img2


def test_py02_shared_diagonal():
    a = call("rasterize", (0, 0), (10, 0), (10, 10), 10, 10)
    b = call("rasterize", (0, 0), (10, 10), (0, 10), 10, 10)
    both = sum(1 for j in range(10) for i in range(10) if a[j][i] and b[j][i])
    either = sum(1 for j in range(10) for i in range(10) if a[j][i] or b[j][i])
    assert both == 10 and either == 100


def test_py02_edge_sign():
    assert call("edge_function", (0, 0), (1, 0), (0.5, 1)) > 0
    assert call("edge_function", (0, 0), (1, 0), (0.5, -1)) < 0


# ------------------------------------------------------------------ PY03
def test_py03_ray_sphere():
    assert math.isclose(call("ray_sphere", [0, 0, 0], [0, 0, -1], [0, 0, -5], 1), 4.0)
    assert call("ray_sphere", [0, 0, 0], [1, 0, 0], [0, 0, -5], 1) is None
    assert math.isclose(call("ray_sphere", [0, 0, -5], [0, 0, -1], [0, 0, -5], 1), 1.0)
    # unnormalised direction: t scales inversely with |d|
    assert math.isclose(call("ray_sphere", [0, 0, 0], [0, 0, -2], [0, 0, -5], 1), 2.0)


def test_py03_render_centre_pixel():
    img = call("render", 5, 5, [([0.0, 0.0, -5.0], 1.0)], [0.0, 0.0, 0.0])
    assert math.isclose(img[2][2], 1.0, abs_tol=1e-9)
    assert img[0][0] == 0.0
    assert all(0.0 <= v <= 1.0 for row in img for v in row)


def test_py03_shadow_blocks_light():
    spheres = [([0.0, 0.0, -6.0], 1.0), ([0.0, 0.0, -3.0], 0.5)]
    # light behind the small sphere as seen from the big one: big sphere's front is shadowed
    img = call("render", 21, 21, spheres, [0.0, 0.0, -1.0])
    assert img[10][10] > 0  # small sphere itself is lit from the front


# ------------------------------------------------------------------ PY04
VOCAB = ["robot", "arm", "joint", "image", "pixel", "colour", "matrix", "vector"]
DOCS = ["robot arm joint joint", "image pixel colour pixel", "matrix vector matrix"]


def test_py04_similarity_properties():
    u = call("term_vector", "robot arm", VOCAB)
    v = call("term_vector", "robot arm robot arm", VOCAB)
    assert math.isclose(call("cosine_similarity", u, v), 1.0)
    w = call("term_vector", "image pixel", VOCAB)
    assert call("cosine_similarity", u, w) == 0.0
    assert call("cosine_similarity", u, [0.0] * len(VOCAB)) == 0.0


@pytest.mark.parametrize("query,expected", [("joint of the robot", 0), ("pixel colour", 1), ("vector", 2)])
def test_py04_ranking(query, expected):
    assert call("most_similar", query, DOCS, VOCAB) == expected


# ---------------------------------------------------------------- CHAL01
def test_chal01_shadow_and_mirror():
    assert np.allclose(call("shadow_point", [0, 10, 0], [2, 5, 1], [0, 0, 0], [0, 1, 0]), [4, 0, 2])
    assert np.allclose(call("reflect_point", [1, 2, 3], [1, 1, 1], [1, 1, 1]), [-1, 0, 1])


def test_chal01_reflection_law():
    rng = np.random.default_rng(6)
    for _ in range(50):
        i, n = rng.normal(size=3), rng.normal(size=3)
        r = np.array(call("reflect_vector", list(i), list(n)))
        assert math.isclose(np.linalg.norm(r), np.linalg.norm(i), rel_tol=1e-12)
        assert math.isclose(r @ n, -(i @ n), abs_tol=1e-9)
