# Python exercises

This folder holds the student-facing code for the **D. Python and Computational Linear Algebra** exercises (`CHnn-PYkk`), and for the computational parts of the integrated challenges (`CHnn-CHAL01`).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r python/requirements.txt
```

You need Python 3.10 or later.

## Layout

```
python/
  requirements.txt
  chapter_01/
    ch01_exercises.py    <- your work goes here (signatures, docstrings, TODOs)
    test_ch01.py         <- pytest tests for the functions in ch01_exercises.py
    ch01_explore.ipynb   <- plots and experiments that use your functions
  chapter_02/ ...
  chapter_10/
```

Each function's docstring starts with the exercise identifier it belongs to, for example `CH03-PY02`.
The `# TODO:` lines are hints taken from the reference solution.
Functions marked `[provided]` are ready to use; they are plotting helpers, test data and small utilities.

## Workflow

1. Read the exercise in the workbook. It gives the mathematical objective, the inputs, the expected output, the constraints and the tests.
2. Implement the functions in `chNN_exercises.py`. "From scratch" means no `numpy.linalg` (and no `numpy.cross`, `@` or similar) unless the exercise allows it.
3. Run the tests:
   ```bash
   pytest python/chapter_03              # one chapter
   pytest python/chapter_03 -k py02      # one exercise
   pytest python                         # everything
   ```
   A function you have not implemented yet is reported as **skipped**, not failed.
4. Open the notebook (`jupyter lab python/chapter_03/ch03_explore.ipynb`) to plot and experiment.

## Conventions

- Vectors are lists or 1-D NumPy arrays, and matrices are lists of rows or 2-D arrays. Each docstring says which.
- Compare floats with a tolerance (`math.isclose`, `numpy.allclose`), never with `==`.
- Random data always uses a fixed seed (given in the exercise), so results are reproducible.
- Plots should use `ax.set_aspect("equal")` for geometry.

## Reference solutions (instructors)

Complete reference implementations live outside this folder, in `solutions/python/chapter_NN/chNN_solutions.py`. Run the same tests against them with:

```bash
LA_IMPL=solutions pytest python
```

In a notebook, set `USE_REFERENCE = True` in the first code cell.
The starter files are *generated* from the reference files with `python3 scripts/make_starters.py`, which keeps signatures and docstrings identical; do not edit the starters by hand in the repository.
