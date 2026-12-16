#!/usr/bin/env python3
"""Generate the exploration notebooks python/chapter_NN/chNN_explore.ipynb.

Each notebook loads either the student module (default) or the reference
solutions (set USE_REFERENCE = True in the first code cell), then walks through
the plotting and experimentation parts of the chapter's Python exercises.

Run from the repository root:   python3 scripts/make_notebooks.py
Validate (executes all code cells against the reference implementations):
                                python3 scripts/make_notebooks.py --check
"""
from __future__ import annotations

import sys
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]

LOADER = '''# Set to True to run this notebook with the reference solutions (instructors).
USE_REFERENCE = False

import importlib.util, pathlib, math
import numpy as np
import matplotlib.pyplot as plt

_here = pathlib.Path.cwd()
_name = "ch{nn}_solutions.py" if USE_REFERENCE else "ch{nn}_exercises.py"
_path = (_here.parents[1] / "solutions" / "python" / _here.name / _name) if USE_REFERENCE else _here / _name
_spec = importlib.util.spec_from_file_location("chapter_module", _path)
ex = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ex)
print("loaded", _path.name)'''

INTRO = ("# Chapter {n}: {title} -- exploration notebook\n\n"
         "This notebook accompanies the Python exercises of Chapter {n} of the workbook "
         "(identifiers `CH{nn}-PY..` and `CH{nn}-CHAL01`). It is a *supplement*: the "
         "exercises themselves, and the handwritten mathematics, come first.\n\n"
         "Cells call the functions you implement in `ch{nn}_exercises.py`; until a function is "
         "implemented its cell raises `NotImplementedError`. Run `pytest` in this folder to test "
         "your implementations.")

