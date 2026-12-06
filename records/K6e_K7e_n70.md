<!-- generated:head -->
# R(K6-e, K7-e) ≥ 71

[All records](../README.md) · witness [`K6e_K7e_n70.g6`](../graphs/K6e_K7e_n70.g6) (graph6) · [adjacency matrix](../graphs/K6e_K7e_n70.txt)

| Bound | Before | Upper bound | Status |
|---|---|---|---|
| R(K6-e, K7-e) ≥ **71** | 66 (1) | 124 [LidP] | current record |

1. R(K6-e, K7-e): before, 66 (S. P. Radziszowski, Small Ramsey Numbers, Electron. J. Combin. DS1.18 (24 April 2026), Table IIIa, lower bound [VO]).

The witness is a 70-vertex graph with no K6-e whose complement has no K7-e. Found 2026-12-05.
<!-- /generated:head -->

## How it was found

Tabu search with no symmetry imposed: a vertex ladder started from this repository's previous record graph with two vertices removed (warm start), growing one vertex at a time with tabu repair after each step.

<!-- generated:tail -->
## The graph

- 70 vertices, 1122 edges, degrees 29–38; automorphism group of order 1 (nauty).

## Checks

| Claim | Checker | Result | Log |
|---|---|---|---|
| R(K6-e, K7-e) ≥ 71 | `checkers/check_kj.py` | VALID | [K6e_K7e_n70.kj.txt](../verification/K6e_K7e_n70.kj.txt) |
| R(K6-e, K7-e) ≥ 71 | before publication | VALID | checked with kcheck.c in the OpenEvolve atlas update when found (2026-12-05) |

```bash
cc -O2 -o check checkers/check.c
./check graphs/K6e_K7e_n70.g6 J6 J7
```

SHA-256 of `K6e_K7e_n70.g6`: `9d2207e1b315fad05b766d3640586746bfb9b563f4358ee2b8107017d1be67af`
<!-- /generated:tail -->
