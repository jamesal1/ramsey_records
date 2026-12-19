#!/usr/bin/env python3
"""
Verify every record in records.json from scratch.

For each record this checks that:
  1. the graph files exist and match their SHA-256 hashes;
  2. the graph6 file and the 0/1 matrix describe the same graph, with the stated vertex and
     edge counts, and lower_bound = vertices + 1;
  3. if the record extends a base graph: the base matches its hash, and applying the recorded
     diff to the base (deleted base vertices, changed base edges, new vertices) rebuilds the
     graph exactly;
  4. if the record gives an abelian Cayley connection set: the Cayley graph it defines is
     exactly the graph;
  5. every selected checker reports the graph valid for every cell the record claims (its own
     cell and each entry of also_proves).

Usage:
  python verify.py                       # kj-sym: kcheck.c through one root per automorphism orbit
  python verify.py --checkers kj         # kcheck.c / jcheck.c on the whole graph (slow on large graphs)
  python verify.py --checkers kj-sym,networkx,sage   # slow on the largest graphs
  python verify.py --no-checkers         # hashes, files and diffs only
  python verify.py --parallel 8          # records checked side by side (default 4, one worker per check)
Exit status 0 if everything holds, 1 otherwise.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
from common import (  # noqa: E402
    CHECKERS, ROOT, apply_diff, cayley_edges, checker_available, decode_graph6, load_graph, load_records, run_checker,
    sha256_file,
)


def check_record(rec, checkers, say=print):
    errors = []
    path = lambda p: os.path.join(ROOT, p)  # noqa: E731

    for kind, f in rec["files"].items():
        if not os.path.exists(path(f["path"])):
            errors.append(f"missing {f['path']}")
        elif sha256_file(path(f["path"])) != f["sha256"]:
            errors.append(f"sha256 mismatch for {f['path']}")
    if errors:
        return errors

    g6 = load_graph(path(rec["files"]["graph6"]["path"]))
    mat = load_graph(path(rec["files"]["matrix"]["path"]))
    if g6 != mat:
        errors.append("graph6 and matrix files describe different graphs")
    n, edges = g6
    if n != rec["vertices"] or len(edges) != rec["edges"]:
        errors.append(f"file has n={n}, e={len(edges)}; record says n={rec['vertices']}, e={rec['edges']}")
    if rec["lower_bound"] != n + 1:
        errors.append(f"lower_bound {rec['lower_bound']} != vertices + 1")

    ext = rec.get("extends")
    if ext:
        if sha256_file(path(ext["base"])) != ext["base_sha256"]:
            errors.append(f"base {ext['base']} does not match its sha256")
        else:
            bn, bedges = load_graph(path(ext["base"]))
            if bn != ext["base_vertices"]:
                errors.append("base vertex count differs from record")
            elif apply_diff(n, bedges, ext) != (n, edges):
                errors.append("base + recorded diff does not rebuild the graph")

    st = rec.get("structure") or {}
    if st.get("type") == "abelian_cayley":
        if cayley_edges(st["group"], st["connection_set"]) != (n, edges):
            errors.append("the recorded Cayley connection set does not rebuild the graph")

    claims = [rec] + rec.get("also_proves", [])
    for cl in claims:
        if cl["lower_bound"] != n + 1:
            errors.append(f"{cl['cell']}: lower_bound {cl['lower_bound']} != vertices + 1")
        # gluing-based records rest on a proved lemma: check its hypotheses only (checkers/check_glue.py)
        for c in (["glue"] if rec.get("construction") and checkers else checkers):
            if c == "thin" and not (ext and ext.get("base_vertices_deleted")):
                continue  # only for witnesses cut from a base graph
            if c == "glue" and not rec.get("construction"):
                continue  # only for gluing-based records
            status, out = run_checker(c, path(rec["files"]["graph6"]["path"]), cl["g_avoids"], cl["complement_avoids"],
                                      base=ext and path(ext["base"]), deleted=ext and ext.get("base_vertices_deleted"),
                                      construction=rec.get("construction"))
            say(f"    {c:9s} {status}  {cl['cell']}")
            if status != "VALID":
                errors.append(f"{c} on {cl['cell']}: {status}\n{out}")
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--checkers", default="kj-sym", help="comma list from: " + ",".join(CHECKERS))
    ap.add_argument("--parallel", type=int, default=4, help="records checked at the same time (default 4)")
    ap.add_argument("--no-checkers", action="store_true", help="skip the Ramsey checks")
    args = ap.parse_args()

    checkers = [] if args.no_checkers else [c for c in args.checkers.split(",") if c]
    for c in checkers:
        if c not in CHECKERS:
            sys.exit(f"unknown checker {c!r}")
        if not checker_available(c):
            sys.exit(f"checker {c!r} is not available on this machine")

    records = load_records()
    if args.parallel > 1:
        # records run side by side, one worker each, instead of one record at a time on --jobs workers
        os.environ.setdefault("RAMSEY_CHECK_JOBS", "1")

    def one(rec):
        lines = []
        tag = " (superseded)" if "superseded_by" in rec or "external_superseder" in rec else ""
        lines.append(f"{rec['id']}: {rec['cell']} >= {rec['lower_bound']}{tag}")
        errs = check_record(rec, checkers, say=lines.append)
        lines += [f"    FAIL {e}" for e in errs] or ["    ok"]
        return bool(errs), "\n".join(lines)

    failures = 0
    with ThreadPoolExecutor(max(1, args.parallel)) as ex:
        for failed, text in ex.map(one, records):  # printed in records.json order as each finishes
            print(text, flush=True)
            failures += failed
    print(f"\n{len(records) - failures}/{len(records)} records verified"
          + (f" with {', '.join(checkers)}" if checkers else " (no checkers run)"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
