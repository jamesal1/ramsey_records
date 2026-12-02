# New lower bounds for small Ramsey numbers

Explicit graphs that improve lower bounds for two-colour Ramsey numbers R(A, B), where A and B are
complete graphs K_k or complete graphs minus one edge, K_k − e. They are compared with
Radziszowski's dynamic survey *Small Ramsey Numbers* (Electron. J. Combin. DS1.18, 24 April 2026),
Tables I and IIIa, and with later results we know of.

A graph G on n vertices with no A in G and no B in its complement proves R(A, B) ≥ n + 1.

Each record has its own page, linked from the "How it was found" column, with the search that found
the graph, what was tried around it, the graph's structure and its checks. "Before" is the best lower
bound known without these graphs: the survey's value, or one derived from published results where the
survey prints none or a derivation gives more (each page gives the source). One graph can prove
several cells; it then appears once per cell.

[Superseded records](SUPERSEDED.md)

<!-- records-table:start -->

## Classical Ramsey number records

| Bound | Before | Upper bound | Witness | How it was found | Found |
|---|---|---|---|---|---|
| **R(K3, K19) ≥ 109** | 106 | 132 [Back/Les] | [`K3_K19_n108.g6`](graphs/K3_K19_n108.g6) | [Cayley graph on SmallGroup(108,3)](records/K3_K19_n108.md) | 2026-12-01 |
| **R(K3, K26) ≥ 166** | 163 | – | [`K3_K26_n165.g6`](graphs/K3_K26_n165.g6) | [Cayley graph on SmallGroup(165,1)](records/K3_K26_n165.md) | 2026-12-01 |
| **R(K3, K27) ≥ 177** | 172 | – | [`K3_K27_n176.g6`](graphs/K3_K27_n176.g6) | [Cayley graph on SmallGroup(176,11)](records/K3_K27_n176.md) | 2026-12-02 |
| **R(K3, K30) ≥ 201** | 199 | – | [`K3_K30_n200.g6`](graphs/K3_K30_n200.g6) | [Cayley graph on SmallGroup(200,11)](records/K3_K30_n200.md) | 2026-12-01 |
| **R(K3, K31) ≥ 211** | 210 | – | [`K3_K31_n210.g6`](graphs/K3_K31_n210.g6) | [Cayley graph on SmallGroup(210,2)](records/K3_K31_n210.md) | 2026-12-01 |
| **R(K3, K32) ≥ 221** | 219 | – | [`K3_K32_n220.g6`](graphs/K3_K32_n220.g6) | [Cayley graph on SmallGroup(220,1)](records/K3_K32_n220.md) | 2026-12-01 |
| **R(K3, K34) ≥ 241** | 239 | – | [`K3_K34_n240.g6`](graphs/K3_K34_n240.g6) | [Cayley graph on SmallGroup(240,105)](records/K3_K34_n240.md) | 2026-12-01 |
| **R(K4, K19) ≥ 239** | 219 | – | [`K4_K19_n238.g6`](graphs/K4_K19_n238.g6) | [Circulant on Z238 (multiplier orbits)](records/K4_K19_n238.md) | 2026-12-01 |
| **R(K4, K20) ≥ 253** | 252 | – | [`K4_K20_n252.g6`](graphs/K4_K20_n252.g6) | [Circulant on Z252 (multiplier orbits)](records/K4_K20_n252.md) | 2026-12-01 |
| **R(K4, K23) ≥ 320** | 319 | – | [`K4_K23_n319.g6`](graphs/K4_K23_n319.g6) | [Lindsay–Cain Z313 quartic-residue graph plus 6 vertices](records/K4_K23_n319.md) | 2026-11-29 |
| **R(K4, K24) ≥ 369** | 324 | – | [`K4_K24_n368.g6`](graphs/K4_K24_n368.g6) | [Lindsay–Cain Z457 quartic-residue graph minus 89 vertices](records/K4_K24_n368.md) | 2026-11-28 |
| **R(K5, K12) ≥ 225** | 203 | 672 [AnM3/AnM4] | [`K5_K12_n224.g6`](graphs/K5_K12_n224.g6) | [Cayley graph on Z16 × Z2 × Z7 (multiplier orbits)](records/K5_K12_n224.md) | 2026-11-24 |
| **R(K5, K13) ≥ 239** | 233 | 860 [AnM3/AnM4] | [`K5_K13_n238.g6`](graphs/K5_K13_n238.g6) | [Cayley graph on the dihedral group D119](records/K5_K13_n238.md) | 2026-12-02 |
| **R(K5, K15) ≥ 287** | 283 | 1341 [AnM3/AnM4] | [`K5_K15_n286.g6`](graphs/K5_K15_n286.g6) | [Circulant on Z286 (multiplier orbits)](records/K5_K15_n286.md) | 2026-11-27 |
| **R(K5, K16) ≥ 313** | 293 | – | [`K5_K16_n312.g6`](graphs/K5_K16_n312.g6) | [Circulant on Z312 (multiplier orbits)](records/K5_K16_n312.md) | 2026-11-27 |
| **R(K5, K20) ≥ 426** | 424 | – | [`K5_K20_n425.g6`](graphs/K5_K20_n425.g6) | [SAT gluing (384 + 24 + 17 vertices)](records/K5_K20_n425.md) | 2026-11-27 |
| **R(K5, K21) ≥ 449** | 445 | – | [`K5_K21_n448.g6`](graphs/K5_K21_n448.g6) | [Circulant on Z448 (multiplier orbits)](records/K5_K21_n448.md) | 2026-12-01 |
| **R(K5, K23) ≥ 561** | 521 | – | [`K5_K23_n560.g6`](graphs/K5_K23_n560.g6) | [SAT gluing (224 + 224 + 112 vertices)](records/K5_K23_n560.md) | 2026-11-27 |
| **R(K6, K15) ≥ 404** | 401 | 4305 [AnM2/AnM3] | [`K6_K15_n403.g6`](graphs/K6_K15_n403.g6) | [Circulant on Z403 (multiplier orbits)](records/K6_K15_n403.md) | 2026-12-01 |

