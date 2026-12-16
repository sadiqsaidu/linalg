"""Verify numerical answers quoted in book/solutions/solutions_01.tex."""
import math as m

d = m.radians
ok = lambda a, b, t=1e-2: abs(a - b) < t
# EX03
assert ok(m.hypot(5, 12), 13, 1e-12)
# EX05
c = m.sqrt(25 + 64 - 80 * 0.5); assert ok(c, 7, 1e-12)
beta = m.degrees(m.acos(1 / 7)); assert ok(beta, 81.79) and ok(180 - 60 - beta, 38.21)
assert ok(m.degrees(m.acos(-0.5)), 120, 1e-9)
c1, c2 = 5 * m.sqrt(3) + 2 * m.sqrt(6), 5 * m.sqrt(3) - 2 * m.sqrt(6)
for cc in (c1, c2):  # both satisfy the law of cosines for alpha = 30 deg
    assert ok(49, 100 + cc * cc - 20 * cc * m.cos(d(30)), 1e-9)
assert ok(c1, 13.56) and ok(c2, 3.76)
assert ok(m.degrees(m.asin(5 / 7)), 45.58)
# CON03
assert ok(m.sqrt(9 + 16 - 24 * m.cos(60)), 6.92) and ok(m.sqrt(13), 3.61)
# APP01
l1, l2, x, y = 0.5, 0.3, 0.6, 0.2
r = m.hypot(x, y); c2_ = (r * r - l1 * l1 - l2 * l2) / (2 * l1 * l2)
assert ok(c2_, 0.2, 1e-12) and ok(m.degrees(m.acos(c2_)), 78.46)
psi = m.degrees(m.acos((l1 * l1 + r * r - l2 * l2) / (2 * l1 * r)))
phi = m.degrees(m.atan2(y, x))
assert ok(psi, 27.69) and ok(phi, 18.43) and ok(phi - psi, -9.26) and ok(phi + psi, 46.13)
for t1, t2 in [(phi - psi, 78.46304), (phi + psi, -78.46304)]:
    X = l1 * m.cos(d(t1)) + l2 * m.cos(d(t1 + t2)); Y = l1 * m.sin(d(t1)) + l2 * m.sin(d(t1 + t2))
    assert ok(X, 0.6, 1e-4) and ok(Y, 0.2, 1e-4)
# APP02
AP = 200 * m.sin(d(71)) / m.sin(d(47)); BP = 200 * m.sin(d(62)) / m.sin(d(47))
assert ok(AP, 258.6, 0.05) and ok(BP, 241.5, 0.05) and ok(AP * m.sin(d(62)), 228.3, 0.05)
AP2 = 200 * m.sin(d(71)) / m.sin(d(46)); assert ok(AP2 * m.sin(d(63)), 234.2, 0.05)
# CHAL01 (d)
assert ok(m.sqrt(0.34 + 0.3 * m.cos(d(150))), 0.283, 1e-3)
print("chapter 01: all numerical answers verified")
