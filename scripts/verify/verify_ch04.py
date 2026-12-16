"""Verify numerical answers quoted in book/solutions/solutions_04.tex."""
import math
import numpy as np

c, n = np.cross, np.linalg.norm
assert (c([1, 2, 3], [4, 5, 6]) == [-3, 6, -3]).all() and (c([1, 0, 1], [0, 1, 1]) == [-1, -1, 1]).all()
assert (c([2, 0, 0], [0, 3, 0]) == [0, 0, 6]).all() and (c([1, 0, 0], [0, 0, 1]) == [0, -1, 0]).all()
A, B, C = np.array([1, 0, 0]), np.array([0, 2, 0]), np.array([0, 0, 3])
N = c(B - A, C - A); assert (N == [6, 3, 2]).all() and n(N) == 7
assert c([4, 1, 0], [1, 3, 0])[2] == 11
u, v = B - A, C - A; assert abs(0.5 * math.sqrt((u @ u) * (v @ v) - (u @ v) ** 2) - 3.5) < 1e-12
assert c([1, 1, 0], [0, 1, 1]) @ [1, 0, 1] == 2 and 2 * 3 - 1 * 1 == 5
assert (N @ A, N @ B, N @ C) == (6, 6, 6)
d = c([1, 1, 1], [1, -1, 2]); assert (d == [3, -1, -2]).all()
P0 = np.array([2, -1, 0]); assert P0 @ [1, 1, 1] == 1 and P0 @ [1, -1, 2] == 3
assert c([2, 0, 0], [1, 3, 0]) @ [1, 1, 4] == 24
assert c([1, 0, 1], [0, 1, 1]) @ [1, 1, 2] == 0
assert abs(n(c([1, 2, 3], [1, 1, 0])) / math.sqrt(2) - math.sqrt(9.5)) < 1e-12
nn = c([1, 0, 0], [0, 1, 1]); assert abs(abs(np.array([0, 1, 2]) @ nn) / n(nn) - 1 / math.sqrt(2)) < 1e-12
M = np.diag([-1, 1, 1]); x, y = np.array([1, 2, 3]), np.array([-2, 0, 5])
assert (c(x, y) == [10, -11, 4]).all() and (c(M @ x, M @ y) == -(M @ c(x, y))).all()
assert 4 * 25 - 36 == 64
assert np.allclose(c([0.25, 0, 0], [0, 80, -30]), [0, 7.5, 20])
assert np.allclose(5 * c([0.2, 0, 0], [0, 0, 0.5]), [0, -0.5, 0])
assert np.allclose(c([0, 0, 2], [0.3, 0.4, 0]), [-0.8, 0.6, 0])
f = np.array([-4, 0, -3]) / 5; r = c(f, [0, 0, 1]); r /= n(r); up = c(r, f)
assert np.allclose(r, [0, 1, 0]) and np.allclose(up, [-0.6, 0, 0.8]) and abs(c(r, up) @ (-f) - 1) < 1e-12
print("chapter 04: all numerical answers verified")
