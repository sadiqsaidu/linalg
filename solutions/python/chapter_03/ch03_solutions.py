"""Chapter 3 -- The dot product.

Reference solutions for CH03-PY01 (toolkit), CH03-PY02 (rasteriser),
CH03-PY03 (ray tracer), CH03-PY04 (cosine similarity) and CH03-CHAL01
(shadows and mirrors).  Vectors are plain Python lists/tuples of floats.
"""
from __future__ import annotations

import math


# ------------------------------------------------------------ small helpers
def add(u, v):
    """[provided] Componentwise sum."""
    return [a + b for a, b in zip(u, v)]


def sub(u, v):
    """[provided] Componentwise difference u - v."""
    return [a - b for a, b in zip(u, v)]


def scale(k, v):
    """[provided] Scalar multiple k*v."""
    return [k * a for a in v]


# ---------------------------------------------------------------- CH03-PY01
def dot(u, v):
    """CH03-PY01: sum of componentwise products (ILA Def. 3.4)."""
    # HINT: raise ValueError if the lengths differ.
    if len(u) != len(v):
        raise ValueError("dimension mismatch")
    return sum(a * b for a, b in zip(u, v))


def norm(v):
    """CH03-PY01: length sqrt(v . v)."""
    return math.sqrt(dot(v, v))


def normalize(v):
    """CH03-PY01: unit vector in the direction of v; ValueError for v = 0."""
    n = norm(v)
    if n == 0:
        raise ValueError("cannot normalise the zero vector")
    return [a / n for a in v]


def angle(u, v):
    """CH03-PY01: angle [u, v] in radians (ILA Def. 3.5), with clipping."""
    # HINT: rounding can make the cosine slightly larger than 1 -- clip it.
    c = dot(u, v) / (norm(u) * norm(v))
    return math.acos(max(-1.0, min(1.0, c)))


def proj(u, v):
    """CH03-PY01: orthogonal projection of u onto v (ILA Def. 3.2)."""
    vv = dot(v, v)
    if vv == 0:
        raise ValueError("cannot project onto the zero vector")
    return scale(dot(u, v) / vv, v)


def perp(u, v):
    """CH03-PY01: the component of u orthogonal to v, u - proj_v(u)."""
    return sub(u, proj(u, v))


def gram_dot(u, v, G):
    """CH03-PY01 extension: u . v = sum_ij u_i v_j g_ij for a basis with Gram matrix G."""
    return sum(u[i] * v[j] * G[i][j] for i in range(len(u)) for j in range(len(v)))


# ---------------------------------------------------------------- CH03-PY02
def edge_function(A, B, P):
    """CH03-PY02: (left normal of A->B) . (P - A); positive if P is left of A->B."""
    # HINT: with d = B - A the left normal is (-d_y, d_x).
    return (B[0] - A[0]) * (P[1] - A[1]) - (B[1] - A[1]) * (P[0] - A[0])


def rasterize(A, B, C, width, height):
    """CH03-PY02: height x width list of booleans; pixel (i, j) is covered if
    its centre (i+0.5, j+0.5) lies inside or on the triangle ABC."""
    # HINT: the sign of edge_function(A, B, C) tells the orientation.
    s = 1.0 if edge_function(A, B, C) >= 0 else -1.0
    img = [[False] * width for _ in range(height)]
    for j in range(height):
        for i in range(width):
            P = (i + 0.5, j + 0.5)
            img[j][i] = (s * edge_function(A, B, P) >= 0
                         and s * edge_function(B, C, P) >= 0
                         and s * edge_function(C, A, P) >= 0)
    return img


# ---------------------------------------------------------------- CH03-PY03
def ray_sphere(S, d, C, r, eps=1e-9):
    """CH03-PY03: smallest t > eps with |S + t d - C| = r, or None."""
    SC = sub(S, C)
    # HINT: ILA Ex. 3.12: a = d.d, b = d.(S-C), c = |S-C|^2 - r^2.
    a, b, c = dot(d, d), dot(d, SC), dot(SC, SC) - r * r
    disc = b * b - a * c
    if disc < 0:
        return None
    sq = math.sqrt(disc)
    for t in ((-b - sq) / a, (-b + sq) / a):
        if t > eps:
            return t
    return None


