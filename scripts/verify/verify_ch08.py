"""Verify numerical answers quoted in book/solutions/solutions_08.tex."""
import numpy as np
from scipy.linalg import null_space

r = np.linalg.matrix_rank
assert [r(np.array(A)) for A in ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 2, 1, 0], [2, 4, 0, 2], [3, 6, 1, 2]],
                                 [[1, 1], [1, -1], [2, 0], [0, 2]], [[2, 4, 6], [1, 2, 3], [-1, -2, -3]])] == [2, 2, 2, 1]
A = np.array([[1, 2, 0, 1], [2, 4, 1, 4], [3, 6, 2, 7.0]])
assert np.allclose(A @ [-2, 1, 0, 0], 0) and np.allclose(A @ [-1, 0, -2, 1], 0)
assert np.allclose(np.array([1, -2, 1]) @ A, 0)
assert np.allclose(A @ [1, 0, 1, 0], [1, 3, 5])
assert r(np.array([[1, 2, 3], [2, 4, 6], [1, 1, 1]])) == 2
for k in (-3.0, 0.0, 2.5):
    C = np.array([[1, 1, k], [1, k, 1], [k, 1, 1]])
    assert np.isclose(np.linalg.det(C), -(k - 1) ** 2 * (k + 2)) and r(C) == 3
assert r(np.ones((3, 3))) == 1 and r(np.array([[1, 1, -2], [1, -2, 1], [-2, 1, 1]])) == 2
rows = np.array([[1, 1, 1, 0], [1, 0, 1, 1], [0, 2, 1, -2], [1, 2, 2, -1]])
assert (rows[3] == rows[1] + rows[2]).all()
n = np.ones(3); P = np.eye(3) - np.outer(n, n) / 3; assert r(P) == 2 and np.allclose(P @ n, 0)
u = np.array([1, 2, 3.0]); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); assert r(K) == 2
G = np.zeros((4, 5))
for e, (a, b) in enumerate([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]):
    G[a, e], G[b, e] = -1, 1
assert r(G) == 3 and np.allclose(G @ [1, 1, 0, 0, -1], 0) and np.allclose(G @ [0, 0, 1, 1, 1], 0)
J = np.array([[-1, -1, -1], [2, 1, 0.0]]); assert r(J) == 2 and np.allclose(J @ [1, -2, 1], 0)
rng = np.random.default_rng(0); rr, ss = rng.normal(size=(5, 3)), rng.normal(size=(6, 3))
D2 = ((rr[:, None] - ss[None]) ** 2).sum(2); B = -0.5 * (D2[1:, 1:] - D2[1:, :1] - D2[:1, 1:] + D2[0, 0])
assert np.allclose(B, (rr[1:] - rr[0]) @ (ss[1:] - ss[0]).T)
print("chapter 08: all numerical answers verified")