## Records involving K − e

| Bound | Before | Upper bound | Witness | How it was found | Found |
|---|---|---|---|---|---|
| **R(K3, K21-e) ≥ 113** | 111 | – | [`K3_K21e_n112.g6`](graphs/K3_K21e_n112.g6) | [Cayley graph on SmallGroup(112,8)](records/K3_K21e_n112.md) | 2026-12-02 |
| **R(K4-e, K11) ≥ 56** | 52 | – | [`K4e_K11_n55.g6`](graphs/K4e_K11_n55.g6) | [Cayley graph on SmallGroup(55,1)](records/K4e_K11_n55.md) | 2026-11-22 |
| **R(K4-e, K12) ≥ 60** | 58 | – | [`K4e_K12_n59.g6`](graphs/K4e_K12_n59.g6) | [VO48 ⊔ 6-vertex graph, then a SAT ladder](records/K4e_K12_n59.md) | 2026-11-20 |
| **R(K4-e, K13) ≥ 65** | 61 | – | [`K4e_K13_n64.g6`](graphs/K4e_K13_n64.g6) | [Cayley graph on SmallGroup(64,4)](records/K4e_K13_n64.md) | 2026-11-22 |
| **R(K4-e, K14) ≥ 76** | 67 | – | [`K4e_K14_n75.g6`](graphs/K4e_K14_n75.g6) | [Cayley graph on SmallGroup(75,2)](records/K4e_K14_n75.md) | 2026-11-22 |
| **R(K4-e, K15) ≥ 81** | 74 | – | [`K4e_K15_n80.g6`](graphs/K4e_K15_n80.g6) | [Cayley graph on SmallGroup(80,3)](records/K4e_K15_n80.md) | 2026-11-22 |
| **R(K4-e, K16) ≥ 85** | 82 | – | [`K4e_K16_n84.g6`](graphs/K4e_K16_n84.g6) | [Cayley graph on SmallGroup(84,2)](records/K4e_K16_n84.md) | 2026-11-25 |
| **R(K4-e, K17) ≥ 97** | 93 | – | [`K4e_K17_n96.g6`](graphs/K4e_K17_n96.g6) | [Cayley graph on SmallGroup(96,204)](records/K4e_K17_n96.md) | 2026-12-01 |
| **R(K4-e, K19-e) ≥ 109** | 101 | – | [`K4e_K19e_n108.g6`](graphs/K4e_K19e_n108.g6) | [Cayley graph on SmallGroup(108,18)](records/K4e_K19e_n108.md) | 2026-11-27 |
| **R(K4-e, K19) ≥ 111** | 106 | – | [`K4e_K19_n110.g6`](graphs/K4e_K19_n110.g6) | [Cayley graph on SmallGroup(110,1)](records/K4e_K19_n110.md) | 2026-12-01 |
| **R(K4-e, K20) ≥ 121** | 111 | – | [`K4e_K20_n120.g6`](graphs/K4e_K20_n120.g6) | [Cayley graph on SmallGroup(120,1)](records/K4e_K20_n120.md) | 2026-12-02 |
| **R(K4, K16-e) ≥ 165** | 163 | – | [`K4_K16e_n164.g6`](graphs/K4_K16e_n164.g6) | [Cayley graph on SmallGroup(164,3)](records/K4_K16e_n164.md) | 2026-11-25 |
| **R(K4, K17-e) ≥ 200** | 174 | – | [`K4_K17e_n199.g6`](graphs/K4_K17e_n199.g6) | [Circulant on Z199 (multiplier orbits)](records/K4_K17e_n199.md) | 2026-11-26 |
| **R(K4, K19-e) ≥ 217** | 211 | – | [`K4_K19e_n216.g6`](graphs/K4_K19e_n216.g6) | [Cayley graph on SmallGroup(216,46)](records/K4_K19e_n216.md) | 2026-12-02 |
| **R(K4, K22-e) ≥ 282** | 257 | – | [`K4_K22e_n281.g6`](graphs/K4_K22e_n281.g6) | [Quartic-residue graph on Z281 (known graph, new cell)](records/K4_K22e_n281.md) | 2026-12-02 |
| **R(K4, K25-e) ≥ 458** | 324 | – | [`K4_K25e_n457.g6`](graphs/K4_K25e_n457.g6) | [Lindsay–Cain quartic-residue graph on Z457 (known graph, new cell)](records/K4_K25e_n457.md) | 2026-12-02 |
| **R(K5-e, K8-e) ≥ 68** | 66 | 91 [BZ3] | [`K5e_K8e_n67.g6`](graphs/K5e_K8e_n67.g6) | [SAT ladder from the 66-vertex record](records/K5e_K8e_n67.md) | 2026-11-20 |
| **R(K5-e, K8) ≥ 73** | 69 | 117 [BZ3] | [`K5e_K8_n72.g6`](graphs/K5e_K8_n72.g6) | [SAT ladder from the 71-vertex record](records/K5e_K8_n72.md) | 2026-11-20 |
| **R(K5-e, K9-e) ≥ 77** | 71 | 136 [Ea1] | [`K5e_K9e_n76.g6`](graphs/K5e_K9e_n76.g6) | [VO64 ⊔ octahedron, then a SAT ladder](records/K5e_K9e_n76.md) | 2026-11-19 |
| **R(K5-e, K9) ≥ 81** | 75 | 169 [BZ3] | [`K5e_K9_n80.g6`](graphs/K5e_K9_n80.g6) | [Cayley graph on Z4 × Z4 × Z5](records/K5e_K9_n80.md) | 2026-11-20 |
| **R(K5-e, K10-e) ≥ 97** | 77 | 188 [BZ3] | [`K5e_K10e_n96.g6`](graphs/K5e_K10e_n96.g6) | [Cayley graph on SmallGroup(96,12)](records/K5e_K10e_n96.md) | 2026-11-21 |
| **R(K5-e, K11-e) ≥ 101** | 92 | 261 [BZ3] | [`K5e_K11e_n100.g6`](graphs/K5e_K11e_n100.g6) | [SmallGroup(96,12) Cayley graph + 4 vertices by SAT](records/K5e_K11e_n100.md) | 2026-11-23 |
| **R(K5-e, K11) ≥ 121** | 102 | – | [`K5e_K11_n120.g6`](graphs/K5e_K11_n120.g6) | [Cayley graph on SmallGroup(120,38)](records/K5e_K11_n120.md) | 2026-11-25 |
| **R(K5-e, K12-e) ≥ 129** | 128 | – | [`K5e_K12e_n128.g6`](graphs/K5e_K12e_n128.g6) | [Cayley graph on SmallGroup(128,874)](records/K5e_K12e_n128.md) | 2026-11-25 |
| **R(K5-e, K13-e) ≥ 137** | 129 | – | [`K5e_K13e_n136.g6`](graphs/K5e_K13e_n136.g6) | [Cayley graph on SmallGroup(136,14)](records/K5e_K13e_n136.md) | 2026-11-25 |
| **R(K5-e, K13) ≥ 161** | 139 | – | [`K5e_K13_n160.g6`](graphs/K5e_K13_n160.g6) | [Cayley graph on SmallGroup(160,86)](records/K5e_K13_n160.md) | 2026-11-25 |
| **R(K5-e, K14) ≥ 169** | 148 | – | [`K5e_K14_n168.g6`](graphs/K5e_K14_n168.g6) | [2-block voltage lift over SmallGroup(84,12)](records/K5e_K14_n168.md) | 2026-11-27 |
| **R(K5-e, K15-e) ≥ 171** | 148 | – | [`K5e_K15e_n170.g6`](graphs/K5e_K15e_n170.g6) | [Circulant on Z170 (multiplier orbits)](records/K5e_K15e_n170.md) | 2026-11-27 |
| **R(K5-e, K15) ≥ 177** | 163 | – | [`K5e_K15_n176.g6`](graphs/K5e_K15_n176.g6) | [Cayley graph on SmallGroup(176,20)](records/K5e_K15_n176.md) | 2026-11-25 |
| **R(K5-e, K16) ≥ 193** | 174 | – | [`K5e_K16_n192.g6`](graphs/K5e_K16_n192.g6) | [Cayley graph on SmallGroup(192,1505)](records/K5e_K16_n192.md) | 2026-11-26 |
| **R(K5-e, K17-e) ≥ 209** | 174 | – | [`K5e_K17e_n208.g6`](graphs/K5e_K17e_n208.g6) | [Cayley graph on SmallGroup(208,47)](records/K5e_K17e_n208.md) | 2026-11-28 |
| **R(K5-e, K17) ≥ 217** | 200 | – | [`K5e_K17_n216.g6`](graphs/K5e_K17_n216.g6) | [Cayley graph on SmallGroup(216,79)](records/K5e_K17_n216.md) | 2026-12-02 |
| **R(K5-e, K18) ≥ 229** | 211 | – | [`K5e_K18_n228.g6`](graphs/K5e_K18_n228.g6) | [Cayley graph on Z4 × Z3 × Z19 (multiplier orbits)](records/K5e_K18_n228.md) | 2026-12-02 |
| **R(K5-e, K19-e) ≥ 239** | 211 | – | [`K5e_K19e_n238.g6`](graphs/K5e_K19e_n238.g6) | [Circulant on Z238 (multiplier orbits)](records/K5e_K19e_n238.md) | 2026-11-27 |
| **R(K5-e, K19) ≥ 257** | 219 | – | [`K5e_K19_n256.g6`](graphs/K5e_K19_n256.g6) | [Cayley graph on SmallGroup(256,26644)](records/K5e_K19_n256.md) | 2026-12-02 |
| **R(K6-e, K7-e) ≥ 70** | 66 | 124 [LidP] | [`K6e_K7e_n69.g6`](graphs/K6e_K7e_n69.g6) | [SAT ladder from a 68-vertex VO64 + 4 graph](records/K6e_K7e_n69.md) | 2026-11-20 |
| **R(K6-e, K11-e) ≥ 151** | 149 | 757 [BZ3] | [`K6e_K11e_n150.g6`](graphs/K6e_K11e_n150.g6) | [Cayley graph on SmallGroup(150,11)](records/K6e_K11e_n150.md) | 2026-11-29 |
| **R(K6-e, K14) ≥ 284** | 267 | – | [`K6e_K14_n283.g6`](graphs/K6e_K14_n283.g6) | [Cubic-residue graph on Z283 (cyclotomic graph, new cell)](records/K6e_K14_n283.md) | 2026-12-02 |
| **R(K6-e, K16) ≥ 368** | 293 | – | [`K6e_K16_n367.g6`](graphs/K6e_K16_n367.g6) | [Cubic-residue graph on Z367 (cyclotomic graph, new cell)](records/K6e_K16_n367.md) | 2026-12-02 |
| **R(K6, K8-e) ≥ 117** | 115 | 353 [BZ4] | [`K6_K8e_n116.g6`](graphs/K6_K8e_n116.g6) | [Circulant on Z116](records/K6_K8e_n116.md) | 2026-11-21 |
| **R(K6, K9-e) ≥ 146** | 135 | 615 [BZ3] | [`K6_K9e_n145.g6`](graphs/K6_K9e_n145.g6) | [Circulant on Z145 (multiplier orbits)](records/K6_K9e_n145.md) | 2026-11-24 |
| **R(K7-e, K7) ≥ 117** | 115 | 364 [BZ4] | [`K7e_K7_n116.g6`](graphs/K7e_K7_n116.g6) | [Circulant on Z116 (multiplier orbits)](records/K7e_K7_n116.md) | 2026-11-25 |
| **R(K7-e, K8-e) ≥ 126** | 115 | 432 [BZ3] | [`K7e_K8e_n125.g6`](graphs/K7e_K8e_n125.g6) | [Cayley graph on GF(125)+ = Z5^3 (field orbits)](records/K7e_K8e_n125.md) | 2026-11-25 |
| **R(K7-e, K9) ≥ 193** | 183 | 1053 [BZ3] | [`K7e_K9_n192.g6`](graphs/K7e_K9_n192.g6) | [2-block voltage lift over SmallGroup(96,160)](records/K7e_K9_n192.md) | 2026-11-27 |
| **R(K7, K13-e) ≥ 509** | 420 | – | [`K7_K13e_n508.g6`](graphs/K7_K13e_n508.g6) | [Circulant on Z508 (multiplier orbits)](records/K7_K13e_n508.md) | 2026-12-02 |
| **R(K8-e, K9) ≥ 257** | 252 | 2293 [BZ3] | [`K8e_K9_n256.g6`](graphs/K8e_K9_n256.g6) | [Cayley graph on SmallGroup(256,5610)](records/K8e_K9_n256.md) | 2026-11-25 |

