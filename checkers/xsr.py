"""Reconstruct a two-part gluing from the graph6 file.
Usage: python checkers/xsr.py FILE K CORE APPENDIX S T
The two input graphs must avoid (K,S) and (K,T), respectively.
"""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import two_part as glue
from graph_io import load_graph, encode_graph6

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'build'
sys.path.insert(0, str(ROOT / 'tools'))
from common import run_checker


def load_g6(path):
    n, edges = load_graph(path)
    rows = [bytearray(n) for _ in range(n)]
    for i, j in edges:
        rows[i][j] = rows[j][i] = 1
    return [list(row) for row in rows]


def masks_from_adj(rows):
    return [sum(1 << j for j, x in enumerate(row) if x) for row in rows]


def write(path, masks):
    edges = [(i, j) for j, row in enumerate(masks) for i in range(j) if row >> i & 1]
    Path(path).write_text(encode_graph6(len(masks), edges) + '\n')


def fail(message, code=1):
    print('FAIL', message)
    sys.exit(code)


def kcheck(masks, k, s, budget, name, tmp):
    path = Path(tmp) / f'{name}.g6'
    write(path, masks)
    status, output = run_checker('kj-sym', str(path), f'K{k}', f'K{s}')
    print(name, output, flush=True)
    if status != 'VALID':
        fail(f'{name} check ended with {status}')


def check_additions(G, extras, k, budget, tmp):
    """Check the red condition on all additional edges, including their interactions."""
    path = os.path.join(tmp, "common.g6")
    for i, j in extras:
        common = G[i] & G[j]
        vertices = [x for x in range(len(G)) if common >> x & 1]
        if len(vertices) < k - 2:
            continue
        write(path, glue.induced(G, vertices))
        # kcheck has a 1024 vertex limit. The second target is vacuous.
        exe = "kcheck" if len(vertices) <= 1024 else "kcheck_big"
        try:
            r = subprocess.run([os.path.join(HERE, exe), path, str(k-2), str(len(vertices)+1)],
                               capture_output=True, text=True, timeout=budget)
        except subprocess.TimeoutExpired:
            fail(f"extra edge {i},{j}: common neighbourhood check timed out", 2)
        if r.returncode == 1:
            fail(f"extra edge {i},{j} lies in a K{k}")
        if r.returncode or f"no K{k-2} in the graph" not in r.stdout:
            fail(f"extra edge {i},{j}: kcheck error {r.stderr}", 2)
    print(f"checked all {len(extras)} added edges in the final core", flush=True)


def main():
    if len(sys.argv) != 7:
        sys.exit(__doc__)
    path = sys.argv[1]
    k, n1, b, s, t = map(int, sys.argv[2:7])
    budget = 1800
    g = masks_from_adj(load_g6(path))
    N = len(g)
    m = N - n1 - b
    if k < 4 or min(s, t) < 2 or n1 < 1 or b < 1 or m < 2:
        fail(f"bad orders: k={k} s={s} t={t} n1={n1} b={b} m={m} (N={N})")
    core_mask, app_mask = (1 << n1) - 1, (1 << b) - 1
    G = glue.induced(g, list(range(n1)))
    H = glue.induced(g, list(range(n1, n1 + b)))

    # 1. the matching
    partner = {}
    for u in range(n1):
        row = (g[u] >> n1) & app_mask
        if row:
            if row & (row - 1):
                fail(f"core vertex {u} has {bin(row).count('1')} appendix neighbours")
            partner[u] = row.bit_length() - 1
    if len(set(partner.values())) != len(partner):
        fail("an appendix vertex has two core neighbours")
    # 2. the embeddings
    F, S, used = [], [], set()
    for i in range(m):
        x = g[n1 + b + i]
        cpart, apart = x & core_mask, (x >> n1) & app_mask
        hit = next((u for u in partner if u not in used and G[u] == cpart and H[partner[u]] == apart), None)
        if hit is None:
            fail(f"copy {i} matches no matched core/appendix pair")
        used.add(hit)
        F.append(hit)
        S.append(partner[hit])
    if len(used) != len(partner):
        fail(f"{len(partner) - len(used)} matching edges have no copy")
    M = glue.induced(G, F)
    if M != glue.induced(H, S):
        fail("G[F] != H[S]: the copies do not embed one common graph")
    # 3. the partition
    C = glue.induced(g, list(range(n1 + b, N)))
    part = [None] * m
    for root in range(m):
        if part[root] is not None:
            continue
        part[root], stack = 0, [root]
        while stack:
            x = stack.pop()
            for y in range(m):
                if (M[x] >> y) & 1:
                    want = part[x] ^ (0 if (C[x] >> y) & 1 else 1)
                    if part[y] is None:
                        part[y] = want
                        stack.append(y)
                    elif part[y] != want:
                        fail("copy edges admit no two-part split of M")
    if len(set(part)) == 1:  # all in one part: move one component (no M-edge crosses components)
        comp, stack = {0}, [0]
        while stack:
            x = stack.pop()
            for y in range(m):
                if (M[x] >> y) & 1 and y not in comp:
                    comp.add(y)
                    stack.append(y)
        if len(comp) == m:
            fail("M is connected and its copies form one part: W2 would be empty")
        for x in comp:
            part[x] = 1
    W1 = [x for x in range(m) if part[x] == 0]
    W2 = [x for x in range(m) if part[x] == 1]
    # 4. the hypothesis
    if not glue.hypothesis_ok(M, W1, W2, k):
        fail(f"Theorem 3 hypothesis fails for M ({m} vertices) with parts {len(W1)} + {len(W2)}")
    # 5. every adjacency
    if glue.glue(G, H, F, S, W1, W2) != g:
        fail("the witness differs from the XSR graph rebuilt from G, H, F, S, W1, W2")
    print(f"structure OK: core {n1} + appendix {b} + copies {m}, parts {len(W1)} + {len(W2)}", flush=True)
    # 6. the inputs
    with tempfile.TemporaryDirectory() as tmp:
        kcheck(H, k, t, budget, "appendix", tmp)
        kcheck(G, k, s, budget, "core", tmp)
    finish(path, N, k, s, t)


def finish(path, N, k, s, t):
    print(f"VERIFIED {path} {N + 1} K{k}/K{s + t - 1}", flush=True)


if __name__ == "__main__":
    main()
