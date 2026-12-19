#!/usr/bin/env python3
"""check_glue.py: structural checker for gluing-based records.

A gluing-based witness is built by a proved construction from smaller input graphs. This checker:
  1. rebuilds the input graph(s) named in the record's construction spec (a file in this repository, or a Paley graph
     computed here) and checks the clique the construction uses;
  2. for rules with a fixed vertex order (hept4, xsr-clique), rebuilds the witness and requires it to be identical, edge
     for edge; for clique attachments (attach) it checks the witness's structure vertex by vertex;
  3. checks every hypothesis of the theorem on the inputs with check_kj.py (kcheck.c / jcheck.c), using the inputs'
     automorphisms (nauty) when available; for the xxer rule an input that is the graph file of a record in this
     repository (hash matching records.json, verified there with check_kj.py or check_thin.c) is not searched again;
  4. reports VALID only if all of that holds. The conclusion then follows from the theorem named in the output:
       twins       Mitchell twin-partition gluing (proofs/TWINS.md)
       hept4       four copies of H plus three copies of a clique on the 7-cycle: R(k+1, 2p) > 4|H| + 3|C|
                   (Lean: proofs/Hept4.lean, HeptGlue.ramsey_hept; written proof proofs/HEPT4_PROOF.md)
       xsr-clique  Xu-Shao-Radziszowski 2011 Theorem 3 (DS1 2.3.h) with H = M = K_(k-1)
       xsr         the same construction with one part (W2 empty): G a (k,s)-graph, H a (k,t)-graph, M induced in both
                   with no K_(k-1) gives a (k, s+t-1)-graph on |G| + |H| + |M| vertices (written proof
                   proofs/XSR_ONE_PART_PROOF.md)
       attach      clique attachment (Lean: CliqueAttach.ramsey_attach in the OpenEvolve repository)
       xxer        four copies of a (k, l-1)-graph: R(2k-1, l) > 4|G| for l >= 5 (Xu, Xie, Exoo and Radziszowski 2004,
                   Theorem 9; DS1 2.3.i; written proof proofs/XXER4_PROOF.md)
So this check is only as strong as those theorems; the record pages say which theorem each record uses.

Usage: python check_glue.py WITNESS A B --spec JSON [--jobs J]
Exit status 0 with "result: VALID", 1 with "result: INVALID", 2 on errors.
"""
import argparse
import itertools
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from glue_construct import complete, hept4, masks_from_edges, paley, xsr, xxer
from glue_construct import load_input as _load_input  # noqa: E402
from graph_io import encode_graph6, load_graph, parse_forbidden  # noqa: E402


class Fail(Exception):
    pass


def load_input(spec):
    return _load_input(spec, ROOT)


def is_clique(A, C):
    return len(set(C)) == len(C) and all(A[x] >> y & 1 for x, y in itertools.combinations(C, 2))


def write_g6(A, path):
    n = len(A)
    with open(path, "w") as f:
        f.write(encode_graph6(n, [(a, b) for a in range(n) for b in range(a + 1, n) if A[a] >> b & 1]) + "\n")


def kj(A, a, b, jobs, label, tmp):
    """check_kj.py on graph A for (a, b): no a in A, no b in its complement. Uses automorphisms if nauty is there."""
    path = os.path.join(tmp, label + ".g6")
    write_g6(A, path)
    cmd = [sys.executable, os.path.join(HERE, "check_kj.py"), path, a, b, "--jobs", str(jobs),
           "--bin", os.path.join(ROOT, "build")]
    try:
        from common import _dreadnaut, automorphism_file  # noqa: E402
        if _dreadnaut():
            cmd += ["--auts", automorphism_file(path)]
    except Exception:  # noqa: BLE001  (no nauty: plain search)
        pass
    r = subprocess.run(cmd, capture_output=True, text=True)
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    print(f"  {label}: check_kj.py {a} {b}: {tail}")
    if r.returncode != 0 or "result: VALID" not in r.stdout:
        raise Fail(f"{label} is not a ({a}, {b})-graph:\n{r.stdout[-2000:]}{r.stderr[-2000:]}")


def rank(spec):
    kind, size = parse_forbidden(spec)
    return 2 * int(size) - (1 if kind == "J" else 0)


def input_record(path, a, b):
    """If PATH is the graph file of a record in this repository that already proves the input is an (a, b)-graph,
    return that record. Conditions: the file's sha256 matches records.json; the record's cell implies (a, b) (it avoids
    subgraphs of a and of b); and its own verification, run with check_kj.py or check_thin.c, was VALID. Records
    checked only with the retired check.c are not reused."""
    import hashlib
    try:
        records = json.load(open(os.path.join(ROOT, "records.json")))
    except OSError:
        return None
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        return None
    digest = hashlib.sha256(open(full, "rb").read()).hexdigest()
    for r in records:
        f = r["files"]["graph6"]
        if f["path"] != path or f["sha256"] != digest:
            continue
        if rank(r["g_avoids"]) > rank(a) or rank(r["complement_avoids"]) > rank(b):
            return None
        ver = r.get("verification") or []
        if ver and all(v["result"] == "VALID" for v in ver) and any(
                v["checker"].startswith(("checkers/check_kj.py", "checkers/check_thin.c")) for v in ver):
            return r
    return None


