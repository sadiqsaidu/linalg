"""Verify numerical answers quoted in book/solutions/solutions_07.tex."""
import math
import numpy as np
from itertools import permutations

d = np.linalg.det
assert round(d([[3, 1], [2, 4]])) == 10 and round(d([[1, 2], [3, 4]])) == -2
assert round(d(np.column_stack([[2, 0, 1], [1, 3, 0], [0, 1, 2]]))) == 13
assert round(d([[1, 1, 1], [4, 2, 1], [2, 5, 1]])) == 11
assert round(d([[1, 1, 1, 1], [1, 2, 3, 4], [1, 3, 6, 10], [1, 4, 10, 20]])) == 1
for n in range(1, 8):
    T = 2 * np.eye(n) + np.eye(n, k=1) + np.eye(n, k=-1); assert round(d(T)) == n + 1
assert abs(d([[1, 23, 2], [5, 12, 10], [4, 72, 8]])) < 1e-9
inv = lambda p: sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
assert inv([3, 1, 4, 2]) == 3 and inv([2, 3, 4, 1]) == 3 and inv([4, 1, 2, 3]) == 3 and inv([2, 3, 1]) == 2
A = np.array([[2, 0, 1], [1, 3, 2], [1, 1, 2]]); assert round(d(A)) == 6
adj = np.array([[4, 1, -3], [0, 3, -3], [-2, -2, 6]]); assert np.allclose(A @ adj, 6 * np.eye(3))
assert np.allclose(np.linalg.solve([[3, 2], [1, -1]], [7, -1]), [1, 2])
B = np.array([[1, 1, 1], [1, -1, 2], [2, 1, -1.0]]); assert round(d(B)) == 7
for k, num in enumerate([7, 14, 21]):
    Bk = B.copy(); Bk[:, k] = [6, 5, 1]; assert round(d(Bk)) == num
for t in (-3.0, 0.5, 4.0):
    At = np.array([[t, 1, 1], [1, t, 1], [1, 1, t]])
    assert math.isclose(d(At), (t - 1) ** 2 * (t + 2), abs_tol=1e-9)
    assert np.allclose(np.linalg.solve(At, [1, 1, 1]), np.ones(3) / (t + 2))
assert round(d([[1, 2, 1], [3, 5, 1], [7, 11, 1]])) == 0 and round(d([[1, 2, 1], [3, 5, 1], [6, 10, 1]])) == 1
assert abs(math.factorial(20) / 1e9 / (3600 * 24 * 365.25) - 77) < 1
l1, l2 = 0.5, 0.3
for t2d, ref in [(90, (0.10, -0.39)), (30, (0.38, -1.03)), (5, (2.29, -6.11)), (1, (11.5, -30.6))]:
    t2 = math.radians(t2d)
    J = np.array([[-l2 * math.sin(t2), -l2 * math.sin(t2)], [l1 + l2 * math.cos(t2), l2 * math.cos(t2)]])
    p = np.array([l1 + l2 * math.cos(t2), l2 * math.sin(t2)])
    q = np.linalg.solve(J, 0.1 * p / np.linalg.norm(p))
    assert np.allclose(q, ref, rtol=0.02, atol=0.01)
assert abs(math.sqrt(0.34) - 0.583) < 1e-3
print("chapter 07: all numerical answers verified")