CHAPTERS = {
    1: ("Notation and Trigonometry", [
        ("md", "## CH01-PY01 -- triangle solver\nCheck that the angles of random triangles sum to $\\pi$."),
        ("code", "a, b, c = 3, 4, 5\nangles = ex.solve_sss(a, b, c)\nprint([round(math.degrees(t), 4) for t in angles], sum(angles) - math.pi)"),
        ("md", "## CH01-PY03 -- cancellation in small angles\nPlot the relative error of both formulas on log-log axes."),
        ("code", "rows = ex.relative_errors([10.0**-k for k in range(1, 10)])\nd, en, es = zip(*rows)\nplt.loglog(d, [max(e, 1e-17) for e in en], 'o-', label='naive arccos')\nplt.loglog(d, [max(e, 1e-17) for e in es], 's-', label='stable 2 arcsin')\nplt.xlabel('d'); plt.ylabel('relative error'); plt.legend(); plt.show()"),
        ("md", "## CH01-CHAL01 -- workspace of the two-link arm with an elbow limit"),
        ("code", "pts = ex.sample_workspace(0.5, 0.3, 0.0, math.radians(150), n=120)\nex.plot_workspace(pts); plt.title('elbow in [0, 150 deg]'); plt.show()"),
    ]),
    2: ("Vectors", [
        ("md", "## CH02-PY02 -- Sierpinski triangles two ways"),
        ("code", "A, B, C = (0.0, 0.0), (1.0, 0.0), (0.5, 0.87)\nfig, axs = plt.subplots(1, 2, figsize=(10, 4))\nfor P, Q, R in ex.sierpinski(A, B, C, 5):\n    axs[0].fill([P[0], Q[0], R[0]], [P[1], Q[1], R[1]], color='tab:green')\npts = ex.chaos_game(A, B, C, 20000, seed=1)\naxs[1].scatter(*zip(*pts), s=0.2)\nfor ax in axs: ax.set_aspect('equal')\nplt.show()"),
        ("md", "## CH02-PY03 -- coordinate blow-up for nearly parallel bases\nWhat is the slope on log-log axes?"),
        ("code", "eps = np.logspace(-6, 0, 25)\namp = [ex.amplification(e) for e in eps]\nplt.loglog(eps, amp, 'o-'); plt.xlabel('epsilon'); plt.ylabel('amplification'); plt.show()"),
        ("md", "## CH02-CHAL01 -- a Breakout-style trajectory"),
        ("code", "traj = ex.simulate((1.0, 1.0), (0.7, 0.3), 4.0, 3.0, 0.05, 2000)\nplt.plot(*zip(*traj), lw=0.6); plt.gca().set_aspect('equal'); plt.show()"),
    ]),
    3: ("The Dot Product", [
        ("md", "## CH03-PY02 -- rasterising a triangle with edge functions"),
        ("code", "img = ex.rasterize((2, 3), (37, 12), (14, 33), 40, 40)\nplt.imshow(img, origin='lower', cmap='Greys'); plt.show()"),
        ("md", "## CH03-PY03 -- a minimal ray tracer (try moving the light)"),
        ("code", "spheres = [([0.0, -0.3, -4.0], 1.0), ([1.4, 0.6, -5.0], 0.6), ([0.0, -101.3, -4.0], 100.0)]\nimg = ex.render(120, 90, spheres, [3.0, 5.0, 1.0])\nplt.imshow(img, cmap='gray', vmin=0, vmax=1); plt.axis('off'); plt.show()"),
        ("md", "## CH03-PY04 -- cosine similarity of documents"),
        ("code", "vocab = ['robot', 'arm', 'joint', 'image', 'pixel', 'colour', 'matrix', 'vector']\ndocs = ['robot arm joint joint', 'image pixel colour pixel', 'matrix vector matrix']\nprint(ex.most_similar('pixel colour', docs, vocab))"),
    ]),
    4: ("The Vector Product", [
        ("md", "## CH04-PY02 -- volume of a closed mesh"),
        ("code", "V, F = ex.unit_cube_mesh()\nprint(ex.mesh_area(V, F), ex.signed_volume(V, F), ex.is_consistently_oriented(F))"),
        ("md", "## CH04-PY03 -- convex hull by gift wrapping"),
        ("code", "rng = np.random.default_rng(9)\nP = [tuple(p) for p in rng.normal(size=(60, 2))]\nH = ex.convex_hull(P)\nplt.scatter(*zip(*P), s=8); plt.plot(*zip(*(H + H[:1])), 'r-'); plt.gca().set_aspect('equal'); plt.show()"),
        ("md", "## CH04-CHAL01 -- flat Lambert shading of a torus"),
        ("code", "from mpl_toolkits.mplot3d.art3d import Poly3DCollection\nV, F = ex.torus_mesh()\nI = ex.lambert_intensities(V, F, [1, 1, 1])\nfig = plt.figure(figsize=(6, 5)); ax = fig.add_subplot(projection='3d')\npolys = [[V[i] for i in f] for f in F]\nax.add_collection3d(Poly3DCollection(polys, facecolors=plt.cm.gray(I), edgecolor='none'))\nax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5); ax.set_zlim(-1, 1); plt.show()\nprint('volume, centroid:', ex.mesh_volume_centroid(V, F))"),
    ]),
    5: ("Gaussian Elimination", [
        ("md", "## CH05-PY01/PY02 -- solving and classifying systems"),
        ("code", "print(ex.gauss_solve([[1, 1, 1], [2, -1, 3], [1, 2, -1]], [4, 14, -3]))\nprint(ex.solve_system([[1, -1, 1], [2, 1, -1], [1, 2, -2]], [1, 2, 1]))"),
        ("md", "## CH05-PY03 -- why pivoting matters"),
        ("code", "rows = ex.pivot_errors([10.0**-k for k in range(1, 18)])\ne, a, p = zip(*rows)\nplt.loglog(e, [max(x, 1e-17) for x in a], 'o-', label='no pivoting')\nplt.loglog(e, [max(x, 1e-17) for x in p], 's-', label='partial pivoting')\nplt.gca().invert_xaxis(); plt.xlabel('epsilon'); plt.ylabel('error in x1'); plt.legend(); plt.show()"),
        ("md", "## CH05-PY04 -- a circle through three points"),
        ("code", "(u, v), r = ex.circle_through((-2, 3), (-1, 1), (-1, 2))\nt = np.linspace(0, 2*np.pi, 200)\nplt.plot(u + r*np.cos(t), v + r*np.sin(t)); plt.scatter([-2, -1, -1], [3, 1, 2], c='r'); plt.gca().set_aspect('equal'); plt.show()"),
    ]),
    6: ("The Matrix", [
        ("md", "## CH06-PY03 -- order matters: rotate-then-shear vs shear-then-rotate"),
        ("code", "R, H = ex.rotation(math.pi/4), ex.shear_xy(1.0)\nhouse = ex.house()\nex.plot_shapes([house, ex.apply(ex.compose(R, H), house), ex.apply(ex.compose(H, R), house)],\n               ['original', 'rotate then shear', 'shear then rotate']); plt.show()"),
        ("md", "## CH06-PY04 -- colour matrices"),
        ("code", "img = ex.synthetic_image()\nfig, axs = plt.subplots(1, 3, figsize=(12, 3))\nfor ax, M, t in zip(axs, [None, ex.greyscale_matrix(), ex.sepia_matrix()], ['original', 'greyscale', 'sepia']):\n    ax.imshow(img if M is None else ex.apply_colour_matrix(img, M)); ax.set_title(t); ax.axis('off')\nplt.show()"),
        ("md", "## CH06-CHAL01 -- numerical drift of rotation matrices"),
        ("code", "print('drift   :', ex.drift_experiment(steps=50_000))\nprint('repaired:', ex.drift_experiment(steps=50_000, repair_every=100))"),
    ]),
    7: ("Determinants", [
        ("md", "## CH07-PY02 -- Leibniz versus elimination"),
        ("code", "rows = ex.timing_table(range(2, 9))\nn, tl, te = zip(*rows)\nplt.semilogy(n, tl, 'o-', label='Leibniz'); plt.semilogy(n, te, 's-', label='elimination'); plt.xlabel('n'); plt.ylabel('seconds'); plt.legend(); plt.show()"),
        ("md", "## CH07-PY03 -- area scaling"),
        ("code", "A = [[2, 1], [0.5, 1.5]]\nprint('area ratio:', ex.area_ratio(A, [(0, 0), (1, 0), (1, 1), (0, 1)]))\nprint('Monte Carlo ellipse area:', ex.monte_carlo_ellipse_area(A, 100_000), 'exact', math.pi * 2.5)"),
        ("md", "## CH07-CHAL01 -- manipulability map of a two-link arm"),
        ("code", "xs, ys, ws = ex.manipulability_map(0.5, 0.3, 120)\nplt.scatter(xs, ys, c=ws, s=2); plt.colorbar(label='|det J|'); plt.gca().set_aspect('equal'); plt.show()"),
    ]),
    8: ("Rank", [
        ("md", "## CH08-PY01/PY02 -- the fundamental subspaces"),
        ("code", "A = [[1, 2, 0, 1], [2, 4, 1, 4], [3, 6, 2, 7]]\nprint('rank', ex.rank(A))\nprint('null space', ex.null_space_basis(A))\nprint('column space', ex.column_space_basis(A))\nprint('left null space', ex.left_null_space_basis(A))"),
        ("md", "## CH08-PY03 -- numerical rank and singular values"),
        ("code", "table, sv = ex.numerical_rank_table()\nfor s, vals in sv.items():\n    plt.semilogy(vals, 'o-', label=f'sigma={s:g}')\nplt.legend(); plt.xlabel('index'); plt.ylabel('singular value'); plt.show()"),
        ("md", "## CH08-CHAL01 -- structure from sound: singular values of the compaction matrix"),
        ("code", "for sigma in (0.0, 0.01, 0.05, 0.2):\n    plt.semilogy(ex.simulate_sfs(sigma=sigma)[3], 'o-', label=f'noise {sigma} m')\nplt.legend(); plt.show()"),
    ]),
    9: ("Linear Mappings", [
        ("md", "## CH09-PY01 -- watching a map act on a grid and the unit circle"),
        ("code", "fig, axs = plt.subplots(1, 3, figsize=(12, 4))\nfor ax, A in zip(axs, [[[1, 1], [0, 1]], [[2, 0], [0, 0.5]], [[0.8, -0.6], [0.6, 0.8]]]):\n    ex.plot_map(A, ax); ax.set_title(str(A))\nplt.show()"),
        ("md", "## CH09-PY03 -- the block-transform codec"),
        ("code", "img = ex.smooth_test_image()\nfig, axs = plt.subplots(1, 4, figsize=(12, 3))\nfor ax, k in zip(axs, (16, 4, 2, 1)):\n    rec = ex.compress(img, k); ax.imshow(rec, cmap='gray', vmin=0, vmax=1)\n    ax.set_title(f'keep={k}, PSNR={ex.psnr(img, rec):.1f}'); ax.axis('off')\nplt.show()"),
        ("md", "## CH09-CHAL01 -- cube and shadow through the pipeline"),
        ("code", "cube, shadow = ex.render_cube_and_shadow()\nfor i, j in ex.cube_edges():\n    plt.plot(*zip(shadow[i], shadow[j]), color='0.6')\n    plt.plot(*zip(cube[i], cube[j]), color='tab:blue')\nplt.gca().set_aspect('equal'); plt.show()"),
    ]),
    10: ("Eigenvalues and Eigenvectors", [
        ("md", "## CH10-PY02 -- PageRank by power iteration"),
        ("code", "print(ex.pagerank())\nx, lam, diffs = ex.power_iteration(np.diag([2.0, 1.0]) + 0.01, [1.0, 1.0], 40)\nplt.semilogy(diffs); plt.xlabel('iteration'); plt.ylabel('change'); plt.show()"),
        ("md", "## CH10-PY03 -- normal modes of a beaded string"),
        ("code", "om, U = ex.normal_modes(10, 1.0)\nfor k in range(3):\n    plt.plot(range(12), np.r_[0, U[:, k], 0], 'o-', label=f'mode {k+1}, omega={om[k]:.3f}')\nplt.legend(); plt.show()"),
        ("md", "## CH10-PY04 -- PCA of 2D data"),
        ("code", "P = ex.sample_gaussian()\nm, lams, vecs = ex.pca2d(P)\nplt.scatter(P[:, 0], P[:, 1], s=4, alpha=0.4)\nfor l, v in zip(lams, vecs):\n    plt.arrow(m[0], m[1], *(np.sqrt(l) * np.asarray(v)), width=0.05, color='r')\nplt.gca().set_aspect('equal'); plt.show()"),
        ("md", "## CH10-CHAL01 -- resonance curves of the three-bead string"),
        ("code", "w = np.linspace(0.05, 2.5, 2000)\nfor u0 in ([1, 0, 0], [0, 1, 0]):\n    plt.semilogy(w, ex.response_curve(u0, w), label=f'u0={u0}')\nplt.legend(); plt.xlabel('omega'); plt.ylabel('|x0|'); plt.show()"),
    ]),
}