def kj_input(spec_input, G, a, b, jobs, label, tmp):
    """The input hypothesis: G is an (a, b)-graph. Reuses a published record's verification when the input is that
    record's graph file; otherwise runs check_kj.py."""
    r = input_record(spec_input, a, b)
    if r is not None:
        logs = ", ".join(f"{v['checker']} {v['result']} ({v['log']})" for v in r["verification"])
        print(f"  {label}: the graph of record {r['id']} (sha256 matches records.json), which avoids "
              f"{r['g_avoids']} and {r['complement_avoids']}, hence {a} and {b}; verified there: {logs}")
        return
    kj(G, a, b, jobs, label, tmp)


def same_graph(W, F, what):
    if len(W) != len(F):
        raise Fail(f"{what}: {len(W)} vertices, the construction has {len(F)}")
    if W != F:
        bad = next(i for i in range(len(W)) if W[i] != F[i])
        raise Fail(f"{what}: the witness differs from the construction at vertex {bad}")
    print(f"  the witness is exactly the construction ({len(W)} vertices)")


def check_hept4(W, a, b, spec, jobs, tmp):
    (ea, ka), (eb, kb) = parse_forbidden(a), parse_forbidden(b)
    if ea != "K" or eb != "K" or kb % 2:
        raise Fail("hept4 proves R(K_(k+1), K_2p)")
    k, p = int(ka) - 1, int(kb) // 2
    if k < 4 or p < 2:
        raise Fail("hept4 needs k >= 4 and p >= 2")
    H = load_input(spec["input"])
    C = spec["clique"]
    if not is_clique(H, C):
        raise Fail("the construction's vertex set C is not a clique of the input")
    print(f"  input {spec['input']}: {len(H)} vertices, clique of size {len(C)}")
    same_graph(W, hept4(H, C), "hept4")
    kj(H, f"K{k}", f"K{p}", jobs, "input", tmp)
    print(f"  theorem: H has no K{k} and no independent {p}-set and C is a clique, so the glued graph has no "
          f"K{k + 1} and no independent {2 * p}-set (Lean HeptGlue.glued_cliqueFree, HeptGlue.glued_indep)")


def check_xsr(W, a, b, spec, jobs, tmp):
    (ea, ka), (eb, kb) = parse_forbidden(a), parse_forbidden(b)
    if ea != "K" or eb != "K":
        raise Fail("xsr-clique proves R(K_k, K_(s+1))")
    k, s = int(ka), int(kb) - 1
    G = load_input(spec["input"])
    C, w1 = spec["clique"], spec["split"]
    m = len(C)
    if m != k - 1 or not is_clique(G, C):
        raise Fail(f"M must be a {k - 1}-clique of the input")
    W1, W2 = list(range(w1)), list(range(w1, m))
    # XSR Thm 3 hypothesis for a clique M: no K_(k-1) in M[W_i + v] for v outside W_i, i.e. |W_i| <= k - 3
    if k < 4 or not W1 or not W2 or len(W1) > k - 3 or len(W2) > k - 3:
        raise Fail("the split of M violates Theorem 3's hypothesis (both parts nonempty, at most k - 3 vertices)")
    print(f"  input {spec['input']}: {len(G)} vertices; H = M = K{m}, parts of {len(W1)} and {len(W2)}")
    same_graph(W, xsr(G, complete(m), C, list(range(m)), W1, W2), "xsr")
    kj(G, f"K{k}", f"K{s}", jobs, "input G", tmp)
    print(f"  theorem: G is a ({k},{s})-graph and H = K{m} a ({k},2)-graph sharing M = K{m} with a valid split, so the "
          f"glued graph has no K{k} and no independent {s + 1}-set (Xu-Shao-Radziszowski 2011, Theorem 3)")


def omega(A, vs):
    """Clique number of A restricted to the vertex list vs (small M only)."""
    best = 0

    def rec(size, P):
        nonlocal best
        best = max(best, size)
        for i, v in enumerate(P):
            if size + len(P) - i <= best:
                return
            rec(size + 1, [u for u in P[i + 1:] if A[v] >> u & 1])
    rec(0, list(vs))
    return best


