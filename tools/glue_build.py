#!/usr/bin/env python3
"""Build the witness of a gluing-based record from its input graph and print the construction spec stored in
records.json (checkers/check_glue.py rebuilds the witness from the same spec and compares it edge for edge).

  python tools/glue_build.py hept4 --input bases/H204c.g6 --clique-size 6 --out /tmp/K8_K14_n834.g6
  python tools/glue_build.py hept4 --input paley:281 --clique-size 7 --out /tmp/K9_K16_n1145.g6
  python tools/glue_build.py xsr-clique --input paley:797 --clique-size 9 --split 4 --out /tmp/K10_K11_n815.g6
  python tools/glue_build.py xxer --input graphs/K4_K19_n252.g6 --out /tmp/K7_K20_n1008.g6

--input is a graph file (graph6 or 0/1 matrix) or paley:P (the Paley graph on Z_P). The clique is the
lexicographically first clique of the given size (vertices in increasing order). xsr-clique glues the input G with
H = K_m along M = that m-clique, split into its first --split vertices and the rest.
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "checkers"))
from glue_construct import complete, hept4, masks_from_edges, paley, xsr, xxer
from glue_construct import load_input as _load_input  # noqa: E402
from graph_io import encode_graph6, load_graph  # noqa: E402


def load_input(spec):
    return _load_input(spec, ROOT)


def first_clique(A, size):
    n = len(A)

    def rec(chosen, cand):
        if len(chosen) == size:
            return chosen
        while cand:
            v = (cand & -cand).bit_length() - 1
            cand &= ~(1 << v)
            if bin(cand & A[v]).count("1") + len(chosen) + 1 >= size:
                r = rec(chosen + [v], cand & A[v])
                if r:
                    return r
        return None

    r = rec([], (1 << n) - 1)
    if r is None:
        sys.exit(f"no clique of size {size}")
    return r


def write(F, path):
    n = len(F)
    edges = [(a, b) for a in range(n) for b in range(a + 1, n) if F[a] >> b & 1]
    with open(path, "w") as f:
        f.write(encode_graph6(n, edges) + "\n")
    return n, len(edges)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rule", choices=["hept4", "xsr-clique", "xxer"])
    ap.add_argument("--input", required=True)
    ap.add_argument("--clique-size", type=int)
    ap.add_argument("--split", type=int)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    G = load_input(a.input)
    if a.rule == "xxer":
        F = xxer(G)
        spec = {"rule": "xxer", "input": a.input}
        n, e = write(F, a.out)
        print(json.dumps(spec))
        print(f"# {n} vertices, {e} edges -> {a.out}", file=sys.stderr)
        return
    if a.clique_size is None:
        sys.exit("--clique-size is required for this rule")
    C = first_clique(G, a.clique_size)
    if a.rule == "hept4":
        F = hept4(G, C)
        spec = {"rule": "hept4", "input": a.input, "clique": C}
    else:
        m = a.clique_size
        F = xsr(G, complete(m), C, list(range(m)), list(range(a.split)), list(range(a.split, m)))
        spec = {"rule": "xsr-clique", "input": a.input, "clique": C, "split": a.split}
    n, e = write(F, a.out)
    print(json.dumps(spec))
    print(f"# {n} vertices, {e} edges -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
