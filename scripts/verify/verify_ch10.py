"""Verify numerical answers quoted in book/solutions/solutions_10.tex."""
import math
import numpy as np
import sympy as sp

ev = lambda A: sorted(np.linalg.eigvals(np.array(A, float)).real)
assert np.allclose(ev([[4, 1], [2, 3]]), [2, 5]) and np.allclose(np.array([[4, 1], [2, 3]]) @ [1, -2], [2, -4])
assert np.allclose(ev([[2, 3], [0, -1]]), [-1, 2]) and np.allclose(np.array([[2, 3], [0, -1]]) @ [1, -1], [-1, 1])
B = np.array([[1, 2, 0], [2, 1, 0], [0, 0, 3]])
assert np.allclose(B @ [1, 1, 0], [3, 3, 0]) and np.allclose(B @ [1, -1, 0], [-1, 1, 0]) and np.allclose(B @ [1, 1, 1], [3, 3, 3])
A = np.array([[2, 1, 0], [0, 2, 0], [0, 0, 3]]); assert np.linalg.matrix_rank(2 * np.eye(3) - A) == 2
Bm = np.array([[3, 1, 1], [1, 3, 1], [1, 1, 3]]); assert np.allclose(ev(Bm), [2, 2, 5]) and np.linalg.matrix_rank(2 * np.eye(3) - Bm) == 1
P = np.array([[0.8, 0.4], [0.2, 0.6]]); V = np.array([[2, 1], [1, -1]]); D = np.diag([1, 0.4])
assert np.allclose(V @ D @ np.linalg.inv(V), P) and np.allclose(np.linalg.inv(V), np.array([[1, 1], [1, -2]]) / 3)
for n in (1, 5, 12):
    assert np.allclose(np.linalg.matrix_power(P, n), np.array([[2 + 0.4**n, 2 - 2 * 0.4**n], [1 - 0.4**n, 1 + 2 * 0.4**n]]) / 3)
assert 0.4**7 / 3 < 1e-3 < 0.4**6 / 3
S = np.array([[5, 2], [2, 2.0]]); U = np.array([[2, 1], [1, -2]]) / math.sqrt(5)
assert np.allclose(U @ np.diag([6, 1]) @ U.T, S) and np.allclose(ev([[1, 2], [2, 1]]), [-1, 3])
Hs = np.array([[1, 1], [0, 1.0]]); assert np.allclose(np.sqrt(ev(Hs.T @ Hs)), [(math.sqrt(5) - 1) / 2, (math.sqrt(5) + 1) / 2])
Af = np.array([[1, 1], [1, 0]]); assert (np.linalg.matrix_power(Af, 5) == 5 * Af + 3 * np.eye(2)).all()
Bp = 0.15 / 4 * np.ones((4, 4)) + 0.85 * np.array([[0, 1, .5, 1], [.5, 0, .5, 0], [.5, 0, 0, 0], [0, 0, 0, 0]])
w, Vv = np.linalg.eig(Bp); p = np.real(Vv[:, np.argmax(w.real)]); p /= p.sum()
assert np.allclose(p, [0.4292, 0.3134, 0.2199, 0.0375], atol=1e-4)
l = sp.symbols('l'); Bs = sp.Rational(15, 400) * sp.ones(4, 4) + sp.Rational(85, 100) * sp.Matrix([[0, 1, sp.Rational(1, 2), 1], [sp.Rational(1, 2), 0, sp.Rational(1, 2), 0], [sp.Rational(1, 2), 0, 0, 0], [0, 0, 0, 0]])
assert sp.expand(Bs.charpoly(l).as_expr() - l * (l - 1) * (l + sp.Rational(17, 40))**2) == 0
assert (Bs + sp.Rational(17, 40) * sp.eye(4)).rank() == 3 and 0.425**10 < 3e-4
assert np.allclose(np.sqrt(-np.linalg.eigvalsh(-2 * np.eye(3) + np.eye(3, k=1) + np.eye(3, k=-1)))[::-1], [0.7654, 1.4142, 1.8478], atol=1e-4)
assert abs(1 / abs(2 - 1.96) - 25) < 1e-9
L = np.array([[0, 1.5], [0.5, 0.8]]); lam = max(ev(L)); assert abs(lam - 1.354) < 1e-3
v = np.array([1.5, lam]); v /= v.sum(); assert abs(v[0] - 0.5256) < 1e-3
assert abs(np.linalg.det(np.array([[-1, 0.4], [0.5, -0.2]]))) < 1e-12
phi = (1 + 5**0.5) / 2; assert round(phi**30 / 5**0.5) == 832040
th = math.radians(30); R = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, 1]])
Ir = R @ np.diag([8, 2, 10.0]) @ R.T; assert np.allclose(Ir[:2, :2], [[6.5, 2.598], [2.598, 3.5]], atol=1e-3)
assert np.allclose(sorted(np.linalg.eigvalsh(Ir)), [2, 8, 10])
print("chapter 10: all numerical answers verified")