def check_xsr_one_part(W, a, b, spec, jobs, tmp):
    (ea, ka), (eb, kb) = parse_forbidden(a), parse_forbidden(b)
    if ea != "K" or eb != "K":
        raise Fail("xsr proves R(K_k, K_(s+t-1))")
    k, s, t = int(ka), spec["s"], spec["t"]
    if s + t - 1 != int(kb) or s < 2 or t < 2:
        raise Fail(f"the inputs give R(K{k}, K{s + t - 1}), not R({a}, {b})")
    G, H = load_input(spec["G"]), load_input(spec["H"])
    embG, embH = spec["embG"], spec["embH"]
    m = len(embG)
    if len(embH) != m or len(set(embG)) != m or len(set(embH)) != m:
        raise Fail("the embeddings of M must be injective and of equal length")
    for i in range(m):
        for j in range(i + 1, m):
            if (G[embG[i]] >> embG[j] & 1) != (H[embH[i]] >> embH[j] & 1):
                raise Fail(f"M is not the same induced subgraph of G and H (pair {i}, {j})")
    w = omega(G, embG)
    if w > k - 2:
        raise Fail(f"M has a K{w}; the construction needs no K{k - 1} in M")
    print(f"  inputs {spec['G']} ({len(G)} vertices) and {spec['H']} ({len(H)} vertices); M on {m} vertices, "
          f"induced identically in both, clique number {w} <= {k - 2}")
    same_graph(W, xsr(G, H, embG, embH, list(range(m)), []), "xsr")
    kj(G, f"K{k}", f"K{s}", jobs, "input G", tmp)
    kj(H, f"K{k}", f"K{t}", jobs, "input H", tmp)
    print(f"  theorem: G is a ({k},{s})-graph, H a ({k},{t})-graph and M has no K{k - 1}, so the glued graph has no K{k} "
          f"and no independent {s + t - 1}-set (proofs/XSR_ONE_PART_PROOF.md)")


def check_attach(W, a, b, spec, jobs, tmp):
    (ea, ka), (eb, kb) = parse_forbidden(a), parse_forbidden(b)
    if ea != "K" or eb != "K":
        raise Fail("attach proves R(K_s, K_(t+1))")
    s, t = int(ka), int(kb) - 1
    r = s - 1
    n = spec["base_n"]
    if len(W) != n + 2 * r:
        raise Fail(f"expected {n} + {2 * r} vertices")
    base = [W[v] & ((1 << n) - 1) for v in range(n)]
    new = list(range(n, n + 2 * r))
    T = [x for x in new if bin(W[x] & ((1 << n) - 1)).count("1") == 1]
    Cl = [x for x in new if x not in T]
    if len(T) != r:
        raise Fail("could not identify the clique vertices t_i")
    V = [(W[x] & ((1 << n) - 1)).bit_length() - 1 for x in T]
    if not is_clique(base, V) or len(set(V)) != r:
        raise Fail("the t_i are not attached to an (s-1)-clique of the base")
    Tm = sum(1 << x for x in T)
    for i, x in enumerate(T):
        if W[x] & Tm != Tm & ~(1 << x):
            raise Fail("the t_i do not form a clique")
    for c in Cl:
        if W[c] & sum(1 << y for y in Cl):
            raise Fail("the clones are not independent")
        nb = W[c] & ((1 << n) - 1)
        match = [i for i, v in enumerate(V) if base[v] == nb]
        if len(match) != 1:
            raise Fail("a clone does not copy exactly one clique vertex's base neighbourhood")
        i = match[0]
        if W[c] & Tm != Tm & ~(1 << T[i]):
            raise Fail("clone c_i is not joined to exactly the t_j with j != i")
    print(f"  structure: base on {n} vertices, clique {V}, {r} clique vertices and {r} clones as in the construction")
    kj(base, f"K{s}", f"K{t}", jobs, "base", tmp)
    full = (1 << n) - 1
    comp = [(~base[v]) & full & ~(1 << v) for v in range(n)]
    for size in range(3, r + 1):
        for sub in itertools.combinations(V, size):
            U = full
            for v in sub:
                U &= comp[v] & ~(1 << v)
            idx = [v for v in range(n) if U >> v & 1]
            limit = t - size  # need alpha <= t - |C'|, i.e. no independent (t - |C'| + 1)-set
            if limit < 0:
                raise Fail(f"sub-clique {list(sub)} is too large for the column")
            if len(idx) <= limit:
                continue
            if limit <= 1:  # alpha <= 1 (a clique) or 0 (empty) needed: check directly
                if limit == 0 or not is_clique(base, idx):
                    raise Fail(f"common non-neighbours of {list(sub)} have an independent {limit + 1}-set")
                continue
            pos = {v: i for i, v in enumerate(idx)}
            S = [sum(1 << pos[u] for u in idx if base[v] >> u & 1) for v in idx]
            kj(S, "K%d" % max(3, len(idx) + 1), "K%d" % (limit + 1), jobs, f"common non-neighbours of {list(sub)}", tmp)
    print(f"  theorem: base is a ({s},{t})-graph and every sub-clique condition holds, so the attached graph has no "
          f"K{s} and no independent {t + 1}-set (Lean CliqueAttach.ramsey_attach)")