<!-- records-table:end -->

## How they were found

The page for each record describes the search that produced it.

- **Extending a published graph by SAT.** Start from a published record graph, usually
  Steven Van Overberghe's 64-vertex graph that proves R(K5 − e, K7 − e) = 65
  ([circulant-Ramsey](https://github.com/Steven-VO/circulant-Ramsey), `RamseyGraphs/Jn/`), or its
  disjoint union with a small graph, and add vertices with an exact SAT search, possibly deleting a
  few vertices first. Such records state their base graph and their exact difference from it
  (`extends` in `records.json`), and `verify.py` rebuilds them from that.
- **Cayley graphs.** Choose a group and search by SAT for a connection set. For abelian groups the
  connection set is in `records.json` (`structure`) and on the page, and `verify.py` rebuilds the
  graph from it. Most of the larger ones require the connection set to be a union of orbits of a
  small symmetry group (multipliers x ↦ ax for abelian groups, field multiplications and Frobenius
  for GF(q), one group automorphism for non-abelian groups), which cuts the SAT problem to a few
  dozen variables. Non-abelian records list their connection set on the page, in the element
  order of GAP's `AsList(SmallGroup(n, k))` with the identity first.
- **Block circulants**: a few copies of Z_m joined by circulant blocks (a voltage lift of a small
  base graph), with the same SAT search and orbit restriction; the 237-vertex (5,13)-graph is one.
- **A Cayley graph extended by SAT**, combining the first two.
- **Gluing two graphs.** Search by SAT for a common induced subgraph and a partition that
  meets [Xu, Shao and Radziszowski's Theorem 3](https://doi.org/10.1137/10080868X). The record
  pages link to checks of the seed graphs, the reconstruction, and the independence bound.

Claude (Anthropic's AI assistant) was used to generate the code for these searches: the SAT
encodings, the extension and Cayley searches and the OpenEvolve set-up. It also generated the
checkers and tools in this repository. The results do not depend on trusting the search code. Each
graph is an explicit witness, and anyone can check it with the independent checkers below or with
their own.

## Check them yourself

```bash
cc -O3 -o build/kcheck checkers/kcheck.c && cc -O3 -o build/jcheck checkers/jcheck.c
python checkers/check_kj.py graphs/K6e_K7e_n68.g6 J6 J7
```

Arguments are the graph file, what G must avoid and what its complement must avoid
(`J6` = K6 − e, `K8` = K8). Each record's page lists the commands for every cell it claims.
Direct searches on the largest glued witnesses can take substantially longer than checking the
construction and its seeds. Their pages include the gluing verification logs.

To verify every record (hashes, files, diffs from base graphs, Cayley connection sets, and the
kcheck-based checker on every claimed cell):

```bash
python verify.py                               # kj-sym: kcheck.c from one root per automorphism orbit
python verify.py --checkers kj-sym,networkx,sage   # also NetworkX and Sage (slow on the largest graphs)
```

The checkers use different tests for K_s − e:

| Checker | K_s | K_s − e |
|---|---|---|
| `checkers/check_kj.py` (`kcheck.c`, `jcheck.c`) | MCQ branch and bound (`kcheck.c`), from one root per automorphism orbit (`kj-sym`) or from each vertex in a degeneracy order (`kj`) | a (s−2)-clique in the common neighbourhood of a nonedge, one nonedge per orbit (`kj-sym`); `jcheck.c`'s K_s − e profile (`kj`) |
| `checkers/check_networkx.py` | NetworkX clique enumeration | two (s−1)-cliques sharing s−2 vertices |
| `checkers/check_sage.py` | Sage `clique_number` (Cliquer) | Cliquer on the common neighbourhood of every vertex pair (`--subgraph`: Sage `subgraph_search(..., induced=False)`) |

Every witness a checker reports is re-verified by counting edges. The outputs from when each
record was added are in `verification/`. The Sage checker's K_s − e test searches from vertex pairs
with Cliquer, where `check_kj.py` searches the common neighbourhoods of nonedges with `kcheck.c`. Before 2026-11-26 it
used Sage's generic `subgraph_search`, which does not finish on large dense graphs (a 256-vertex,
111-regular graph with K8 − e forbidden ran for hours; the pair test takes 20 s). That search is kept
behind `--subgraph`. NetworkX enumerates every clique and is impractical on the
largest graphs (for example the 224-vertex R(K5, K12) witness, whose complement is 140-regular).
Records added since 2026-11-24 were checked independently when they were found (C plus NetworkX or
Sage) and again here; their pages and `prior_verification` in `records.json` say so. Records up to
2026-11-29 were checked here with `checkers/check.c`, an earlier bitset clique search whose logs are
kept in `verification/`; it was retired on 2026-12-02 because it prunes far less than `kcheck.c`
(an R(3,26) witness took over 35 minutes unfinished against 80 seconds), and every record was
re-checked with `kj-sym` then.

## Files

- `graphs/`: each witness as a graph6 string (`.g6`) and as an n × n 0/1 adjacency matrix (`.txt`).
- `records/`: one page per witness: how it was found, its structure and its checks.
- `bases/`: the published graphs the witnesses extend; `bases/sources.json` gives their sources and hashes.
- `records.json`: one entry per witness: the cell (and `also_proves` for other cells), bounds before
  and after with sources, SHA-256 of both files, the exact difference from the base graph or the
  Cayley connection set, nauty invariants, and the checker results.
- `verification/`: checker output for each record.
- `checkers/`: the three checkers.
- `verify.py`: re-checks everything.
- `tools/publish.py`, `PUBLISHING.md`: how records are added and released.

## How to cite

See `CITATION.cff`. Each GitHub release is dated.

## Licence

Apache License 2.0 (see `LICENSE`).
