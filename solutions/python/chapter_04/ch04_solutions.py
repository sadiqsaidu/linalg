"""Chapter 4 -- The vector product.

Reference solutions for CH04-PY01 (cross product and its matrix),
CH04-PY02 (mesh normals, area, volume), CH04-PY03 (orientation and convex
hull) and CH04-CHAL01 (mass properties and shading).
"""
from __future__ import annotations

import math
from collections import Counter


def dot(u, v):
    """[provided] Dot product of equal-length sequences."""
    return sum(a * b for a, b in zip(u, v))


def sub(u, v):
    """[provided] Componentwise difference."""
    return [a - b for a, b in zip(u, v)]


# ---------------------------------------------------------------- CH04-PY01
def cross(u, v):
    """CH04-PY01: u x v in a right-handed orthonormal basis (ILA Thm 4.2)."""
    # HINT: (u_y v_z - u_z v_y, u_z v_x - u_x v_z, u_x v_y - u_y v_x).
    return [u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0]]


def triple(u, v, w):
    """CH04-PY01: scalar triple product (u x v) . w (ILA Def. 4.2)."""
    return dot(cross(u, v), w)


def skew(u):
    """CH04-PY01: the 3x3 matrix [u]_x (list of rows) with [u]_x v = u x v."""
    # HINT: read off the coefficients of v_x, v_y, v_z in each component of u x v.
    return [[0.0, -u[2], u[1]],
            [u[2], 0.0, -u[0]],
            [-u[1], u[0], 0.0]]


def matvec(A, x):
    """CH04-PY01: matrix (list of rows) times vector."""
    return [sum(a * b for a, b in zip(row, x)) for row in A]


# ---------------------------------------------------------------- CH04-PY02
def unit_cube_mesh():
    """[provided] Vertices and 12 outward-oriented triangles of [0,1]^3."""
    V = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
         (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
    F = [(0, 2, 1), (0, 3, 2),      # z = 0 (normal -z)
         (4, 5, 6), (4, 6, 7),      # z = 1
         (0, 1, 5), (0, 5, 4),      # y = 0
         (3, 7, 6), (3, 6, 2),      # y = 1
         (0, 4, 7), (0, 7, 3),      # x = 0
         (1, 2, 6), (1, 6, 5)]      # x = 1
    return [list(map(float, v)) for v in V], F


def face_normal(V, face):
    """CH04-PY02: unnormalised normal (B - A) x (C - A) of a triangle."""
    A, B, C = (V[i] for i in face)
    return cross(sub(B, A), sub(C, A))


def mesh_area(V, F):
    """CH04-PY02: total surface area = sum of half the normal lengths."""
    return sum(math.sqrt(dot(n, n)) / 2 for n in (face_normal(V, f) for f in F))


def signed_volume(V, F):
    """CH04-PY02: sum over faces of A . (B x C) / 6."""
    # HINT: one signed tetrahedron (O, A, B, C) per face.
    return sum(triple(V[b], V[c], V[a]) for a, b, c in F) / 6


def is_consistently_oriented(F):
    """CH04-PY02: True iff every directed edge occurs exactly once and its
    reverse occurs exactly once (closed, consistently oriented mesh)."""
    edges = Counter((f[k], f[(k + 1) % 3]) for f in F for k in range(3))
    # HINT: count directed edges with collections.Counter.
    return all(n == 1 and edges.get((b, a), 0) == 1 for (a, b), n in edges.items())


# ---------------------------------------------------------------- CH04-PY03
def orient2d(a, b, c):
    """CH04-PY03: twice the signed area of triangle abc (>0: left turn)."""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def convex_hull(points):
    """CH04-PY03: hull vertices counter-clockwise by gift wrapping, starting
    at the point with smallest (y, x); collinear boundary points excluded."""
    pts = [tuple(p) for p in points]

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    start = min(pts, key=lambda p: (p[1], p[0]))
    hull, p = [], start
    while True:
        hull.append(p)
        q = pts[0] if pts[0] != p else pts[1]
        for r in pts:
            if r == p:
                continue
            # HINT: replace q by r if r is to the right of p->q, or collinear but farther.
            o = orient2d(p, q, r)
            if o < 0 or (o == 0 and d2(p, r) > d2(p, q)):
                q = r
        p = q
        if p == start:
            return hull
        if len(hull) > len(pts):  # safety net against degenerate input
            raise RuntimeError("hull did not close")


# --------------------------------------------------------------- CH04-CHAL01
def mesh_volume_centroid(V, F):
    """CH04-CHAL01: (volume, centroid) of a closed outward-oriented mesh."""
    vol = 0.0
    acc = [0.0, 0.0, 0.0]
    for a, b, c in F:
        A, B, C = V[a], V[b], V[c]
        # HINT: weight each tetrahedron centroid (A+B+C)/4 by its signed volume.
        vt = dot(A, cross(B, C)) / 6
        vol += vt
        for k in range(3):
            acc[k] += vt * (A[k] + B[k] + C[k]) / 4
    return vol, [x / vol for x in acc]


def octahedron_mesh():
    """[provided] The octahedron |x|+|y|+|z| <= 1 with outward faces."""
    V = [[1.0, 0, 0], [-1.0, 0, 0], [0, 1.0, 0], [0, -1.0, 0], [0, 0, 1.0], [0, 0, -1.0]]
    F = []
    for sx, ix in ((1, 0), (-1, 1)):
        for sy, iy in ((1, 2), (-1, 3)):
            for sz, iz in ((1, 4), (-1, 5)):
                f = (ix, iy, iz)
                if sx * sy * sz < 0:
                    f = (ix, iz, iy)
                F.append(f)
    return V, F


def torus_mesh(R=1.0, r=0.4, nu=24, nv=12):
    """[provided] Outward-oriented triangle mesh of a torus around the z-axis."""
    V = []
    for i in range(nu):
        u = 2 * math.pi * i / nu
        for j in range(nv):
            v = 2 * math.pi * j / nv
            V.append([(R + r * math.cos(v)) * math.cos(u),
                      (R + r * math.cos(v)) * math.sin(u),
                      r * math.sin(v)])
    F = []
    for i in range(nu):
        for j in range(nv):
            a = i * nv + j
            b = ((i + 1) % nu) * nv + j
            c = ((i + 1) % nu) * nv + (j + 1) % nv
            d = i * nv + (j + 1) % nv
            F += [(a, b, c), (a, c, d)]
    return V, F


def lambert_intensities(V, F, light_dir):
    """CH04-CHAL01(d): max(0, n_hat . l_hat) for every face."""
    ln = math.sqrt(dot(light_dir, light_dir))
    l = [x / ln for x in light_dir]
    out = []
    for f in F:
        n = face_normal(V, f)
        nn = math.sqrt(dot(n, n))
        out.append(max(0.0, dot(n, l) / nn))
    return out


if __name__ == "__main__":
    V, F = unit_cube_mesh()
    print("cube area/volume:", mesh_area(V, F), signed_volume(V, F), is_consistently_oriented(F))
    F2 = [F[2][::-1]] + F[:2] + F[3:]
    print("flipped z=1 face -> volume", signed_volume(V, F2), is_consistently_oriented(F2))
    print("octahedron:", mesh_volume_centroid(*octahedron_mesh()))
    TV, TF = torus_mesh()
    I = lambert_intensities(TV, TF, [1, 1, 1])
    print("torus faces:", len(TF), "unlit fraction:", sum(1 for x in I if x == 0) / len(I))
    print("torus volume:", mesh_volume_centroid(TV, TF)[0], "exact", 2 * math.pi**2 * 1.0 * 0.4**2)
