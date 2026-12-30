"""Check an independent-set transfer from a published triangle-free parent.

Supply the parent and child graph6 files, their blue targets, the child's
red target (K3 or J4), and the parent vertices that were replaced. The
survivors keep their relative order. The parent's bound is a prerequisite.
"""
import sys
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

from ordered.check import decode


def vertices(mask):
    while mask:
        v = mask.bit_length() - 1
        yield v
        mask ^= 1 << v


def verify(parent, child, old_t, new_t, red, deleted):
    if not __debug__:
        raise ValueError("Enable assertions")
    h = decode(parent)
    g = decode(child)
    assert red in ("K3", "J4") and new_t >= old_t >= 2
    assert len(set(deleted)) == len(deleted) and set(deleted) <= set(range(len(h)))
    # A diamond has a central edge with at least two common neighbours.
    for v, row in enumerate(g):
        for w in vertices(row):
            assert (row & g[w]).bit_count() <= int(red == "J4")
    keep = [v for v in range(len(h)) if v not in deleted]
    m = len(keep)
    assert m < len(g)
    contacts = {}
    for i, v in enumerate(keep):
        assert all((g[i] >> j & 1) == (h[v] >> w & 1) for j, w in enumerate(keep))
        typ = sum((h[v] >> w & 1) << j for j, w in enumerate(deleted))
        row = g[i] >> m
        assert contacts.setdefault(typ, row) == row
    contacts.pop(0, None)
    block = [row >> m for row in g[m:]]
    old = [sum((h[v] >> w & 1) << j for j, w in enumerate(deleted)) for v in deleted]

    @lru_cache(maxsize=250000)
    def alpha(pool):
        if not pool:
            return 0
        v = pool.bit_length() - 1
        rest = pool ^ (1 << v)
        return max(alpha(rest), 1 + alpha(rest & ~block[v]))

    # Fix the types used by the surviving part of an independent set.
    # The block part avoids their contacts. On the old side, any independent
    # subset of deleted vertices outside their union can be put back.
    # Test even type combinations that cannot occur together.
    states = {(0, 0)}
    for typ, row in contacts.items():
        states |= {(used | typ, hit | row) for used, hit in states}
    for used, hit in states:
        credit = max(s.bit_count() for s in range(1 << len(old))
                     if not used & s and all(not old[v] & s for v in vertices(s)))
        assert alpha(((1 << len(block)) - 1) & ~hit) <= new_t - old_t + credit
    print("Parent SHA256", sha256(parent).hexdigest())
    print("Assuming parent independence at most", old_t - 1)
    print("Block order", len(block), "contact types", len(contacts), "union pairs", len(states))
    print("PASS", len(g), red, "K" + str(new_t), sha256(child).hexdigest())


if __name__ == "__main__":
    p, q, a, b, red, *points = sys.argv[1:]
    verify(Path(p).read_bytes(), Path(q).read_bytes(), int(a), int(b), red, list(map(int, points)))