def build(n: int, title: str, cells) -> nbf.NotebookNode:
    nn = f"{n:02d}"
    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nb.cells.append(nbf.v4.new_markdown_cell(INTRO.format(n=n, nn=nn, title=title)))
    nb.cells.append(nbf.v4.new_code_cell(LOADER.format(nn=nn)))
    for kind, src in cells:
        nb.cells.append(nbf.v4.new_markdown_cell(src) if kind == "md" else nbf.v4.new_code_cell(src))
    return nb


def check() -> int:
    """Execute every notebook's code cells against the reference solutions."""
    import os

    import matplotlib
    matplotlib.use("Agg")
    failures = 0
    for n in CHAPTERS:
        nn = f"{n:02d}"
        folder = ROOT / "python" / f"chapter_{nn}"
        nb = nbf.read(folder / f"ch{nn}_explore.ipynb", as_version=4)
        code = "\n\n".join(c.source for c in nb.cells if c.cell_type == "code")
        code = code.replace("USE_REFERENCE = False", "USE_REFERENCE = True").replace("plt.show()", "plt.close('all')")
        cwd = os.getcwd()
        try:
            os.chdir(folder)
            exec(compile(code, f"ch{nn}_explore", "exec"), {"__name__": "__nbcheck__"})
            print(f"chapter {nn}: notebook OK")
        except Exception as exc:  # noqa: BLE001
            failures += 1
            print(f"chapter {nn}: notebook FAILED: {exc!r}")
        finally:
            os.chdir(cwd)
    return failures


def main() -> int:
    if "--check" in sys.argv:
        return 1 if check() else 0
    for n, (title, cells) in CHAPTERS.items():
        nn = f"{n:02d}"
        path = ROOT / "python" / f"chapter_{nn}" / f"ch{nn}_explore.ipynb"
        nbf.write(build(n, title, cells), path)
        print("wrote", path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
