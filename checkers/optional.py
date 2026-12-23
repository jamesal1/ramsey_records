"""Verify a six-layer triangle-free or diamond-free witness. See proofs/OPTIONAL.md."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import subprocess
import sys
import tempfile

from graph_io import load_graph, encode_graph6, sha256_file


def cross(i, j):
    return (i // 2 == j // 2) == (i % 2 == j % 2)


def supports():
    table = {}
    for choices in product((0, 1, 2), repeat=3):
        s = [2*i+x-1 for i, x in enumerate(choices) if x]
        window = lambda i: (i//2 + i%2) % 3
        colors = {window(i) for i in s}
        mixed = len({i%2 for i in s}) == 2
        if mixed and len(s) == 3:
            colors = set(range(3)) - {window(i) for i in range(6)
                                      if not any(cross(i,j) for j in s)}
        if len(colors) < len(s):
            assert mixed
            colors.add(3)
        assert len(colors) >= len(s)
        table[tuple(s)] = colors
    for s, t in combinations_with_replacement(table, 2):
        if table[s] & table[t]:
            assert any(cross(i,j) for i in s for j in t)
    print('PASS ordinary supports', len(table), flush=True)


def charge(g, f, anchors, b):
    # For every F-independent T, produce a large enough independent subset
    # among anchors incident to at least one H-edge inside T.
    base = [sum(1 << j for j,v in enumerate(anchors) if v in g[u]) for u in anchors]
    opt = [sum(1 << j for j in row) for row in f]

    @lru_cache(maxsize=100000)
    def alpha(mask):
        if not mask:
            return 0
        bit = mask & -mask
        rest = mask ^ bit
        return max(alpha(rest), 1 + alpha(rest & ~base[bit.bit_length()-1]))

    def visit(t, covered, allowed):
        assert t.bit_count() <= b + alpha(covered), (t,covered)
        count = 1
        while allowed:
            bit = allowed & -allowed
            i = bit.bit_length()-1
            allowed ^= bit
            neighbors = t & base[i]
            more = covered | neighbors | bit if neighbors else covered
            count += visit(t | bit, more, allowed & ~opt[i])
        return count

    count = visit(0,0,(1 << len(f))-1)
    alpha.cache_clear()
    print('PASS joint', len(g), len(f), b, count, 'independent subsets', flush=True)


def verify(path, red, t, h, a):
    if not __debug__:
        raise ValueError('Enable assertions')
    assert red in ('K3','J4') and 3 <= h <= 128 and 2 <= a < h
    supports()
    n, edges = load_graph(path)
    core = 6*h
    assert n > core
    rows = [set() for _ in range(n)]
    for x, y in edges:
        rows[x].add(y)
        rows[y].add(x)
    for x, y in edges:
        assert len(rows[x] & rows[y]) <= int(red == 'J4' and x >= core)
    g = [{v//6 for v in rows[6*u] if v < core and v%6 == 0} for u in range(h)]
    for x in range(core):
        u, i = divmod(x, 6)
        assert {y for y in rows[x] if y < core} == {x^1} | {
            6*v+j for v in g[u] for j in range(6) if cross(i,j)}
    anchors, f = [], []
    for row in rows[core:]:
        f.append({v-core for v in row if v >= core})
        link = {v//6 for v in row if v < core}
        for v in link:
            assert {i for i in range(6) if 6*v+i in row} in ({0,2,4}, {1,3,5})
        anchors.append(g.index(link))
    assert len(set(anchors)) == len(anchors)
    charge(g, f, anchors, t-1-4*a)
    with tempfile.TemporaryDirectory() as wd:
        exe = Path(wd)/'check'
        base = Path(wd)/'base.g6'
        base.write_text(encode_graph6(h, [(u,v) for u in range(h) for v in g[u] if u<v])+'\n')
        subprocess.run(['cc', '-O3', Path(__file__).with_name('kcheck.c'), '-o', exe], check=True)
        subprocess.run([exe, base, '3', str(a+1)], check=True)
    print('PASS', n, red, f'K{t}', sha256_file(path))


if __name__ == '__main__':
    verify(sys.argv[1], sys.argv[2], *map(int, sys.argv[3:]))
