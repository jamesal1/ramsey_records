"""Encode a labelled Cayley witness for independent.cpp. Requires NumPy and NetworkX."""
import hashlib
import json
import sys
from pathlib import Path

import networkx as nx
import numpy as np


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def action(n, gens):
    identity = np.arange(n)
    seen = {0: identity}
    todo = [identity]
    while todo:
        p = todo.pop()
        for g in gens:
            q = p[g]
            if q[0] in seen:
                assert np.array_equal(seen[q[0]], q)
            else:
                todo.append(q)
                seen[q[0]] = q
    return np.array([seen[i] for i in range(n)])


def encode(path, record, k):
    graph = nx.read_graph6(path)
    n = len(graph)
    adj = nx.to_numpy_array(graph, dtype=int)
    assert record["n"] == n and record["k"] == k
    assert record["sha256"] == sha(path) and record["status"] == "proved"
    assert not adj.diagonal().any() and not (adj * (adj @ adj)).any()
    assert np.all(adj.sum(1) == len(record["s"]))
    assert set(np.flatnonzero(adj[0])) == set(record["s"])
    t = action(n, record["generators"])
    assert all(set(np.flatnonzero(adj[i])) == set(t[i, record["s"]]) for i in range(n))
    sub = record["subgroup"]
    assert sorted(set(sub)) == sorted(sub) and 0 in sub and len(sub) * record["index"] == n
    assert set(t[np.ix_(sub, sub)].flat) == set(sub)
    # Different vertex order from the discovery engine. The C++ program verifies
    # the block partition and the action, including closure under composition.
    b = len(sub)
    order = [0] + sorted(set(sub) - {0}, reverse=True) + sorted(set(range(n)) - set(sub))
    inv = np.argsort(order)
    move = inv[t[t.argmin(axis=1)[order]][:, order]]
    lines = [f"{n} {b} {k}"]
    lines.extend("".join(map(str, row)) for row in adj[np.ix_(order, order)])
    lines.extend(" ".join(map(str, row)) for row in move)
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O. Input validation requires assertions.")
    graph = Path(sys.argv[1])
    logs = Path(__file__).resolve().parents[1] / "verification"
    record = json.loads((logs / (graph.stem + ".action.json")).read_text())
    replay = json.loads((logs / (graph.stem + ".replay.json")).read_text())
    assert graph.stem == f"K3_K{record['k']}_n{record['n']}"
    data = encode(graph, record, record["k"])
    assert hashlib.sha256(data.encode()).hexdigest() == replay["input_sha256"]
    sys.stdout.write(data)
