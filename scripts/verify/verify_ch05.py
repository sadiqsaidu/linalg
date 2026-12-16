"""Verify numerical answers quoted in book/solutions/solutions_05.tex."""
import math
import numpy as np
from scipy.linalg import null_space

s = np.linalg.solve
assert np.allclose(s([[1, 1, 1], [2, -1, 3], [1, 2, -1]], [4, 14, -3]), [2, -1, 3])
# EX02(b): (1,t,t) solves
A = np.array([[1, -1, 1], [2, 1, -1], [1, 2, -2.0]])
for t in (-1, 0, 2.5):
    assert np.allclose(A @ [1, t, t], [1, 2, 1])
assert np.allclose(s([[1, 1], [1, -1]], [2, 0]), [1, 1])
# EX03: k=5,m=3 line (t, 1-2t, t)
B = np.array([[1, 1, 1], [1, 2, 3], [1, 3, 5.0]])
for t in (0, 1, -2):
    assert np.allclose(B @ [t, 1 - 2 * t, t], [1, 2, 3])
assert abs(np.linalg.det(B)) < 1e-12 and abs(np.linalg.det([[1, 1, 1], [1, 2, 3], [1, 3, 4]]) + 1) < 1e-12
# EX04
C = np.array([[1, 2, -1, 1], [2, 4, -1, 3], [3, 6, -2, 4.0]])
assert np.allclose(C @ [-2, 1, 0, 0], 0) and np.allclose(C @ [-2, 0, -1, 1], 0)
# EX05
n = np.cross([1, 2, 0], [0, 1, 1]); assert (n == [2, -1, 1]).all() and n @ [1, 0, -1] - 1 == 0
# EX06
v1, v2, v3 = np.array([1, 2, 1]), np.array([2, 1, -1]), np.array([1, -1, -2])
assert (v1 - v2 + v3 == 0).all() and (np.cross(v1, v2) == [-3, 3, -3]).all()
assert np.allclose(s(np.column_stack([[1, 1, 0], [0, 1, 1], [1, 0, 1]]), [2, 3, 1]), [2, 1, 0])
assert np.allclose(s(np.column_stack([[1, 1], [-1, 1]]), [3, 1]), [2, -1])
# CON02 S2, S4
assert np.allclose(s([[1, 1, 0], [0, 1, 1], [1, 0, 1]], [1, 1, 1]), [0.5, 0.5, 0.5])
# CON04 min-norm choice
x, y = 2.0, 1.0; t = (x + y) / 3
assert abs(t - np.linalg.lstsq(np.array([[1, 0, 1], [0, 1, 1.0]]), [x, y], rcond=None)[0][2]) < 1e-12
# PY04
w, u, v = s([[1, -4, 6], [1, -2, 2], [1, -2, 4]], [13, 2, 5]); assert np.allclose([w, u, v], [-6, -2.5, 1.5])
assert math.isclose(w + u * u + v * v, 2.5)
rgb = s([[0.299, 0.587, 0.114], [-0.169, -0.331, 0.5], [0.5, -0.419, -0.081]], [180, -48, 22])
assert np.allclose(rgb, [210.88, 180.79, 94.96], atol=0.01)
# APP01
assert abs(5 / 3000 * 1e3 - 1.667) < 1e-3 and abs((5 / 3000 + 5 / 4000) * 1e3 - 2.917) < 1e-3
I = s([[1, 1, -1], [2, 0, 4], [0, 6, 4]], [0, 10, 5]); assert np.allclose(I, [20 / 11, -5 / 22, 35 / 22])
# APP02
v = null_space(np.array([[3, 0, -1, 0], [8, 0, 0, -2], [0, 2, -2, -1.0]]))[:, 0]
assert np.allclose(v / v[0], [1, 5, 3, 4])
K = np.array([[1, 0, -1, 0, 0, 0], [1, 0, 0, -1, 0, 0], [4, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, -2], [0, 1, -1, -2, -2, 0.0]])
v = null_space(K)[:, 0]; assert np.allclose(v / v[0] * 2, [2, 16, 2, 2, 5, 8])
# APP03
a = s([[1, 0, 0, 0], [0, 1, 0, 0], [1, 2, 4, 8], [0, 1, 4, 12]], [10, 0, 70, 0]); assert np.allclose(a, [10, 0, 45, -15])
assert 10 + 45 - 15 == 40 and 90 * 1 - 45 == 45
# CHAL01
r = 1 / math.sqrt(2)
T = np.array([[1, r, 0, 1, 0, 0], [0, r, 0, 0, 1, 0], [-1, 0, -r, 0, 0, 0], [0, 0, r, 0, 0, 1], [0, -r, r, 0, 0, 0], [0, -r, -r, 0, 0, 0]])
assert np.allclose(s(T, [0, 0, 0, 0, 0, 10]), [5, -5 * math.sqrt(2), -5 * math.sqrt(2), 0, 5, 5])
print("chapter 05: all numerical answers verified")
