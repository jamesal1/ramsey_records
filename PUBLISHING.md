# Publishing process

The steps from a candidate graph to a citable, time-stamped record. Steps 1–4 are local and
can be repeated freely. Step 5 onwards makes things public.

## 1. Check the candidate beats the literature

- Look up the cell in the current revision of Radziszowski's survey
  (https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS1). Note the lower and
  upper bound and their reference keys.
- Search for anything newer: arXiv, Van Overberghe's circulant-Ramsey repository, and other
  record repositories (e.g. google-research/ramsey_number_bounds).
- Remember the implications between cells. Avoiding K_s − e implies avoiding K_s, and
  K_s − e contains K_{s−1}, so a graph may also prove something in a neighbouring cell. Check
  every cell the graph touches and publish it for the strongest one.

## 2. Add the record

```bash
python tools/publish.py add \
  --graph /path/to/candidate.g6 --g-avoids J6 --complement-avoids J7 \
  --base bases/VO_J5J7n64.g6 \
  --previous 66 --previous-ref "[VO]" --upper 124 --upper-ref "[LidP]" \
  --found 2026-11-18 --short "VO64 + 4 vertices by SAT" \
  --method "Exact SAT extension of ... by 4 vertices; ..."
```

This tool:
- refuses a graph that does not beat both the previous bound and any record already here in that
  cell (use `--second-witness` to add another graph for an existing bound);
- runs the checkers given by `--checkers`. It refuses unless at least two independent checks passed
  and none failed. A graph already checked independently before it came here (for example with
  kcheck.c, jcheck.c, NetworkX or Sage in the search repository) can be added with one checker here
  and `--prior-verification "checked with ... when found (date)"`; the prior check counts as one.
  The checkers here are built on `kcheck.c` and `jcheck.c` (`checkers/check_kj.py`); `check.c` was
  retired on 2026-12-02 and is not used for new records:
  - `--checkers kj-sym` for graphs with a big automorphism group (Cayley graphs, circulants, voltage
    lifts): nauty's `dreadnaut` supplies generators, check_kj.py verifies each one is an automorphism
    of G, then searches with kcheck.c from one root vertex per orbit (and, for a K_s − e target, one
    nonedge per orbit). A wrong generator makes the check fail, never pass, so nauty is not trusted.
    The 165-vertex R(3,26) witness takes 80 s;
  - `--checkers kj-base` for a base graph with up to 20 vertices added at the end (`--base FILE`, no
    deleted base vertices, complement side K_t): the base's complement clique number is bounded by
    orbits as above, then every set of added vertices that is independent in G is a separate case,
    searched with kcheck.c only where the base bound does not already exclude it (for the 319-vertex
    R(4,23) witness: 7 small cases, under a second); the graph side is searched in full;
  - `--checkers kj` for anything else: kcheck.c on the whole graph in parallel parts, or jcheck.c's
    K_s − e profile when a target is K_s − e (fine up to about 150 vertices);
- for a witness cut from a circulant base by deleting vertices (`--base ... --base-deleted ...`,
  complement side K_t) use `--checkers thin` (checkers/check_thin.c). It checks the base is a
  circulant, computes its multipliers, checks G is the base minus D, checks the base has no A
  through vertex 0, then enumerates every independent t-set of the base through one pair per
  nonedge orbit and checks that all images x -> a*x + b of each one meet D. R(4,24) >= 369
  (368 vertices) takes about 4 minutes this way;
- writes `graphs/<id>.g6` and `graphs/<id>.txt`, their SHA-256 hashes, nauty invariants (canonical
  form, automorphism group size) when nauty is installed, and how to rebuild the graph:
  - `--base FILE` (a published graph) or `--base-record ID` (a record here): the exact difference
    from the base. If some base vertices were deleted, give them with `--base-deleted 21,47`; the
    remaining base vertices must keep their order as vertices 0, 1, ...;
  - `--cayley-group 16,2,7`: checks that the graph is the Cayley graph on Z16 × Z2 × Z7 in
    mixed-radix labels and stores the connection set; `--structure TEXT` adds a sentence for other
    structure (for example a non-abelian Cayley graph);
- saves the checker outputs to `verification/`, recomputes which records are superseded, regenerates
  the tables in `README.md` and the [superseded records page](SUPERSEDED.md), and writes the
  record's page `records/<id>.md`.

The previous bound is the best one known without our graphs: `--previous-ref` for the survey's own
value, or `--previous-source "..."` for anything else (a derivation from published results, or a
result newer than the survey). `--upper` is optional for cells with no printed upper bound.

Then write the page. Its "How it was found" section starts as the `--method` text; rewrite it by
hand: the seed, the search, how long it took, what was tried and failed around it, and anything it
supersedes. Everything between the `generated` markers is rewritten by `publish.py readme`; the rest
of the page is left alone.

Do not record cells that follow from a record by containment. If K10 contains K10 − e, a
graph whose complement has no K10 − e also has no K10, so R(K5 − e, K10) ≥ R(K5 − e, K10 − e)
already; a separate entry for the weaker cell adds nothing. Publish each graph once, for the
strongest cell it proves. (`publish.py claim` still exists but is not part of this process.)

A new base graph needs `--base-source URL` once. It is copied into `bases/` and its hash is
pinned in `bases/sources.json`.

To add a checker's result to existing records later (for example Sage, run on another
machine), run `python tools/publish.py add-checker sage` there, then copy `records.json`,
`README.md`, `SUPERSEDED.md`, `records/` and the new `verification/*.sage.txt` files back. Sage installs cleanly from
conda-forge on Linux (`conda create -n sage -c conda-forge sage`). It needs the environment's
`bin` on `PATH` (it starts a `gap` binary), so set
`PATH=$HOME/miniconda3/envs/sage/bin:$PATH` and
`RAMSEY_SAGE_PYTHON=$HOME/miniconda3/envs/sage/bin/python`.

## 3. Verify from scratch

```bash
python verify.py --checkers kj-sym,networkx,sage
```

This rechecks every hash, confirms that the graph6 and matrix files agree, rebuilds each graph
from its base plus the recorded diff or from its Cayley connection set, and reruns the checkers on
every cell each record claims. NetworkX is impractical on the largest graphs; leave it out there. Also run it from a fresh clone
on a second machine if possible.

## 4. Commit

Review `git diff`, then commit the graphs, `records.json`, `records/`, `verification/` and
the generated tables (`README.md` and `SUPERSEDED.md`) together, one commit per batch of records.

## 5. Release (time stamp)

For each release:
1. Bump `version` in `CITATION.cff` and set `date-released`.
2. `python tools/publish.py release-check`. It fails on TODO placeholders, a failing `verify.py`,
   or uncommitted changes.
3. Push, then create the GitHub release with tag `v<version>`
   (`gh release create v1.0.0 --title "v1.0.0" --notes "..."`).

The GitHub release is dated, which establishes priority.

## 6. Tell people

- Email Stanisław Radziszowski (survey maintainer) with the cells, the new bounds, and a link
  to the release, so the next survey revision can include them.
- Tell Steven Van Overberghe, since every witness extends his graph.
- Optionally, open a pull request to any record-tracking repository that covers these cells.

## Rules

- Never edit or delete a published graph file. A correction is a new record; the old one gets
  `superseded_by` or a note.
- Every record states which graph it extends and exactly how it differs, or gives its structure.
- Every record has a page saying how it was found. Superseded records keep their individual pages
  and appear in [the archive](SUPERSEDED.md).
- Post superseded records only when they came from a different approach; one ladder's intermediate
  graphs are not separate records.
- A claim needs at least two independent checkers, and their logs are kept in `verification/`.
