"""Verify numerical answers quoted in book/solutions/solutions_02.tex."""
import math
import numpy as np

u, v = np.array([3, 1]), np.array([-1, 2])
assert (u + v == [2, 3]).all() and (u - v == [4, -1]).all() and (2 * u - v == [7, 0]).all()
assert np.allclose(-0.5 * u + v, [-2.5, 1.5]) and (v - u == [-4, 1]).all()
u, v = np.array([1, -2, 3]), np.array([4, 0, -1])
assert (2 * u - 3 * v == [-10, -4, 9]).all() and np.allclose((3 * v - u) / 2, [5.5, 1, -3])
assert (np.array([1, 0, 2, -1, 3]) + 2 * np.array([2, 1, 0, 1, -1]) == [5, 2, 2, 1, 1]).all()
assert np.allclose(np.linalg.solve([[1, 3], [2, 1]], [7, 4]), [1, 2])
A, B, C = np.array([1, 2]), np.array([5, 4]), np.array([3, 8])
assert np.allclose((A + B) / 2, [3, 3]) and np.allclose((A + B + C) / 3, [3, 14 / 3])
assert (A + C - B == [-1, 6]).all() and (A + B - C == [3, -2]).all() and (B + C - A == [7, 10]).all()
assert np.allclose(np.linalg.solve(np.array([[2, 1], [1, 3]]).T, [4, 7]), [1, 2])
assert np.allclose(np.linalg.solve(np.array([[1, 0], [1, 0.01]]).T, [0, 1]), [-100, 100])
assert np.allclose((np.array([1, 1]) + 2 * np.array([7, 4])) / 3, [5, 3])
T = np.linalg.solve(np.column_stack([[-3 / 5, 4 / 5], [4 / 5, 3 / 5]]), [0, 500])
assert np.allclose(T, [400, 300])
assert abs(math.sqrt(250**2 - 50**2) - 244.9) < 0.05
assert abs(math.degrees(math.asin(0.2)) - 11.5) < 0.05
assert abs(600 / math.sqrt(60000) - 2.45) < 0.005
assert (np.array([2 * 1 + 2, 2 * 2 + 1]) % 3 == [1, 2]).all()  # Z_3 computation
print("chapter 02: all numerical answers verified")
