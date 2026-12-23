"""Run the repository's exact orbit checker for one witness, independently of its archived method."""
import argparse
import os

from common import ROOT, load_records, run_checker, sha256_file


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", help="record ID, e.g. K3_K20_n114")
    args = parser.parse_args()
    rec = next((r for r in load_records() if r['id'] == args.record), None)
    if rec is None:
        parser.error("no such record")
    graph = rec["files"]["graph6"]
    path = os.path.join(ROOT, graph["path"])
    if sha256_file(path) != graph["sha256"]:
        parser.error("graph6 digest mismatch")
    status, output = run_checker("kj-sym", path, rec["g_avoids"], rec["complement_avoids"])
    print(output, end="")
    return int(status != "VALID")


if __name__ == "__main__":
    raise SystemExit(main())
