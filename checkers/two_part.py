def cliques(masks, r, cand=None):
    """All r-cliques (as sorted tuples) of the graph, optionally inside the vertex set `cand` (a bitmask)."""
    n = len(masks)
    cand = (1 << n) - 1 if cand is None else cand
    out = []

    def rec(prefix, c, need):
        if need == 0:
            out.append(tuple(prefix))
            return
        while c:
            v = (c & -c).bit_length() - 1
            c &= c - 1
            rec(prefix + [v], c & masks[v], need - 1)

    rec([], cand, r)
    return out


def hypothesis_ok(masks_M, W1, W2, k):
    """Exact check of XSR Thm 3's condition on M (vertices 0..m-1) and the partition W1, W2."""
    if k < 4 or not W1 or not W2 or set(W1) & set(W2) or set(W1) | set(W2) != set(range(len(masks_M))):
        return False
    for Wi, Wo in ((W1, W2), (W2, W1)):
        wi = sum(1 << x for x in Wi)
        if cliques(masks_M, k - 1, wi):
            return False
        for v in Wo:
            sub = wi | (1 << v)
            if any(True for _ in cliques_through(masks_M, v, sub, k - 1)):
                return False
    return True


def cliques_through(masks, v, cand, r):
    """r-cliques containing v inside cand."""
    for rest in cliques(masks, r - 1, cand & masks[v]):
        yield (v,) + rest


def glue(G, H, embG, embH, W1, W2):
    """Masks of F (XSR Thm 3). embG[j], embH[j]: the vertex of G / H playing M's vertex j; W1, W2 partition
    range(len(embG)). Vertex order of F: G's vertices, then H's, then W (M's vertices in index order)."""
    p, q, m = len(G), len(H), len(embG)
    n = p + q + m
    F = [0] * n

    def edge(a, b):
        F[a] |= 1 << b
        F[b] |= 1 << a

    for a in range(p):
        for b in range(a + 1, p):
            if (G[a] >> b) & 1:
                edge(a, b)
    for a in range(q):
        for b in range(a + 1, q):
            if (H[a] >> b) & 1:
                edge(p + a, p + b)
    part = {j: 0 for j in W1}
    part.update({j: 1 for j in W2})
    for i in range(m):
        for j in range(i + 1, m):
            if part[i] == part[j] and (G[embG[i]] >> embG[j]) & 1:
                edge(p + q + i, p + q + j)
    for i in range(m):
        ui, vi, wi = embG[i], embH[i], p + q + i
        for j in range(p):
            if j != ui and (G[ui] >> j) & 1:
                edge(wi, j)
        for j in range(q):
            if j != vi and (H[vi] >> j) & 1:
                edge(wi, p + j)
        edge(ui, p + vi)
    return F


def induced(masks, S):
    pos = {v: i for i, v in enumerate(S)}
    return [sum(1 << pos[u] for u in S if (masks[v] >> u) & 1) for v in S]