def render(width, height, spheres, light, shadows=True):
    """CH03-PY03: Lambert-shaded image (list of rows of floats in [0, 1]).
    Camera at the origin looking along -z; pixel (i, j) has direction
    (x, y, -1) with x = -1 + 2(i+0.5)/width, y = 1 - 2(j+0.5)/height."""
    img = []
    for j in range(height):
        row = []
        for i in range(width):
            d = [-1 + 2 * (i + 0.5) / width, 1 - 2 * (j + 0.5) / height, -1.0]
            # HINT: find the closest hit over all spheres.
            best = None
            for C, r in spheres:
                t = ray_sphere([0.0, 0.0, 0.0], d, C, r)
                if t is not None and (best is None or t < best[0]):
                    best = (t, C, r)
            if best is None:
                row.append(0.0)
                continue
            t, C, r = best
            X = scale(t, d)
            n = scale(1 / r, sub(X, C))
            to_light = sub(light, X)
            dist = norm(to_light)
            l = scale(1 / dist, to_light)
            val = max(0.0, dot(n, l))
            # HINT: shadow ray -- is any sphere hit between X and the light?
            if shadows and val > 0:
                for C2, r2 in spheres:
                    t2 = ray_sphere(add(X, scale(1e-6, n)), l, C2, r2)
                    if t2 is not None and t2 < dist:
                        val = 0.0
                        break
            row.append(val)
        img.append(row)
    return img


# ---------------------------------------------------------------- CH03-PY04
def term_vector(text, vocabulary):
    """CH03-PY04: counts of each vocabulary word in the whitespace-split text."""
    words = text.split()
    return [float(words.count(w)) for w in vocabulary]


def cosine_similarity(u, v):
    """CH03-PY04: cos of the angle between u and v; 0.0 if either is zero."""
    nu, nv = norm(u), norm(v)
    if nu == 0 or nv == 0:
        return 0.0
    return dot(u, v) / (nu * nv)


def most_similar(query, documents, vocabulary):
    """CH03-PY04: index of the document most similar to the query."""
    q = term_vector(query, vocabulary)
    sims = [cosine_similarity(q, term_vector(doc, vocabulary)) for doc in documents]
    return max(range(len(documents)), key=lambda k: sims[k])


# --------------------------------------------------------------- CH03-CHAL01
def shadow_point(L, V, S, n):
    """CH03-CHAL01: intersection of the ray from light L through V with the
    plane n.(P - S) = 0 (ILA Ex. 3.11); returns a list."""
    d = sub(V, L)
    # HINT: t = n.(S - L) / n.(V - L).
    t = dot(n, sub(S, L)) / dot(n, d)
    return add(L, scale(t, d))


def reflect_point(P, S, n):
    """CH03-CHAL01: mirror image of P in the plane n.(X - S) = 0."""
    k = 2 * dot(n, sub(P, S)) / dot(n, n)
    return sub(P, scale(k, n))


def reflect_vector(i, n):
    """CH03-CHAL01: law of reflection r = i - 2 (i.n)/|n|^2 n (ILA Ex. 3.13)."""
    return sub(i, scale(2 * dot(i, n) / dot(n, n), n))


if __name__ == "__main__":
    print("angle =", angle([2, -1, 2], [1, 2, -2]))
    img = rasterize((0, 0), (10, 0), (0, 10), 10, 10)
    print("covered pixels:", sum(map(sum, img)))
    print("shadow:", shadow_point([0, 10, 0], [2, 5, 1], [0, 0, 0], [0, 1, 0]))
    print("mirror:", reflect_point([1, 2, 3], [1, 1, 1], [1, 1, 1]))