def check_xxer(W, a, b, spec, jobs, tmp):
    (ea, ka), (eb, kb) = parse_forbidden(a), parse_forbidden(b)
    ka, kb = int(ka), int(kb)
    if ea != "K" or eb != "K" or ka % 2 == 0:
        raise Fail("xxer proves R(K_(2k-1), K_l)")
    k, l = (ka + 1) // 2, kb
    if k < 2 or l < 5:
        raise Fail("xxer needs k >= 2 and l >= 5")
    G = load_input(spec["input"])
    print(f"  input {spec['input']}: {len(G)} vertices")
    same_graph(W, xxer(G), "xxer")
    kj_input(spec["input"], G, f"K{k}", f"K{l - 1}", jobs, "input", tmp)
    print(f"  theorem: G has no K{k} and no independent {l - 1}-set and l >= 5, so the four-copy graph has no "
          f"K{2 * k - 1} and no independent {l}-set (Xu, Xie, Exoo and Radziszowski 2004, Theorem 9; "
          f"proofs/XXER4_PROOF.md)")


def check_twins(W, a, b, spec, jobs, tmp):
    """Mitchell, doi:10.5281/zenodo.25281523. Recover the twins from the witness."""
    (ea, k), (eb, t) = parse_forbidden(a), parse_forbidden(b)
    k, t = int(k), int(t)
    n, m = spec["base"], spec["twins"]
    if ea != "K" or eb != "K" or t != k + 2 or not (0 < m <= n < n + m < len(W)):
        raise Fail("expected a (k,k) base, m copies and a (k,3) appendix")
    mask = (1 << n) - 1
    G = [row & mask for row in W[:n]]
    try:
        S = [G.index(row & mask) for row in W[n:n + m]]
    except ValueError:
        raise Fail("a twin does not copy a base vertex")
    if len(set(S)) != m:
        raise Fail("repeated original")
    for i, u in enumerate(S):
        for j, v in enumerate(S):
            if ((W[n + i] >> (n + j)) ^ (G[u] >> v)) & 1:
                raise Fail("incorrect twin adjacency")
    if any(W[u] >> (n + m) for u in set(range(n)) - set(S)):
        raise Fail("unmatched base vertex sees the appendix")
    if any(not any(G[u] >> v & 1 for u, v in itertools.combinations(triple, 2))
           for triple in itertools.combinations(S, 3)):
        raise Fail("three independent originals")
    H = list(range(n + m, len(W)))
    missing = []
    for i, u in enumerate(S):
        if (W[u] & W[n + i]) >> (n + m):
            raise Fail("overlapping cross neighbourhoods")
        misses = [h for h in H if not (W[u] | W[n + i]) >> h & 1]
        if not is_clique(W, misses):
            raise Fail("uncovered appendix vertices do not form a clique")
        missing.append(misses)
    for h in H:
        if not is_clique(W, [S[i] for i in range(m) if h in missing[i]]):
            raise Fail("uncovered originals do not form a clique")

    def induced(ids):
        return [sum(1 << i for i, v in enumerate(ids) if W[u] >> v & 1) for u in ids]

    core = S + list(range(n, len(W)))
    print(f"  verified {n} base vertices, {m} twins, {len(H)} appendix vertices")
    print(f"  originals in twin order: {S}")
    kj(induced(H), a, "K3", jobs, "appendix", tmp)
    kj(induced(core), a, f"K{len(core) + 1}", jobs, "mixed", tmp)
    kj(G, a, a, jobs, "base", tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("graph")
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--spec", required=True, help="construction spec as JSON")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    spec = json.loads(args.spec)
    n, edges = load_graph(args.graph)
    W = masks_from_edges(n, edges)
    print(f"check_glue.py {args.graph} {args.a} {args.b}  rule {spec['rule']}")
    try:
        with tempfile.TemporaryDirectory() as tmp:
            {"twins": check_twins, "hept4": check_hept4, "xsr-clique": check_xsr, "xsr": check_xsr_one_part,
             "attach": check_attach, "xxer": check_xxer}[spec["rule"]](
                W, args.a.upper(), args.b.upper(), spec, args.jobs, tmp)
    except Fail as e:
        print(f"  {e}\nresult: INVALID")
        sys.exit(1)
    except KeyError:
        print("result: ERROR (unknown rule)")
        sys.exit(2)
    print("result: VALID")


if __name__ == "__main__":
    main()
