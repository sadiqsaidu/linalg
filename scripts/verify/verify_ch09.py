"""Verify numerical answers quoted in book/solutions/solutions_09.tex."""
import math
import numpy as np
from scipy.spatial import ConvexHull

D = np.array([[0, 1, 0], [0, 0, 2], [0, 0, 0]]); assert np.allclose(D @ [5, 3, 7], [3, 14, 0])  # d/dx(5+3x+7x^2)
assert (np.array([[0, 1], [1, 0]]) @ [1, 2] == [2, 1]).all()
P = np.array([[1, 2], [2, 4]]) / 5; Q = 2 * P - np.eye(2)
assert np.allclose(P @ P, P) and np.allclose(Q, np.array([[-3, 4], [4, 3]]) / 5) and np.allclose(Q @ Q, np.eye(2))
R = np.array([[0, -1], [1, 0]]); S = np.diag([2, 1])
assert (S @ R == [[0, -2], [1, 0]]).all() and (R @ S == [[0, -1], [2, 0]]).all()
assert np.allclose(np.linalg.inv(S @ R), [[0, 1], [-0.5, 0]])
C = np.array([[math.sqrt(3), -1], [0.5, math.sqrt(3) / 2]])
assert math.isclose(np.linalg.det(C), 2) and np.allclose(np.linalg.inv(C), [[math.sqrt(3) / 4, 0.5], [-0.25, math.sqrt(3) / 2]])
A = np.array([[1, 0, -0.25], [0, 1, -0.5], [0, 0, 0]])
assert np.linalg.matrix_rank(A) == 2 and np.allclose(A @ [1, 2, 4], 0) and np.allclose(A @ A, A)
for a, b in [(0.3, 1.1), (-0.4, 0.9)]:
    Qa = np.array([[math.cos(2 * a), math.sin(2 * a)], [math.sin(2 * a), -math.cos(2 * a)]])
    Qb = np.array([[math.cos(2 * b), math.sin(2 * b)], [math.sin(2 * b), -math.cos(2 * b)]])
    t = 2 * (a - b); assert np.allclose(Qa @ Qb, [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
Acc = np.column_stack([[10.006, 0, 0.098], [0.098, 9.614, -0.098], [-0.294, 0.196, 10.300]]) / 9.81
assert np.allclose(Acc, [[1.02, 0.01, -0.03], [0, 0.98, 0.02], [0.01, -0.01, 1.05]], atol=1e-3)
assert np.allclose(np.linalg.solve(Acc, [0.5, 9.7, 1.2]), [0.430, 9.873, 1.233], atol=2e-3)
V = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], float)
Pv = np.array([[v[0] - v[2] / 4, v[1] - v[2] / 2] for v in V]); assert math.isclose(ConvexHull(Pv).volume, 1.75)
c, s = math.cos(math.pi / 6), math.sin(math.pi / 6); Mz = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
Pr = (A @ Mz @ V.T).T[:, :2]; assert abs(ConvexHull(Pr).volume - 1.7745) < 1e-4
SM = A @ Mz; assert not np.allclose(SM @ SM, SM)
Cm = np.array([[1, 0, 0], [0, 0, 1.0]]); assert np.linalg.matrix_rank(Cm @ SM) == 1 and np.linalg.matrix_rank(Cm @ Mz) == 2
print("chapter 09: all numerical answers verified")
