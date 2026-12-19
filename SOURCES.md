# Witnesses contributed by other researchers

The graph6 files below reproduce the published graphs. The text matrices are conversions of those files. Dates in the record tables use the archive dates for these contributions. The “Before” column compares entries in this collection and does not establish priority.

## Isaac Liu

[Issue 1](https://github.com/jamesal1/ramsey_records/issues/1) · [Archived release](https://doi.org/10.5281/zenodo.25075903) · [MIT license](LICENSE-Liu.txt)

- [R(4,17) ≥ 201](records/K4_K17_n200_b.md) ties the [other 200-vertex graph](records/K4_K17_n200.md). Liu published his graph first.
- [R(4,21) ≥ 267](records/K4_K21_n266.md) extends the 264-vertex witness in this repository.
- [R(10,12) ≥ 859](records/K10_K12_n858.md) includes the auxiliary graph in `bases/Liu_H37.g6`. The archive also credits an earlier submission for 859.

Two further graphs use [the 617-vertex witness](records/K9_K11_n617.md). Liu’s [four-copy graph](https://github.com/tearsofphoenix/ramsey-lower-bounds/blob/main/certificates/R21_10_n2468_CERT.md) gives 2469 for R(10,21), and his [heptagon construction](https://github.com/tearsofphoenix/ramsey-lower-bounds/blob/main/certificates/R10_22_n2492_CERT.md) gives 2493 for R(10,22). Both were checked by reconstructing their adjacencies. The current table retains [2498](records/K10_K21_n2497.md) and [2563](records/K10_K22_n2562.md).

## Will Mitchell

[Issue 2](https://github.com/jamesal1/ramsey_records/issues/2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

- [R(6,15) ≥ 413](records/K6_K15_n412.md) comes from the [Frobenius graph and apex construction](https://doi.org/10.5281/zenodo.25281579).
- [R(9,11) ≥ 622](records/K9_K11_n621.md) and [R(10,12) ≥ 862](records/K10_K12_n861.md) come from [Twin-Partition Gluing for Classical Ramsey Numbers](https://doi.org/10.5281/zenodo.25281523). The latter is a distinct witness for a bound also obtained by TurinTech AI.

The [Leaps in Bounds registry](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/verified.yml) reports verification of Mitchell’s Lean certificates. Our checks used the graph files. See the record pages for logs and the [twin-partition argument](proofs/TWINS.md) for the construction checks.
