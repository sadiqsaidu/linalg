"""Verify numerical answers quoted in book/solutions/solutions_03.tex."""
import math
import numpy as np

n = np.linalg.norm
u, v = np.array([2, -1, 2]), np.array([1, 2, -2])
assert u @ v == -4 and n(u) == 3 and n(v) == 3
assert abs(math.degrees(math.acos(-4 / 9)) - 116.39) < 0.005
w, z = np.array([1, 1, 0, 1]), np.array([1, -1, 1, 1])
assert w @ z == 1 and abs(math.degrees(math.acos(1 / (2 * math.sqrt(3)))) - 73.22) < 0.005
assert np.array([1, 2, 3]) @ [3, 0, -1] == 0 and np.array([1, 2, 3]) @ [2, -1, 0] == 0
# EX02 via a concrete realisation
U = np.array([3.0, 0]); V = 4 * np.array([math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)])
assert abs(U @ V + 6) < 1e-12 and abs(n(U + V) - math.sqrt(13)) < 1e-12
assert abs(n(2 * U - 3 * V) - 6 * math.sqrt(7)) < 1e-12 and abs((U + 3 / 8 * V) @ V) < 1e-12
# EX03
u, v = np.array([2, 3, 1.0]), np.array([1, 1, 1.0])
p = (u @ v) / (v @ v) * v
assert np.allclose(p, [2, 2, 2]) and np.allclose(u - p, [0, 1, -1])
assert np.allclose((v @ u) / (u @ u) * u, 3 / 7 * u)
# EX04
assert np.allclose(np.cross([1, 1, 0], [0, 1, 1]), [1, -1, 1])
# EX05
assert abs(12 / math.sqrt(10) - 3.79) < 0.005
P, S, N = np.array([3, 1, 5.0]), np.array([1, 0, 2.0]), np.array([2, -1, 2.0])
e = N @ (P - S); assert e == 9 and np.allclose(P - e / (N @ N) * N, [1, 2, 3])
# EX06
G = np.array([[1, 1], [1, 4.0]])
assert np.array([1, 1]) @ G @ [2, -1] == -1 and np.array([1, 1]) @ G @ [1, 1] == 7
# APP01-APP03
assert abs(196.2 * 2.5 - 490.5) < 1e-9 and abs(150 * 5 * math.cos(math.radians(30)) - 649.5) < 0.05
assert abs(150 * math.cos(math.radians(30)) - 129.9) < 0.05
assert abs((3 * 2 + 4 * 3 - 60) / 5 + 8.4) < 1e-12 and abs(8.4 / 1.4 - 6) < 1e-12
assert abs(8.1 / 1.4 - 5.79) < 0.005 and abs(7.9 / 1.4 - 5.64) < 0.005
assert np.allclose(np.array([2, 3]) + 6 * np.array([1, 1]), [8, 9])
assert np.array([4, -3]) @ [3, 4] == 0
assert abs(3 / 27 - 1 / 9) < 1e-15
# CHAL01
L, V = np.array([0, 10, 0.0]), np.array([2, 5, 1.0])
t = np.array([0, 1, 0]) @ (-L) / (np.array([0, 1, 0]) @ (V - L)); assert t == 2
assert np.allclose(L + t * (V - L), [4, 0, 2])
print("chapter 03: all numerical answers verified")
