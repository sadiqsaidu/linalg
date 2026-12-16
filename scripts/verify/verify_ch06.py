"""Verify numerical answers quoted in book/solutions/solutions_06.tex."""
import math
import numpy as np

A = np.array([[1, 2, 0], [-1, 3, 4]]); B = np.array([[2, 1], [0, -1], [3, 2]]); C = np.array([[1, -1], [2, 0]])
assert (A @ B == [[2, -1], [10, 4]]).all() and (B @ A == [[1, 7, 4], [1, -3, -4], [1, 12, 8]]).all()
assert (C @ A == [[2, -1, -4], [2, 4, 0]]).all() and (A @ [1, 1, 1] == [3, 6]).all()
assert np.trace(A @ B) == np.trace(B @ A) == 6
assert (A.T @ A == [[2, -1, -4], [-1, 13, 12], [-4, 12, 16]]).all() and (A @ A.T == [[5, 5], [5, 26]]).all()
X = np.array([[1, 2], [3, 4]]); assert (X @ [5, -1] == [3, 11]).all() and (X @ [[1, 0], [2, -1]] == [[5, -2], [11, -4]]).all()
S = np.array([[1, 4], [2, 3]]); assert ((S + S.T) / 2 == [[1, 3], [3, 3]]).all() and ((S - S.T) / 2 == [[0, 1], [-1, 0]]).all()
assert np.allclose(np.linalg.inv([[3, 5], [1, 2]]), [[2, -5], [-1, 3]])
Ai = np.linalg.inv([[1, 2, 3], [0, 1, 4], [5, 6, 0]]); assert np.allclose(Ai, [[-24, 18, 5], [20, -15, -4], [-5, 4, 1]])
Bm = np.array([[2, 1], [1, 1]]); assert (Bm @ [3, -1] == [5, 2]).all() and np.allclose(np.linalg.solve(Bm, [4, 3]), [1, 2])
Q = np.array([[1, -1], [1, 1]]) / math.sqrt(2); assert np.allclose(Q.T @ [4, 3], [7 / math.sqrt(2), -1 / math.sqrt(2)])
assert np.linalg.det([[3, 1], [1, 2]]) > 0
R, H = np.array([[0, -1], [1, 0]]), np.array([[1, 1], [0, 1]])
assert (R @ H == [[0, -1], [1, 1]]).all() and (H @ R == [[1, -1], [1, 0]]).all()
Mx = R @ H @ R.T @ np.array([[1, -1], [0, 1]]); assert (Mx == [[1, -1], [-1, 2]]).all() and round(np.linalg.det(Mx)) == 1
Az, Bz = np.array([[1, 2], [2, 4]]), np.array([[2, -4], [-1, 2]]); assert (Az @ Bz == 0).all()
a, b, c = 2.0, -3.0, 5.0
U = np.array([[1, a, b], [0, 1, c], [0, 0, 1]]); assert np.allclose(np.linalg.inv(U), [[1, -a, a * c - b], [0, 1, -c], [0, 0, 1]])
rot = lambda t: np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
t1, t2 = math.radians(-9.26), math.radians(78.46)
p = rot(t1) @ [0.5, 0] + rot(t1) @ rot(t2) @ [0.3, 0]; assert np.allclose(p, [0.6, 0.2], atol=1e-3)
P = np.array([[0.8, 0.4], [0.2, 0.6]]); assert np.allclose(P @ [1, 0], [0.8, 0.2]) and np.allclose(P @ P @ [1, 0], [0.72, 0.28])
assert np.allclose(P @ P, [[0.72, 0.56], [0.28, 0.44]]) and np.allclose(P @ [2 / 3, 1 / 3], [2 / 3, 1 / 3])
Cm = np.array([[0.2, 0.3], [0.4, 0.1]]); x = np.linalg.solve(np.eye(2) - Cm, [100, 50]); assert np.allclose(x, [175, 400 / 3])
assert np.allclose(np.linalg.inv(np.eye(2) - Cm), [[1.5, 0.5], [2 / 3, 4 / 3]])
assert np.allclose(sum(np.linalg.matrix_power(Cm, k) for k in range(200)), np.linalg.inv(np.eye(2) - Cm))
sep = np.array([[0.393, 0.769, 0.189], [0.349, 0.686, 0.168], [0.272, 0.534, 0.131]])
assert abs(np.linalg.det(sep) - 1.21e-7) < 1e-9 and np.abs(np.linalg.inv(sep)).max() > 1e3
print("chapter 06: all numerical answers verified")
