"""Check projective cubic graphs via the red pair and blue triangle reductions.

For t >= 18 one can use a monochromatic four-set instead of a triangle.
Every decision is made by kcheck.c on a link. At a four-set the link is filtered by the minimum cross-ratio.
"""

from hashlib import sha256
from itertools import combinations
from math import isqrt
from pathlib import Path
import subprocess
import sys
import tempfile

def g6(n, edge):
    b = "".join("1" if edge(i, j) else "0" for j in range(n) for i in range(j))
    b += "0" * (-len(b) % 6)
    sizes = [n] if n < 63 else [63, 0, n // 64, n % 64]
    return "".join(chr(i + 63) for i in sizes) + "".join(
        chr(63 + int(b[i : i + 6], 2)) for i in range(0, len(b), 6)
    )


def cubic(p):
    """Build directly on vector classes. Return adjacency and two blue triangles."""
    if p % 6 != 1 or p < 7 or any(p % i == 0 for i in range(2, isqrt(p) + 1)):
        raise ValueError(p)
    cubes = {x**3 % p for x in range(1, p)}
    g = next(i for i in range(2, p) if len({pow(i, j, p) for j in range(1, p)}) == p - 1)
    V = []
    for x in range(p + 1):
        for a in range(3):
            u = pow(g, -a, p)
            V.append((x * u % p, u) if x < p else (u, 0))

    def det(i, j):
        x, y = V[i]
        u, v = V[j]
        return (x * v - y * u) % p

    graph = []
    red = cubes | {0}
    for i in range(len(V)):
        row = "".join("1" if i != j and det(i, j) in red else "0" for j in range(len(V)))
        assert row.count("1") == p + 2
        graph.append(row)
    triangles = []
    for b in (1, 2):
        x = min(u * pow(g, b, p) % p for u in cubes)
        tri = (3 * p, b, 3 * x + b)
        assert all(det(i, j) * pow(g, b, p) % p in cubes for i, j in combinations(tri, 2))
        triangles.append(tri)
    return graph, triangles, cubes, g


def ratio(r, p):
    """Least cross-ratio over permutations of four distinct points."""
    a = pow(r, -1, p)
    b = pow(1 - r, -1, p)
    return min(r, (1 - r) % p, a, (1 - a) % p, b, (1 - b) % p)


def blue_roots(p, triangles, cubes, four):
    for tri in triangles:
        if not four:
            yield tri
            continue
        _, b, v = tri
        # With the first three points at infinity, 0, x, a fourth point
        # has coordinate r*x and label b. r and r-1 must be cubes.
        groups = {}
        for r in cubes:
            if r - 1 in cubes:
                y = r * (v // 3) % p
                groups.setdefault(ratio(r, p), set()).add(3 * y + b)
        for r in sorted(groups):
            yield (*tri, min(groups[r]))


def minimum_link(p, root, G, cubes, g):
    """Omit smaller monochromatic four-sets involving one or two new vertices."""
    b = root[1]
    scale = [pow(g, -i, p) for i in range(3)]
    offset = pow(g, b, p)

    def diff(i, j):
        x = i // 3
        y = j // 3
        return 1 if x == p else -1 if y == p else x - y

    def mono(i, j):
        return diff(i, j) * scale[i % 3] * scale[j % 3] * offset % p in cubes

    def rank(i, j, k, l):
        r = (diff(i, k) * diff(j, l) * pow(diff(j, k) * diff(i, l), -1, p)) % p
        return ratio(r, p)

    target = rank(*root)
    assert all(mono(i, j) for i, j in combinations(root, 2))
    V = []
    for x in range(len(G)):
        if x in root or any(G[x][i] == "1" for i in root):
            continue
        near = tuple(i for i in root if mono(i, x))
        if all(rank(*abc, x) >= target for abc in combinations(near, 3)):
            V.append((x, set(near)))

    def edge(i, j):
        x, X = V[i]
        y, Y = V[j]
        return G[x][y] == "0" and (
            not mono(x, y) or all(rank(a, b, x, y) >= target for a, b in combinations(X & Y, 2))
        )

    return [x for x, S in V], edge


def link(kcheck, work, G, color, root, k, filtered=None):
    if filtered is None:
        vertices = [
            x for x in range(len(G)) if x not in root and all(G[x][v] == color for v in root)
        ]

        def edge(i, j):
            return G[vertices[i]][vertices[j]] == color

    else:
        vertices, edge = filtered
    m = len(vertices)
    if m < k - len(root):
        return m
    path = work / "link.g6"
    path.write_text(g6(m, edge) + "\n")
    run = subprocess.run(
        [kcheck, path, str(k - len(root)), str(m + 1)], text=True, capture_output=True
    )
    if run.returncode == 1:
        found = [*root, *[vertices[int(i)] for i in run.stdout.split(":")[1].split()]]
        assert len(set(found)) == len(found) == k
        assert all(
            G[i][j] == color
            for i, j in combinations(found, 2)
            if i not in root or j not in root
        )
        raise ValueError(f"color {color}, forbidden set {found}")
    run.check_returncode()
    return m


def check(kcheck, path, p, s, t, four=True):
    a, b = int(s[1:]), int(t[1:])
    assert s[0] in "KJ" and t[0] in "KJ" and a >= 4 and b >= 6
    G, triangles, cubes, g = cubic(p)
    n = len(G)
    data = (g6(n, lambda i, j: G[i][j] == "1") + "\n").encode()
    if path.read_bytes() != data:
        raise ValueError("graph6 does not match the determinant graph")
    print("checking", path.name, sha256(data).hexdigest(), flush=True)
    with tempfile.TemporaryDirectory() as tmp:

        def test(color, root, k):
            filtered = minimum_link(p, root, G, cubes, g) if len(root) == 4 else None
            m = link(kcheck, Path(tmp), G, color, root, k, filtered)
            print(
                "red" if color == "1" else "blue",
                *root,
                "link",
                m,
                "excludes",
                k - len(root),
                flush=True,
            )

        z = 3 * p
        test("1", (z, 0), a)
        if s.startswith("J"):
            for j in (1, 2):
                test("1", (z, j), a)
        for root in blue_roots(p, triangles, cubes, four and b >= 18):
            assert all(G[i][j] == "0" for i, j in combinations(root, 2))
            test("0", root, b)
        if t.startswith("J"):
            for j in (0, z + 1):
                test("0", (z, j), b)
    print("PASS", p, s, t, path.name)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable Python assertions")
    _, path, prime, s, t = sys.argv
    if (int(prime), s, t) not in {
        (79,"K5","K13"), (127,"K5","J17"), (139,"K6","J16"), (283,"J7","K19"),
        (367,"J7","K23"), (499,"K7","K22"), (877,"K7","K25"),
    }:
        raise ValueError("unsupported parameter combination")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/"kcheck"
        subprocess.run(["cc", "-O3", "-DMAXN=4096", Path(__file__).with_name("kcheck.c"), "-o", exe], check=True)
        check(exe, Path(path), int(prime), s, t)
