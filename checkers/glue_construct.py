"""Gluing constructions used by the gluing-based records (shared by tools/glue_build.py and checkers/check_glue.py).

Graphs are lists of adjacency bitmasks.

hept4(H, C)
    Four copies of H at positions 1, 2, 5, 6 of the 7-cycle and three copies of the clique C at positions 0, 3, 4.
    (s, x) ~ (t, y) iff s, t are cycle neighbours and x = y, or s, t are not neighbours (equal, or at distance
    2 or 3) and xy is an edge of H. Vertex order: (1, x) for all x, then (2, x), (5, x), (6, x), then (0, c),
    (3, c), (4, c) for c in C in the given order. If H has no K_k (k >= 4), no independent p-set and C is a
    clique, the result has no K_(k+1) and no independent 2p-set (Lean: proofs/Hept4.lean,
    HeptGlue.glued_cliqueFree / glued_indep / ramsey_hept; written proof proofs/HEPT4_PROOF.md).

xsr(G, H, embG, embH, W1, W2)
    Xu, Shao and Radziszowski, SIAM J. Discrete Math. 25 (2011), Theorem 3 (DS1 2.3.h): G a (k,s)-graph, H a
    (k,t)-graph, M an induced subgraph of both (M's vertex j is embG[j] in G and embH[j] in H), V(M) = W1 + W2
    with no K_(k-1) in M[W_i + v] for any v outside W_i. Vertex order: G, then H, then W (M's vertices in index
    order). Edges: E(G), E(H), M's edges inside W1 and inside W2, w_i ~ N_G(embG[i]) and N_H(embH[i]), and
    embG[i] ~ embH[i] (as written in OpenEvolve propagation/glue.py).
"""


def paley(p):
    squares = {x * x % p for x in range(1, p)}
    return [sum(1 << j for j in range(p) if j != i and (j - i) % p in squares) for i in range(p)]


def circulant(n, dists):
    """Circulant on Z_n with x ~ y iff x - y or y - x is in dists."""
    D = {d % n for d in dists} | {(-d) % n for d in dists}
    D.discard(0)
    return [sum(1 << y for y in range(n) if (y - x) % n in D) for x in range(n)]


def mathon(p):
    """Shearer's and Mathon's doubling of the Paley graph Q_p (p = 1 mod 4 prime; DS1 2.3.j [Math, She2]): vertices
    are the 2(p + 1) classes of nonzero vectors (a, b) in F_p^2 modulo the nonzero squares; [a, b] ~ [c, d] when
    bc - ad is a nonzero square or zero. If Q_p has no K_k this is a (k+1, k+1)-graph (records check it)."""
    sq = {x * x % p for x in range(1, p)}
    reps, seen = [], set()
    for a in range(p):
        for b in range(p):
            if (a, b) == (0, 0) or (a, b) in seen:
                continue
            reps.append((a, b))
            for s in sq:
                seen.add((a * s % p, b * s % p))
    n = len(reps)
    A = [0] * n
    for i, (a, b) in enumerate(reps):
        for j in range(i + 1, n):
            c, d = reps[j]
            t = (b * c - a * d) % p
            if t == 0 or t in sq:
                A[i] |= 1 << j
                A[j] |= 1 << i
    return A


def xxer(G):
    """Xu, Xie, Exoo and Radziszowski, Electron. J. Combin. 11 (2004) #R35, Theorem 9 (DS1 2.3.i), as described in
    leaps-in-bounds' ramsey-7-11-lower-405 certificate: four copies U1..U4 of G, each with the edges of G; between
    U1 or U2 and U3 or U4, (i, x) ~ (i', y) when x = y or xy is an edge of G; between U1 and U2 and between U3 and U4,
    (i, x) ~ (i', y) when x != y. From a (k, l-1)-graph on n vertices this gives a (2k-1, l)-graph on 4n vertices.
    Vertex (i, x) is i * n + x."""
    n = len(G)
    A = [0] * (4 * n)
    for i in range(4):
        for j in range(4):
            for x in range(n):
                m = 0
                for y in range(n):
                    if i == j:
                        hit = G[x] >> y & 1
                    elif (i < 2) != (j < 2):
                        hit = x == y or G[x] >> y & 1
                    else:
                        hit = x != y
                    if hit:
                        m |= 1 << (j * n + y)
                A[i * n + x] |= m
    return A


def complement_of(A):
    n = len(A)
    full = (1 << n) - 1
    return [(~A[v]) & full & ~(1 << v) for v in range(n)]


def load_input(spec, root):
    """Input graph from a spec:
      paley:P             the Paley graph on Z_P
      circulant:N:d1,d2,..  circulant on Z_N with distances d1, d2, ... (and their negatives)
      mathon:P            the doubling of Q_P (see mathon())
      xxer:SPEC           the four-copy construction of XXER Theorem 9 applied to SPEC
      complement:SPEC     the complement of SPEC
      PATH                a graph file in the repository (graph6 or 0/1 matrix)"""
    import os
    from graph_io import load_graph
    if spec.startswith("complement:"):
        return complement_of(load_input(spec[len("complement:"):], root))
    if spec.startswith("xxer:"):
        return xxer(load_input(spec[len("xxer:"):], root))
    if spec.startswith("paley:"):
        return paley(int(spec.split(":")[1]))
    if spec.startswith("mathon:"):
        return mathon(int(spec.split(":")[1]))
    if spec.startswith("circulant:"):
        _, n, ds = spec.split(":")
        return circulant(int(n), [int(d) for d in ds.split(",")])
    n, edges = load_graph(os.path.join(root, spec))
    return masks_from_edges(n, edges)


def complete(m):
    full = (1 << m) - 1
    return [full & ~(1 << v) for v in range(m)]


HEPT_H = (1, 2, 5, 6)
HEPT_C = (0, 3, 4)


def hept4(H, C):
    n = len(H)
    verts = [(s, x) for s in HEPT_H for x in range(n)] + [(s, c) for s in HEPT_C for c in C]
    F = [0] * len(verts)
    for i, (s, x) in enumerate(verts):
        m = 0
        for j, (t, y) in enumerate(verts):
            if i == j:
                continue
            d = (t - s) % 7
            if d in (1, 6):
                if x == y:
                    m |= 1 << j
            elif H[x] >> y & 1:
                m |= 1 << j
        F[i] = m
    return F


def xsr(G, H, embG, embH, W1, W2):
    p, q, m = len(G), len(H), len(embG)
    F = [0] * (p + q + m)

    def edge(a, b):
        F[a] |= 1 << b
        F[b] |= 1 << a

    for a in range(p):
        for b in range(a + 1, p):
            if G[a] >> b & 1:
                edge(a, b)
    for a in range(q):
        for b in range(a + 1, q):
            if H[a] >> b & 1:
                edge(p + a, p + b)
    part = {j: 0 for j in W1}
    part.update({j: 1 for j in W2})
    for i in range(m):
        for j in range(i + 1, m):
            if part[i] == part[j] and G[embG[i]] >> embG[j] & 1:
                edge(p + q + i, p + q + j)
    for i in range(m):
        ui, vi, wi = embG[i], embH[i], p + q + i
        for j in range(p):
            if j != ui and G[ui] >> j & 1:
                edge(wi, j)
        for j in range(q):
            if j != vi and H[vi] >> j & 1:
                edge(wi, p + j)
        edge(ui, p + vi)
    return F


def masks_from_edges(n, edges):
    A = [0] * n
    for a, b in edges:
        A[a] |= 1 << b
        A[b] |= 1 << a
    return A
