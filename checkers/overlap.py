"""Check a two-copy (7,13) witness with a partially retained shared graph.
Uses only Python's standard library and no solver or search-engine code.
"""
import sys
from pathlib import Path
from collections import Counter


def require(test, detail):
    if not test:
        raise ValueError(detail)


def read(path):
    data = Path(path).read_bytes().strip()
    require(data[:1] == b'~' and all(63 <= c <= 126 for c in data), "graph6 format")
    n = sum((data[j] - 63) << (6*(3-j)) for j in range(1, 4))
    require(513 <= n <= 612 and len(data) == 4+(n*(n-1)//2+5)//6, "order or length")
    rows = [0]*n
    k = 0
    for j in range(n):
        for i in range(j):
            if (data[4+k//6]-63) & (32 >> (k%6)):
                rows[i] |= 1 << j
                rows[j] |= 1 << i
            k += 1
    return rows


def vertices(bits):
    while bits:
        b = bits & -bits
        bits ^= b
        yield b.bit_length()-1


def clique(rows, candidates, k):
    if k == 0:
        return True
    while candidates.bit_count() >= k:
        v = candidates.bit_length()-1
        candidates ^= 1 << v
        if clique(rows, candidates & rows[v], k-1):
            return True
    return False


def verify(path):
    g = read(path)
    d, n = 204, len(g)
    m = n-2*d
    full = (1 << n)-1
    base = (1 << d)-1
    H = [row & base for row in g[:d]]
    require(len(set(H)) == d, "base rows must be distinct")
    require(not clique(H, base, 7), "base K7")
    require(not clique([base ^ row ^ (1<<i) for i,row in enumerate(H)], base, 7),
            "base independent 7-set")
    M = [H.index(row & base) for row in g[2*d:]]
    require(len(set(M)) == m, "repeated shared label")
    for i in range(d):
        require((g[d+i] >> d) & base == H[i], "second copy")
        require((g[i] >> d) & base == ((1 << i) if i in M else 0), "matching")
    W = [row >> (2*d) for row in g[2*d:]]
    induced = []
    for i,x in enumerate(M):
        require((g[2*d+i] >> d) & base == H[x], "shared-to-second edges")
        neighbors = sum(1 << j for j,y in enumerate(M) if H[x] >> y & 1)
        require(not W[i] & ~neighbors, "shared non-base edge")
        induced.append(neighbors)
    # A red K7 meeting both copies must use a matched pair and five
    # mutually adjacent shared neighbors. All others project to H.
    for neighbors in induced:
        require(not clique(W, neighbors, 5), "K7 through matching")
    print(n, "base, wiring and K7 checks passed", flush=True)

    # An independent 13-set requires an odd cycle in the base graph
    # induced on its shared labels. A shortest one is chordless.
    complement = [full ^ row ^ (1<<i) for i,row in enumerate(g)]
    missing = [a ^ b for a,b in zip(induced, W)]
    tested = Counter()

    def path_search(chain, allowed):
        first, last = chain[0], chain[-1]
        for v in vertices(allowed & missing[last]):
            if len(chain) >= 2 and induced[first] >> v & 1:
                if len(chain)%2 or v < chain[1] or not (missing[first] >> v & 1):
                    continue
                cycle = chain + [v]
                tested[len(cycle)] += 1
                pool = full
                for u in cycle:
                    pool &= complement[2*d+u]
                require(not clique(complement, pool, 13-len(cycle)),
                        ("independent 13-set through shared cycle", cycle))
            elif len(chain) < 12:
                # Later vertices may touch the first vertex only to close
                # the cycle. They must avoid every other earlier vertex.
                keep = allowed & ~(1<<v)
                if len(chain) > 1:
                    keep &= ~induced[last]
                path_search(chain+[v], keep)

    for i in range(m):
        path_search([i], (1<<m) - (2<<i))
    print(n, "no independent 13-set, cycles by length", dict(sorted(tested.items())))


if __name__ == "__main__":
    for filename in sys.argv[1:]:
        verify(filename)
