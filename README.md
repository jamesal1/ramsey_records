# New lower bounds for small Ramsey numbers

Explicit graphs that improve lower bounds for two-colour Ramsey numbers R(A, B), where A and B are
complete graphs K_k or complete graphs minus one edge, K_k − e. They are compared with
Radziszowski's dynamic survey *Small Ramsey Numbers* (Electron. J. Combin. DS1.18, 24 April 2026),
Tables I, II and IIIa, and with later results we know of.

A graph G on n vertices with no A in G and no B in its complement proves R(A, B) ≥ n + 1.

Each record has its own page, linked from the "How it was found" column, with the search that found
the graph, what was tried around it, the graph's structure and its checks. "Before" is the best lower
bound known without these graphs: the survey's value, or one derived from published results where the
survey prints none or a derivation gives more (each page gives the source). One graph can prove
several cells; it then appears once per cell.

If you’re looking for a starting point for your own search, see
[Low-choice searches for Ramsey graphs](LOW_CHOICE.md). We explain how the
`low_choice` framework works, which experiments stalled, and how to build and
check an ordered lift from a small graph.

[Superseded records](SUPERSEDED.md)

<!-- records-table:start -->

## Classical Ramsey number records

| Bound | Before | Upper bound | Witness | How it was found | Found |
|---|---|---|---|---|---|
| **R(K3, K19) ≥ 109** | 106 | 132 [Back/Les] | [`K3_K19_n108.g6`](graphs/K3_K19_n108.g6) | [Cayley graph on SmallGroup(108,3)](records/K3_K19_n108.md) | 2026-12-01 |
| **R(K3, K20) ≥ 115** | 111 | 145 [Back/Les] | [`K3_K20_n114.g6`](graphs/K3_K20_n114.g6) | [Two columns on the 108-vertex Cayley graph](records/K3_K20_n114.md) | 2026-12-23 |
| **R(K3, K26) ≥ 166** | 163 | – | [`K3_K26_n165.g6`](graphs/K3_K26_n165.g6) | [Cayley graph on SmallGroup(165,1)](records/K3_K26_n165.md) | 2026-12-01 |
| **R(K3, K27) ≥ 177** | 172 | – | [`K3_K27_n176.g6`](graphs/K3_K27_n176.g6) | [Cayley graph on SmallGroup(176,11)](records/K3_K27_n176.md) | 2026-12-02 |
| **R(K3, K30) ≥ 201** | 199 | – | [`K3_K30_n200.g6`](graphs/K3_K30_n200.g6) | [Cayley graph on SmallGroup(200,11)](records/K3_K30_n200.md) | 2026-12-01 |
| **R(K3, K31) ≥ 211** | 210 | – | [`K3_K31_n210.g6`](graphs/K3_K31_n210.g6) | [Cayley graph on SmallGroup(210,2)](records/K3_K31_n210.md) | 2026-12-01 |
| **R(K3, K32) ≥ 221** | 219 | – | [`K3_K32_n220.g6`](graphs/K3_K32_n220.g6) | [Cayley graph on SmallGroup(220,1)](records/K3_K32_n220.md) | 2026-12-01 |
| **R(K3, K34) ≥ 245** | 244 | – | [`K3_K34_n244.g6`](graphs/K3_K34_n244.g6) | [Cayley graph on SmallGroup(244,3)](records/K3_K34_n244.md) | 2026-12-16 |
| **R(K3, K35) ≥ 254** | 253 | – | [`K3_K35_n253.g6`](graphs/K3_K35_n253.g6) | [Cayley graph on SmallGroup(253,1)](records/K3_K35_n253.md) | 2026-12-16 |
| **R(K3, K36) ≥ 267** | 261 | – | [`K3_K36_n266.g6`](graphs/K3_K36_n266.g6) | [Cayley graph on SmallGroup(266,1)](records/K3_K36_n266.md) | 2026-12-16 |
| **R(K3, K37) ≥ 281** | 272 | – | [`K3_K37_n280.g6`](graphs/K3_K37_n280.g6) | [Cayley graph on (C14 × C5) ⋊ C4](records/K3_K37_n280.md) | 2026-12-20 |
| **R(K3, K38) ≥ 289** | 281 | – | [`K3_K38_n288.g6`](graphs/K3_K38_n288.g6) | [Cayley graph on A₄ × C₂₄](records/K3_K38_n288.md) | 2026-12-17 |
| **R(K3, K39) ≥ 302** | 294 | – | [`K3_K39_n301.g6`](graphs/K3_K39_n301.g6) | [Cayley graph on SmallGroup(301,1)](records/K3_K39_n301.md) | 2026-12-17 |
| **R(K3, K40) ≥ 313** | 305 | – | [`K3_K40_n312.g6`](graphs/K3_K40_n312.g6) | [Cayley graph on SmallGroup(312,14)](records/K3_K40_n312.md) | 2026-12-16 |
| **R(K3, K41) ≥ 325** | 317 | – | [`K3_K41_n324.g6`](graphs/K3_K41_n324.g6) | [Cayley graph on SmallGroup(324,45)](records/K3_K41_n324.md) | 2026-12-16 |
| **R(K3, K42) ≥ 341** | 327 | – | [`K3_K42_n340.g6`](graphs/K3_K42_n340.g6) | [Cayley graph on (C5 × C17) ⋊ C4](records/K3_K42_n340.md) | 2026-12-20 |
| **R(K3, K43) ≥ 349** | 340 | – | [`K3_K43_n348.g6`](graphs/K3_K43_n348.g6) | [Cayley graph on A₄ × C₂₉](records/K3_K43_n348.md) | 2026-12-17 |
| **R(K3, K44) ≥ 365** | 348 | – | [`K3_K44_n364.g6`](graphs/K3_K44_n364.g6) | [Cayley graph on (C₇ × C₁₃) ⋊ C₄](records/K3_K44_n364.md) | 2026-12-17 |
| **R(K3, K45) ≥ 373** | 364 | – | [`K3_K45_n372.g6`](graphs/K3_K45_n372.g6) | [Cayley graph on A₄ × C₃₁](records/K3_K45_n372.md) | 2026-12-17 |
| **R(K3, K46) ≥ 391** | 371 | – | [`K3_K46_n390.g6`](graphs/K3_K46_n390.g6) | [Cayley graph on SmallGroup(390,2)](records/K3_K46_n390.md) | 2026-12-17 |
| **R(K3, K47) ≥ 401** | 385 | – | [`K3_K47_n400.g6`](graphs/K3_K47_n400.g6) | [Cayley graph on (C₁₀ × C₅) ⋊ C₈](records/K3_K47_n400.md) | 2026-12-17 |
| **R(K3, K48) ≥ 409** | 391 | – | [`K3_K48_n408.g6`](graphs/K3_K48_n408.g6) | [Cayley graph on A₄ × C₃₄](records/K3_K48_n408.md) | 2026-12-17 |
| **R(K3, K49) ≥ 433** | 411 | – | [`K3_K49_n432.g6`](graphs/K3_K49_n432.g6) | [Cayley graph on (V₄ × C₁₈) ⋊ C₆](records/K3_K49_n432.md) | 2026-12-17 |
| **R(K3, K51) ≥ 445** (checked once) | 418 | – | [`K3_K51_n444.g6`](graphs/K3_K51_n444.g6) | [Cayley graph on A₄ × C37](records/K3_K51_n444.md) | 2026-12-22 |
| **R(K3, K52) ≥ 457** (checked once) | 422 | – | [`K3_K52_n456.g6`](graphs/K3_K52_n456.g6) | [Cayley graph on A₄ × C38](records/K3_K52_n456.md) | 2026-12-22 |
| **R(K3, K53) ≥ 469** (checked once) | 428 | – | [`K3_K53_n468.g6`](graphs/K3_K53_n468.g6) | [Cayley graph on A₄ × C39](records/K3_K53_n468.md) | 2026-12-22 |
| **R(K3, K55) ≥ 505** (checked once) | 439 | – | [`K3_K55_n504.g6`](graphs/K3_K55_n504.g6) | [Cayley graph on A₄ × C42](records/K3_K55_n504.md) | 2026-12-23 |
| **R(K4, K11) ≥ 103** | 102 | 170 [AnM2/AnM3] | [`K4_K11_n102.g6`](graphs/K4_K11_n102.g6) | [Tabu search, AlphaEvolve R(4,13) method](records/K4_K11_n102.md) | 2026-12-10 |
| **R(K4, K14) ≥ 152** | 148 | 307 [AnM2/AnM3] | [`K4_K14_n151.g6`](graphs/K4_K14_n151.g6) | [Simulated annealing](records/K4_K14_n151.md) | 2026-12-12 |
| **R(K4, K15) ≥ 165** | 163 | 364 [AnM2/AnM3] | [`K4_K15_n164.g6`](graphs/K4_K15_n164.g6) | [Tabu search, adapted from AlphaEvolve](records/K4_K15_n164.md) | 2026-12-13 |
| **R(K4, K18) ≥ 215** | 211 | – | [`K4_K18_n214.g6`](graphs/K4_K18_n214.g6) | [Tabu search](records/K4_K18_n214.md) | 2026-12-12 |
| **R(K4, K19) ≥ 253** | 219 | – | [`K4_K19_n252.g6`](graphs/K4_K19_n252.g6) | [Circulant on Z252 (multiplier orbits)](records/K4_K19_n252.md) | 2026-12-02 |
| **R(K4, K24) ≥ 371** | 324 | – | [`K4_K24_n370.g6`](graphs/K4_K24_n370.g6) | [Vertex and edge repair on the quartic graph](records/K4_K24_n370.md) | 2026-12-22 |
| **R(K4, K32) ≥ 572** (checked once) | 551 | – | [`K4_K32_n571.g6`](graphs/K4_K32_n571.g6) | [Fifth powers modulo 571](records/K4_K32_n571.md) | 2026-12-21 |
| **R(K4, K33) ≥ 602** (checked once) | 565 | – | [`K4_K33_n601.g6`](graphs/K4_K33_n601.g6) | [Fifth powers modulo 601](records/K4_K33_n601.md) | 2026-12-21 |
| **R(K4, K34) ≥ 632** (checked once) | 576 | – | [`K4_K34_n631.g6`](graphs/K4_K34_n631.g6) | [Fifth powers modulo 631](records/K4_K34_n631.md) | 2026-12-21 |
| **R(K4, K36) ≥ 762** (checked once) | 611 | – | [`K4_K36_n761.g6`](graphs/K4_K36_n761.g6) | [Fifth powers modulo 761](records/K4_K36_n761.md) | 2026-12-21 |
| **R(K4, K40) ≥ 942** (checked once) | 671 | – | [`K4_K40_n941.g6`](graphs/K4_K40_n941.g6) | [Fifth powers modulo 941](records/K4_K40_n941.md) | 2026-12-22 |
| **R(K5, K12) ≥ 225** | 203 | 672 [AnM3/AnM4] | [`K5_K12_n224.g6`](graphs/K5_K12_n224.g6) | [Cayley graph on Z16 × Z2 × Z7 (multiplier orbits)](records/K5_K12_n224.md) | 2026-11-24 |
| **R(K5, K13) ≥ 241** (checked once) | 233 | 860 [AnM3/AnM4] | [`K5_K13_n240.g6`](graphs/K5_K13_n240.g6) | [Projective cubes over F79](records/K5_K13_n240.md) | 2026-12-22 |
| **R(K5, K14) ≥ 271** (checked once) | 267 | 1081 [AnM3/AnM4] | [`K5_K14_n270.g6`](graphs/K5_K14_n270.g6) | [One ordered lift on 45 points](records/K5_K14_n270.md) | 2026-12-21 |
| **R(K5, K16) ≥ 337** (checked once) | 323 | – | [`K5_K16_n336.g6`](graphs/K5_K16_n336.g6) | [One ordered lift on 56 points](records/K5_K16_n336.md) | 2026-12-21 |
| **R(K5, K18) ≥ 421** (checked once) | 396 | – | [`K5_K18_n420.g6`](graphs/K5_K18_n420.g6) | [One ordered lift on 70 points](records/K5_K18_n420.md) | 2026-12-21 |
| **R(K5, K19) ≥ 469** (checked once) | 411 | – | [`K5_K19_n468.g6`](graphs/K5_K19_n468.g6) | [One ordered lift on 78 points](records/K5_K19_n468.md) | 2026-12-21 |
| **R(K5, K20) ≥ 505** (checked once) | 461 | – | [`K5_K20_n504.g6`](graphs/K5_K20_n504.g6) | [One ordered lift on 84 points](records/K5_K20_n504.md) | 2026-12-21 |
| **R(K5, K21) ≥ 565** (checked once) | 501 | – | [`K5_K21_n564.g6`](graphs/K5_K21_n564.g6) | [One ordered lift on 94 points](records/K5_K21_n564.md) | 2026-12-21 |
| **R(K5, K22) ≥ 601** (checked once) | 541 | – | [`K5_K22_n600.g6`](graphs/K5_K22_n600.g6) | [One ordered lift on 100 points](records/K5_K22_n600.md) | 2026-12-21 |
| **R(K5, K23) ≥ 637** (checked once) | 551 | – | [`K5_K23_n636.g6`](graphs/K5_K23_n636.g6) | [One ordered lift on 106 points](records/K5_K23_n636.md) | 2026-12-21 |
| **R(K5, K24) ≥ 685** (checked once) | 606 | – | [`K5_K24_n684.g6`](graphs/K5_K24_n684.g6) | [One ordered lift on 114 points](records/K5_K24_n684.md) | 2026-12-21 |
| **R(K5, K25) ≥ 727** (checked once) | 651 | – | [`K5_K25_n726.g6`](graphs/K5_K25_n726.g6) | [One ordered lift on 121 points](records/K5_K25_n726.md) | 2026-12-21 |
| **R(K5, K26) ≥ 757** (checked once) | 701 | – | [`K5_K26_n756.g6`](graphs/K5_K26_n756.g6) | [One ordered lift on 126 points](records/K5_K26_n756.md) | 2026-12-21 |
| **R(K5, K27) ≥ 919** (checked once) | 751 | – | [`K5_K27_n918.g6`](graphs/K5_K27_n918.g6) | [Layer attachment over F457](records/K5_K27_n918.md) | 2026-12-22 |
| **R(K5, K28) ≥ 937** (checked once) | 796 | – | [`K5_K28_n936.g6`](graphs/K5_K28_n936.g6) | [Projective fourth powers over F233](records/K5_K28_n936.md) | 2026-12-20 |
| **R(K5, K29) ≥ 1129** (checked once) | 826 | – | [`K5_K29_n1128.g6`](graphs/K5_K29_n1128.g6) | [Projective fourth powers over F281](records/K5_K29_n1128.md) | 2026-12-20 |
| **R(K5, K30) ≥ 1375** (checked once) | 881 | – | [`K5_K30_n1374.g6`](graphs/K5_K30_n1374.g6) | [Layer attachment over F457](records/K5_K30_n1374.md) | 2026-12-22 |
| **R(K5, K31) ≥ 1833** (checked once) | 901 | – | [`K5_K31_n1832.g6`](graphs/K5_K31_n1832.g6) | [Projective fourth powers over F457](records/K5_K31_n1832.md) | 2026-12-21 |
| **R(K6, K18) ≥ 772** (checked once) | 614 | – | [`K6_K18_n771.g6`](graphs/K6_K18_n771.g6) | [Projective cubes over F256](records/K6_K18_n771.md) | 2026-12-22 |
| **R(K7, K14) ≥ 557** | 553 | 9260 [AnM2/AnM3] | [`K7_K14_n556.g6`](graphs/K7_K14_n556.g6) | [Tabu repair of a four-copy construction](records/K7_K14_n556.md) | 2026-12-13 |
| **R(K7, K20) ≥ 1033** (checked once) | 961 | – | [`K7_K20_n1032.g6`](graphs/K7_K20_n1032.g6) | [Hermitian cubic graph over F49](records/K7_K20_n1032.md) | 2026-12-22 |
| **R(K7, K22) ≥ 1501** (checked once) | 1226 | – | [`K7_K22_n1500.g6`](graphs/K7_K22_n1500.g6) | [Projective cubes over F499](records/K7_K22_n1500.md) | 2026-12-22 |
| **R(K7, K24) ≥ 1763** (checked once) | 1273 | – | [`K7_K24_n1762.g6`](graphs/K7_K24_n1762.g6) | [Layer attachment over F877](records/K7_K24_n1762.md) | 2026-12-22 |
| **R(K7, K25) ≥ 2635** (checked once) | 1385 | – | [`K7_K25_n2634.g6`](graphs/K7_K25_n2634.g6) | [Projective cubes over F877](records/K7_K25_n2634.md) | 2026-12-22 |
| **R(K8, K23) ≥ 1778** (checked once) | 1677 | – | [`K8_K23_n1777.g6`](graphs/K8_K23_n1777.g6) | [Cubic residues modulo 1777](records/K8_K23_n1777.md) | 2026-12-18 |
| **R(K8, K25) ≥ 2720** (checked once) | 2449 | – | [`K8_K25_n2719.g6`](graphs/K8_K25_n2719.g6) | [Cubic residues modulo 2719](records/K8_K25_n2719.md) | 2026-12-19 |
| **R(K9, K15) ≥ 1153** (checked once) | 1125 | – | [`K9_K15_n1152.g6`](graphs/K9_K15_n1152.g6) | [Two ordered lifts on 32 points](records/K9_K15_n1152.md) | 2026-12-21 |
| **R(K9, K16) ≥ 1369** (checked once) | 1165 | – | [`K9_K16_n1368.g6`](graphs/K9_K16_n1368.g6) | [Two ordered lifts on 38 points](records/K9_K16_n1368.md) | 2026-12-21 |
| **R(K9, K17) ≥ 1621** (checked once) | 1411 | – | [`K9_K17_n1620.g6`](graphs/K9_K17_n1620.g6) | [Two ordered lifts on 45 points](records/K9_K17_n1620.md) | 2026-12-21 |
| **R(K9, K18) ≥ 1729** (checked once) | 1549 | – | [`K9_K18_n1728.g6`](graphs/K9_K18_n1728.g6) | [Two ordered lifts on 48 points](records/K9_K18_n1728.md) | 2026-12-21 |
| **R(K9, K19) ≥ 1945** (checked once) | 1581 | – | [`K9_K19_n1944.g6`](graphs/K9_K19_n1944.g6) | [Two ordered lifts on 54 points](records/K9_K19_n1944.md) | 2026-12-21 |
| **R(K9, K20) ≥ 2197** (checked once) | 1641 | – | [`K9_K20_n2196.g6`](graphs/K9_K20_n2196.g6) | [Two ordered lifts on 61 points](records/K9_K20_n2196.md) | 2026-12-21 |
| **R(K9, K21) ≥ 2449** (checked once) | 1841 | – | [`K9_K21_n2448.g6`](graphs/K9_K21_n2448.g6) | [Two ordered lifts on 68 points](records/K9_K21_n2448.md) | 2026-12-21 |
| **R(K9, K22) ≥ 2809** (checked once) | 2001 | – | [`K9_K22_n2808.g6`](graphs/K9_K22_n2808.g6) | [Two ordered lifts on 78 points](records/K9_K22_n2808.md) | 2026-12-21 |
| **R(K9, K23) ≥ 2881** (checked once) | 2161 | – | [`K9_K23_n2880.g6`](graphs/K9_K23_n2880.g6) | [Two ordered lifts on 80 points](records/K9_K23_n2880.md) | 2026-12-21 |
| **R(K9, K24) ≥ 3133** (checked once) | 2201 | – | [`K9_K24_n3132.g6`](graphs/K9_K24_n3132.g6) | [Two ordered lifts on 87 points](records/K9_K24_n3132.md) | 2026-12-21 |
| **R(K9, K25) ≥ 3313** (checked once) | 3265 | – | [`K9_K25_n3312.g6`](graphs/K9_K25_n3312.g6) | [Two ordered lifts on 92 points](records/K9_K25_n3312.md) | 2026-12-21 |
| **R(K10, K23) ≥ 3025** (checked once) | 2913 | – | [`K10_K23_n3024.g6`](graphs/K10_K23_n3024.g6) | [Two ordered lifts on 84 points](records/K10_K23_n3024.md) | 2026-12-21 |
| **R(K10, K24) ≥ 3385** (checked once) | 2937 | – | [`K10_K24_n3384.g6`](graphs/K10_K24_n3384.g6) | [Two ordered lifts on 94 points](records/K10_K24_n3384.md) | 2026-12-21 |

## Records involving K − e

| Bound | Before | Upper bound | Witness | How it was found | Found |
|---|---|---|---|---|---|
| **R(K3, K11-e) ≥ 43** | 42 | 45 [GoeR2] | [`K3_K11e_n42.g6`](graphs/K3_K11e_n42.g6) | [Vertex ladder with tabu repair (cold start)](records/K3_K11e_n42.md) | 2026-12-03 |
| **R(K3, K16-e) ≥ 75** | 74 | 91 [GoeR2] | [`K3_K16e_n74.g6`](graphs/K3_K16e_n74.g6) | [Simulated annealing under Z27 symmetry](records/K3_K16e_n74.md) | 2026-12-10 |
| **R(K3, K18-e) ≥ 94** | 93 | – | [`K3_K18e_n93.g6`](graphs/K3_K18e_n93.g6) | [Tabu search, adapted from AlphaEvolve](records/K3_K18e_n93.md) | 2026-12-12 |
| **R(K3, K22-e) ≥ 123** | 122 | – | [`K3_K22e_n122.g6`](graphs/K3_K22e_n122.g6) | [2-block voltage lift over Z61](records/K3_K22e_n122.md) | 2026-12-03 |
| **R(K4-e, K9) ≥ 43** | 41 | 53 [BZ2] | [`K4e_K9_n42.g6`](graphs/K4e_K9_n42.g6) | [Simulated annealing under an imposed Z6 symmetry (cold start)](records/K4e_K9_n42.md) | 2026-12-03 |
| **R(K4-e, K11-e) ≥ 50** | 49 | 73 [BZ2] | [`K4e_K11e_n49.g6`](graphs/K4e_K11e_n49.g6) | [Simulated annealing under an imposed Z3 symmetry (cold start)](records/K4e_K11e_n49.md) | 2026-12-03 |
| **R(K4-e, K11) ≥ 57** | 52 | – | [`K4e_K11_n56.g6`](graphs/K4e_K11_n56.g6) | [Simulated annealing under an imposed Z4 symmetry (cold start)](records/K4e_K11_n56.md) | 2026-12-03 |
| **R(K4-e, K12) ≥ 65** | 58 | – | [`K4e_K12_n64.g6`](graphs/K4e_K12_n64.g6) | [Simulated annealing from a near-miss (warm start)](records/K4e_K12_n64.md) | 2026-12-03 |
| **R(K4-e, K13) ≥ 71** | 61 | – | [`K4e_K13_n70.g6`](graphs/K4e_K13_n70.g6) | [A six-vertex attachment to the 64-vertex graph](records/K4e_K13_n70.md) | 2026-12-23 |
| **R(K4-e, K14) ≥ 77** | 67 | – | [`K4e_K14_n76.g6`](graphs/K4e_K14_n76.g6) | [Vertex ladder with tabu repair from the previous record graph](records/K4e_K14_n76.md) | 2026-12-05 |
| **R(K4-e, K15) ≥ 83** | 74 | – | [`K4e_K15_n82.g6`](graphs/K4e_K15_n82.g6) | [Simulated annealing under an imposed Z8 symmetry (cold start)](records/K4e_K15_n82.md) | 2026-12-03 |
| **R(K4-e, K16-e) ≥ 85** | 82 | – | [`K4e_K16e_n84.g6`](graphs/K4e_K16e_n84.g6) | [Simulated annealing under an imposed Z21 symmetry (cold start)](records/K4e_K16e_n84.md) | 2026-12-03 |
| **R(K4-e, K16) ≥ 90** | 82 | – | [`K4e_K16_n89.g6`](graphs/K4e_K16_n89.g6) | [Simulated annealing under an imposed Z22 symmetry (cold start)](records/K4e_K16_n89.md) | 2026-12-03 |
| **R(K4-e, K17-e) ≥ 91** | 83 | – | [`K4e_K17e_n90.g6`](graphs/K4e_K17e_n90.g6) | [Simulated annealing under an imposed symmetry of order 30 (cold start)](records/K4e_K17e_n90.md) | 2026-12-03 |
| **R(K4-e, K17) ≥ 99** | 93 | – | [`K4e_K17_n98.g6`](graphs/K4e_K17_n98.g6) | [Simulated annealing under an imposed symmetry of order 14 (cold start)](records/K4e_K17_n98.md) | 2026-12-03 |
| **R(K4-e, K18) ≥ 105** | 101 | – | [`K4e_K18_n104.g6`](graphs/K4e_K18_n104.g6) | [Simulated annealing under an imposed Z26 symmetry (cold start)](records/K4e_K18_n104.md) | 2026-12-03 |
| **R(K4-e, K19-e) ≥ 109** | 101 | – | [`K4e_K19e_n108.g6`](graphs/K4e_K19e_n108.g6) | [Cayley graph on SmallGroup(108,18)](records/K4e_K19e_n108.md) | 2026-11-27 |
| **R(K4-e, K19) ≥ 118** (checked once) | 106 | – | [`K4e_K19_n117.g6`](graphs/K4e_K19_n117.g6) | [Cayley graph on SmallGroup(117,1)](records/K4e_K19_n117.md) | 2026-12-21 |
| **R(K4-e, K20) ≥ 122** | 111 | – | [`K4e_K20_n121.g6`](graphs/K4e_K20_n121.g6) | [Four vertices on SmallGroup(117,1)](records/K4e_K20_n121.md) | 2026-12-21 |
| **R(K4-e, K21-e) ≥ 127** (checked once) | 111 | – | [`K4e_K21e_n126.g6`](graphs/K4e_K21e_n126.g6) | [Cayley graph on SmallGroup(126,1)](records/K4e_K21e_n126.md) | 2026-12-21 |
| **R(K4-e, K21) ≥ 133** | 122 | – | [`K4e_K21_n132.g6`](graphs/K4e_K21_n132.g6) | [One-vertex extension with edge repair](records/K4e_K21_n132.md) | 2026-12-21 |
| **R(K4-e, K22) ≥ 145** | 131 | – | [`K4e_K22_n144.g6`](graphs/K4e_K22_n144.g6) | [Cayley graph on SmallGroup(144,55)](records/K4e_K22_n144.md) | 2026-12-02 |
| **R(K4-e, K23) ≥ 153** | 141 | – | [`K4e_K23_n152.g6`](graphs/K4e_K23_n152.g6) | [One-vertex extension with edge repair](records/K4e_K23_n152.md) | 2026-12-21 |
| **R(K4-e, K24) ≥ 163** | 151 | – | [`K4e_K24_n162.g6`](graphs/K4e_K24_n162.g6) | [Cayley graph on SmallGroup(162,35)](records/K4e_K24_n162.md) | 2026-12-02 |
| **R(K4-e, K25) ≥ 172** | 160 | – | [`K4e_K25_n171.g6`](graphs/K4e_K25_n171.g6) | [Cayley graph on SmallGroup(171,3)](records/K4e_K25_n171.md) | 2026-12-02 |
| **R(K4-e, K26) ≥ 181** (checked once) | 164 | – | [`K4e_K26_n180.g6`](graphs/K4e_K26_n180.g6) | [Cayley graph on SmallGroup(180,8)](records/K4e_K26_n180.md) | 2026-12-21 |
| **R(K4-e, K27) ≥ 193** (checked once) | 172 | – | [`K4e_K27_n192.g6`](graphs/K4e_K27_n192.g6) | [Cayley graph on SmallGroup(192,4)](records/K4e_K27_n192.md) | 2026-12-21 |
| **R(K4-e, K28) ≥ 206** (checked once) | 181 | – | [`K4e_K28_n205.g6`](graphs/K4e_K28_n205.g6) | [Cayley graph on C41 ⋊ C5 with action by 37](records/K4e_K28_n205.md) | 2026-12-23 |
| **R(K4-e, K29) ≥ 221** (checked once) | 194 | – | [`K4e_K29_n220.g6`](graphs/K4e_K29_n220.g6) | [Cayley graph on C11 ⋊ C20 with action by 6](records/K4e_K29_n220.md) | 2026-12-23 |
| **R(K4-e, K30) ≥ 226** (checked once) | 199 | – | [`K4e_K30_n225.g6`](graphs/K4e_K30_n225.g6) | [Cayley graph on SmallGroup(225,3)](records/K4e_K30_n225.md) | 2026-12-21 |
| **R(K4-e, K31) ≥ 235** (checked once) | 210 | – | [`K4e_K31_n234.g6`](graphs/K4e_K31_n234.g6) | [Double of the 117-vertex Cayley graph](records/K4e_K31_n234.md) | 2026-12-21 |
| **R(K4-e, K32) ≥ 254** (checked once) | 219 | – | [`K4e_K32_n253.g6`](graphs/K4e_K32_n253.g6) | [Cayley graph on C23 ⋊ C11 with action by 12](records/K4e_K32_n253.md) | 2026-12-23 |
| **R(K4-e, K33) ≥ 261** (checked once) | 241 | – | [`K4e_K33_n260.g6`](graphs/K4e_K33_n260.g6) | [Cayley graph on C65 ⋊ C4 with action by 31](records/K4e_K33_n260.md) | 2026-12-23 |
| **R(K4-e, K34) ≥ 269** (checked once) | 245 | – | [`K4e_K34_n268.g6`](graphs/K4e_K34_n268.g6) | [Extension with a diamond-free attachment](records/K4e_K34_n268.md) | 2026-12-21 |
| **R(K4-e, K35) ≥ 280** (checked once) | 253 | – | [`K4e_K35_n279.g6`](graphs/K4e_K35_n279.g6) | [Cayley graph on C31 ⋊ C9 with action by 5](records/K4e_K35_n279.md) | 2026-12-23 |
| **R(K4-e, K36) ≥ 289** (checked once) | 261 | – | [`K4e_K36_n288.g6`](graphs/K4e_K36_n288.g6) | [Double of the 144-vertex Cayley graph](records/K4e_K36_n288.md) | 2026-12-21 |
| **R(K4-e, K37) ≥ 306** (checked once) | 272 | – | [`K4e_K37_n305.g6`](graphs/K4e_K37_n305.g6) | [Cayley graph on C61 ⋊ C5 with action by 34](records/K4e_K37_n305.md) | 2026-12-23 |
| **R(K4-e, K38) ≥ 311** (checked once) | 281 | – | [`K4e_K38_n310.g6`](graphs/K4e_K38_n310.g6) | [Cayley graph on C31 ⋊ C10 with action by 29](records/K4e_K38_n310.md) | 2026-12-23 |
| **R(K4-e, K39) ≥ 321** (checked once) | 294 | – | [`K4e_K39_n320.g6`](graphs/K4e_K39_n320.g6) | [Cayley graph on C5 ⋊ C64 with action by 3](records/K4e_K39_n320.md) | 2026-12-23 |
| **R(K4-e, K40) ≥ 343** (checked once) | 305 | – | [`K4e_K40_n342.g6`](graphs/K4e_K40_n342.g6) | [Cayley graph on C19 ⋊ C18 with action by 2](records/K4e_K40_n342.md) | 2026-12-23 |
| **R(K4-e, K41) ≥ 356** (checked once) | 317 | – | [`K4e_K41_n355.g6`](graphs/K4e_K41_n355.g6) | [Cayley graph on C71 ⋊ C5 with action by 5](records/K4e_K41_n355.md) | 2026-12-23 |
| **R(K4-e, K43) ≥ 365** (checked once) | 340 | – | [`K4e_K43_n364.g6`](graphs/K4e_K43_n364.g6) | [Extension with a diamond-free attachment](records/K4e_K43_n364.md) | 2026-12-21 |
| **R(K4-e, K44) ≥ 373** (checked once) | 348 | – | [`K4e_K44_n372.g6`](graphs/K4e_K44_n372.g6) | [Extension with a diamond-free attachment](records/K4e_K44_n372.md) | 2026-12-21 |
| **R(K4-e, K45) ≥ 377** (checked once) | 364 | – | [`K4e_K45_n376.g6`](graphs/K4e_K45_n376.g6) | [Extension with a diamond-free attachment](records/K4e_K45_n376.md) | 2026-12-21 |
| **R(K4, K13-e) ≥ 132** | 129 | – | [`K4_K13e_n131.g6`](graphs/K4_K13e_n131.g6) | [Tabu search (AlphaEvolve's R(4,13) method)](records/K4_K13e_n131.md) | 2026-12-05 |
| **R(K4, K14-e) ≥ 141** | 139 | – | [`K4_K14e_n140.g6`](graphs/K4_K14e_n140.g6) | [Vertex ladder (AlphaEvolve's R(4,15) method)](records/K4_K14e_n140.md) | 2026-12-05 |
| **R(K4, K17-e) ≥ 200** | 174 | – | [`K4_K17e_n199.g6`](graphs/K4_K17e_n199.g6) | [Circulant on Z199 (multiplier orbits)](records/K4_K17e_n199.md) | 2026-11-26 |
| **R(K4, K18-e) ≥ 203** | 200 | – | [`K4_K18e_n202.g6`](graphs/K4_K18e_n202.g6) | [Z199 circulant plus three clones of a triangle](records/K4_K18e_n202.md) | 2026-12-05 |
| **R(K4, K19-e) ≥ 217** | 211 | – | [`K4_K19e_n216.g6`](graphs/K4_K19e_n216.g6) | [Cayley graph on SmallGroup(216,46)](records/K4_K19e_n216.md) | 2026-12-02 |
| **R(K4, K22-e) ≥ 282** | 257 | – | [`K4_K22e_n281.g6`](graphs/K4_K22e_n281.g6) | [Quartic-residue graph on Z281 (known graph, new cell)](records/K4_K22e_n281.md) | 2026-12-02 |
| **R(K4, K25-e) ≥ 458** | 324 | – | [`K4_K25e_n457.g6`](graphs/K4_K25e_n457.g6) | [Lindsay–Cain quartic-residue graph on Z457 (known graph, new cell)](records/K4_K25e_n457.md) | 2026-12-02 |
| **R(K5-e, K8-e) ≥ 68** | 66 | 91 [BZ3] | [`K5e_K8e_n67.g6`](graphs/K5e_K8e_n67.g6) | [SAT ladder from the 66-vertex record](records/K5e_K8e_n67.md) | 2026-11-20 |
| **R(K5-e, K8) ≥ 73** | 69 | 117 [BZ3] | [`K5e_K8_n72.g6`](graphs/K5e_K8_n72.g6) | [SAT ladder from the 71-vertex record](records/K5e_K8_n72.md) | 2026-11-20 |
| **R(K5-e, K9-e) ≥ 77** | 71 | 136 [Ea1] | [`K5e_K9e_n76.g6`](graphs/K5e_K9e_n76.g6) | [VO64 ⊔ octahedron, then a SAT ladder](records/K5e_K9e_n76.md) | 2026-11-19 |
| **R(K5-e, K9) ≥ 83** | 75 | 169 [BZ3] | [`K5e_K9_n82.g6`](graphs/K5e_K9_n82.g6) | [Vertex ladder with tabu repair from the previous record graph](records/K5e_K9_n82.md) | 2026-12-06 |
| **R(K5-e, K10-e) ≥ 97** | 77 | 188 [BZ3] | [`K5e_K10e_n96.g6`](graphs/K5e_K10e_n96.g6) | [Cayley graph on SmallGroup(96,12)](records/K5e_K10e_n96.md) | 2026-11-21 |
| **R(K5-e, K10) ≥ 100** | 92 | – | [`K5e_K10_n99.g6`](graphs/K5e_K10_n99.g6) | [Tabu search from a near-miss (warm start)](records/K5e_K10_n99.md) | 2026-12-06 |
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
| **R(K5-e, K19-e) ≥ 241** | 211 | – | [`K5e_K19e_n240.g6`](graphs/K5e_K19e_n240.g6) | [Two-block voltage lift over SmallGroup(120,15)](records/K5e_K19e_n240.md) | 2026-12-05 |
| **R(K5-e, K19) ≥ 257** | 219 | – | [`K5e_K19_n256.g6`](graphs/K5e_K19_n256.g6) | [Cayley graph on SmallGroup(256,26644)](records/K5e_K19_n256.md) | 2026-12-02 |
| **R(K5-e, K20) ≥ 262** | 252 | – | [`K5e_K20_n261.g6`](graphs/K5e_K20_n261.g6) | [Circulant on Z261 (multiplier orbits)](records/K5e_K20_n261.md) | 2026-12-03 |
| **R(K5-e, K21) ≥ 274** | 257 | – | [`K5e_K21_n273.g6`](graphs/K5e_K21_n273.g6) | [Circulant on Z273 (multiplier orbits)](records/K5e_K21_n273.md) | 2026-12-05 |
| **R(K5-e, K22-e) ≥ 295** | 257 | – | [`K5e_K22e_n294.g6`](graphs/K5e_K22e_n294.g6) | [Cayley graph on the dihedral group D147](records/K5e_K22e_n294.md) | 2026-12-05 |
| **R(K5-e, K22) ≥ 316** | 314 | – | [`K5e_K22_n315.g6`](graphs/K5e_K22_n315.g6) | [Circulant on Z315 (multiplier orbits)](records/K5e_K22_n315.md) | 2026-12-05 |
| **R(K5-e, K23-e) ≥ 329** (checked once) | 314 | – | [`K5e_K23e_n328.g6`](graphs/K5e_K23e_n328.g6) | [Projective fourth powers over F81](records/K5e_K23e_n328.md) | 2026-12-20 |
| **R(K5-e, K24) ≥ 382** | 324 | – | [`K5e_K24_n381.g6`](graphs/K5e_K24_n381.g6) | [Circulant on Z381 (multiplier orbits)](records/K5e_K24_n381.md) | 2026-12-04 |
| **R(K5, K6-e) ≥ 49** | 43 | 59 [Ea1] | [`K5_K6e_n48.g6`](graphs/K5_K6e_n48.g6) | [Vertex ladder with tabu repair from an earlier graph](records/K5_K6e_n48.md) | 2026-12-04 |
| **R(K5, K17-e) ≥ 385** (checked once) | 323 | – | [`K5_K17e_n384.g6`](graphs/K5_K17e_n384.g6) | [Projective cubes over F127](records/K5_K17e_n384.md) | 2026-12-22 |
| **R(K6-e, K7-e) ≥ 71** | 66 | 124 [LidP] | [`K6e_K7e_n70.g6`](graphs/K6e_K7e_n70.g6) | [Vertex ladder with tabu repair from the previous record graph](records/K6e_K7e_n70.md) | 2026-12-05 |
| **R(K6-e, K11-e) ≥ 151** | 149 | 757 [BZ3] | [`K6e_K11e_n150.g6`](graphs/K6e_K11e_n150.g6) | [Cayley graph on SmallGroup(150,11)](records/K6e_K11e_n150.md) | 2026-11-29 |
| **R(K6-e, K13) ≥ 257** | 233 | – | [`K6e_K13_n256.g6`](graphs/K6e_K13_n256.g6) | [Cayley graph on SmallGroup(256,5610)](records/K6e_K13_n256.md) | 2026-12-03 |
| **R(K6-e, K14) ≥ 284** | 267 | – | [`K6e_K14_n283.g6`](graphs/K6e_K14_n283.g6) | [Cubic-residue graph on Z283 (cyclotomic graph, new cell)](records/K6e_K14_n283.md) | 2026-12-02 |
| **R(K6-e, K16) ≥ 368** | 293 | – | [`K6e_K16_n367.g6`](graphs/K6e_K16_n367.g6) | [Cubic-residue graph on Z367 (cyclotomic graph, new cell)](records/K6e_K16_n367.md) | 2026-12-02 |
| **R(K6, K8-e) ≥ 117** | 115 | 353 [BZ4] | [`K6_K8e_n116.g6`](graphs/K6_K8e_n116.g6) | [Circulant on Z116](records/K6_K8e_n116.md) | 2026-11-21 |
| **R(K6, K9-e) ≥ 146** | 135 | 615 [BZ3] | [`K6_K9e_n145.g6`](graphs/K6_K9e_n145.g6) | [Circulant on Z145 (multiplier orbits)](records/K6_K9e_n145.md) | 2026-11-24 |
| **R(K6, K16-e) ≥ 421** (checked once) | 413 | – | [`K6_K16e_n420.g6`](graphs/K6_K16e_n420.g6) | [Projective cubes over F139](records/K6_K16e_n420.md) | 2026-12-22 |
| **R(K6, K21-e) ≥ 884** | 878 | – | [`K6_K21e_n883.g6`](graphs/K6_K21e_n883.g6) | [Circulant on Z883, multiplier 8](records/K6_K21e_n883.md) | 2026-12-10 |
| **R(K7-e, K7) ≥ 117** | 115 | 364 [BZ4] | [`K7e_K7_n116.g6`](graphs/K7e_K7_n116.g6) | [Circulant on Z116 (multiplier orbits)](records/K7e_K7_n116.md) | 2026-11-25 |
| **R(K7-e, K8-e) ≥ 126** | 115 | 432 [BZ3] | [`K7e_K8e_n125.g6`](graphs/K7e_K8e_n125.g6) | [Cayley graph on GF(125)+ = Z5^3 (field orbits)](records/K7e_K8e_n125.md) | 2026-11-25 |
| **R(K7-e, K9) ≥ 193** | 183 | 1053 [BZ3] | [`K7e_K9_n192.g6`](graphs/K7e_K9_n192.g6) | [2-block voltage lift over SmallGroup(96,160)](records/K7e_K9_n192.md) | 2026-11-27 |
| **R(K7-e, K19) ≥ 853** (checked once) | 710 | – | [`K7e_K19_n852.g6`](graphs/K7e_K19_n852.g6) | [Projective cubes over F283](records/K7e_K19_n852.md) | 2026-12-22 |
| **R(K7-e, K23) ≥ 1105** (checked once) | 1080 | – | [`K7e_K23_n1104.g6`](graphs/K7e_K23_n1104.g6) | [Projective cubes over F367](records/K7e_K23_n1104.md) | 2026-12-22 |
| **R(K7, K13-e) ≥ 509** | 420 | – | [`K7_K13e_n508.g6`](graphs/K7_K13e_n508.g6) | [Circulant on Z508 (multiplier orbits)](records/K7_K13e_n508.md) | 2026-12-02 |
| **R(K8-e, K9) ≥ 257** | 252 | 2293 [BZ3] | [`K8e_K9_n256.g6`](graphs/K8e_K9_n256.g6) | [Cayley graph on SmallGroup(256,5610)](records/K8e_K9_n256.md) | 2026-11-25 |
| **R(K8-e, K22-e) ≥ 1238** (checked once) | 1214 | – | [`K8e_K22e_n1237.g6`](graphs/K8e_K22e_n1237.g6) | [Cubic residues modulo 1237](records/K8e_K22e_n1237.md) | 2026-12-18 |
| **R(K8-e, K24) ≥ 1802** (checked once) | 1273 | – | [`K8e_K24_n1801.g6`](graphs/K8e_K24_n1801.g6) | [Cubic residues modulo 1801](records/K8e_K24_n1801.md) | 2026-12-18 |
| **R(K8-e, K25-e) ≥ 1988** (checked once) | 1273 | – | [`K8e_K25e_n1987.g6`](graphs/K8e_K25e_n1987.g6) | [Cubic residues modulo 1987](records/K8e_K25e_n1987.md) | 2026-12-19 |
| **R(K8, K25-e) ≥ 2270** (checked once) | 1950 | – | [`K8_K25e_n2269.g6`](graphs/K8_K25e_n2269.g6) | [Cubic residues modulo 2269](records/K8_K25e_n2269.md) | 2026-12-19 |

## Records from gluing constructions

These witnesses combine smaller graphs. Each page gives the inputs and verification method. See the [copy constructions](proofs/COPIES.md), [optional layers](proofs/OPTIONAL.md) and [four-copy rule](proofs/XXER4_PROOF.md) for the arguments behind the checks.

| Bound | Before | Upper bound | Witness | How it was found | Found |
|---|---|---|---|---|---|
| **R(K3, K70) ≥ 606** (checked once) | 604 | – | [`K3_K70_n605.g6`](graphs/K3_K70_n605.g6) | [Six layers and 5 optional vertices](records/K3_K70_n605.md) | 2026-12-21 |
| **R(K3, K71) ≥ 614** (checked once) | 608 | – | [`K3_K71_n613.g6`](graphs/K3_K71_n613.g6) | [Six layers and 13 optional vertices](records/K3_K71_n613.md) | 2026-12-21 |
| **R(K3, K72) ≥ 623** (checked once) | 612 | – | [`K3_K72_n622.g6`](graphs/K3_K72_n622.g6) | [Six layers and 22 optional vertices](records/K3_K72_n622.md) | 2026-12-21 |
| **R(K3, K74) ≥ 654** (checked once) | 640 | – | [`K3_K74_n653.g6`](graphs/K3_K74_n653.g6) | [Six layers and 5 optional vertices](records/K3_K74_n653.md) | 2026-12-21 |
| **R(K3, K75) ≥ 662** (checked once) | 644 | – | [`K3_K75_n661.g6`](graphs/K3_K75_n661.g6) | [Six layers and 13 optional vertices](records/K3_K75_n661.md) | 2026-12-21 |
| **R(K4-e, K70) ≥ 607** (checked once) | 605 | – | [`K4e_K70_n606.g6`](graphs/K4e_K70_n606.g6) | [Six layers and 6 optional vertices](records/K4e_K70_n606.md) | 2026-12-23 |
| **R(K4-e, K71) ≥ 616** (checked once) | 609 | – | [`K4e_K71_n615.g6`](graphs/K4e_K71_n615.g6) | [Six layers and 15 optional vertices](records/K4e_K71_n615.md) | 2026-12-23 |
| **R(K4-e, K74) ≥ 655** (checked once) | 641 | – | [`K4e_K74_n654.g6`](graphs/K4e_K74_n654.g6) | [Six layers and 6 optional vertices](records/K4e_K74_n654.md) | 2026-12-23 |
| **R(K4-e, K75) ≥ 664** (checked once) | 645 | – | [`K4e_K75_n663.g6`](graphs/K4e_K75_n663.g6) | [Six layers and 15 optional vertices](records/K4e_K75_n663.md) | 2026-12-23 |
| **R(K4, K20) ≥ 259** | 252 | – | [`K4_K20_n258.g6`](graphs/K4_K20_n258.g6) | [Z252 circulant plus a triangle and three clones](records/K4_K20_n258.md) | 2026-12-03 |
| **R(K4, K23) ≥ 320** | 319 | – | [`K4_K23_n319.g6`](graphs/K4_K23_n319.g6) | [Lindsay–Cain Z313 quartic-residue graph plus 6 vertices](records/K4_K23_n319.md) | 2026-11-29 |
| **R(K4, K28) ≥ 517** (checked once) | 516 | – | [`K4_K28_n516.g6`](graphs/K4_K28_n516.g6) | [3 copies and a 3-vertex donor on 510 vertices](records/K4_K28_n516.md) | 2026-12-23 |
| **R(K4, K29) ≥ 525** (checked once) | 521 | – | [`K4_K29_n524.g6`](graphs/K4_K29_n524.g6) | [6 copies and a 8-vertex donor on 510 vertices](records/K4_K29_n524.md) | 2026-12-23 |
| **R(K4, K30) ≥ 538** (checked once) | 531 | – | [`K4_K30_n537.g6`](graphs/K4_K30_n537.g6) | [10 copies and a 17-vertex donor on 510 vertices](records/K4_K30_n537.md) | 2026-12-23 |
| **R(K4, K31) ≥ 549** (checked once) | 539 | – | [`K4_K31_n548.g6`](graphs/K4_K31_n548.g6) | [14 copies and a 24-vertex donor on 510 vertices](records/K4_K31_n548.md) | 2026-12-23 |
| **R(K4, K38) ≥ 776** (checked once) | 649 | – | [`K4_K38_n775.g6`](graphs/K4_K38_n775.g6) | [6 copies and a 8-vertex donor on 761 vertices](records/K4_K38_n775.md) | 2026-12-23 |
| **R(K4, K39) ≥ 789** (checked once) | 661 | – | [`K4_K39_n788.g6`](graphs/K4_K39_n788.g6) | [10 copies and a 17-vertex donor on 761 vertices](records/K4_K39_n788.md) | 2026-12-23 |
| **R(K4, K42) ≥ 956** (checked once) | 703 | – | [`K4_K42_n955.g6`](graphs/K4_K42_n955.g6) | [6 copies and a 8-vertex donor on 941 vertices](records/K4_K42_n955.md) | 2026-12-23 |
| **R(K4, K43) ≥ 969** (checked once) | 727 | – | [`K4_K43_n968.g6`](graphs/K4_K43_n968.g6) | [10 copies and a 17-vertex donor on 941 vertices](records/K4_K43_n968.md) | 2026-12-23 |
| **R(K4, K44) ≥ 980** (checked once) | 738 | – | [`K4_K44_n979.g6`](graphs/K4_K44_n979.g6) | [14 copies and a 24-vertex donor on 941 vertices](records/K4_K44_n979.md) | 2026-12-23 |
| **R(K4, K45) ≥ 995** (checked once) | 747 | – | [`K4_K45_n994.g6`](graphs/K4_K45_n994.g6) | [18 copies and a 35-vertex donor on 941 vertices](records/K4_K45_n994.md) | 2026-12-23 |
| **R(K4, K46) ≥ 1012** (checked once) | 792 | – | [`K4_K46_n1011.g6`](graphs/K4_K46_n1011.g6) | [22 copies and a 48-vertex donor on 941 vertices](records/K4_K46_n1011.md) | 2026-12-23 |
| **R(K4, K47) ≥ 1025** (checked once) | 798 | – | [`K4_K47_n1024.g6`](graphs/K4_K47_n1024.g6) | [25 copies and a 58-vertex donor on 941 vertices](records/K4_K47_n1024.md) | 2026-12-23 |
| **R(K4, K48) ≥ 1042** (checked once) | 845 | – | [`K4_K48_n1041.g6`](graphs/K4_K48_n1041.g6) | [28 copies and a 72-vertex donor on 941 vertices](records/K4_K48_n1041.md) | 2026-12-23 |
| **R(K4, K49) ≥ 1062** (checked once) | 939 | – | [`K4_K49_n1061.g6`](graphs/K4_K49_n1061.g6) | [29 copies and a 91-vertex donor on 941 vertices](records/K4_K49_n1061.md) | 2026-12-23 |
| **R(K4, K50) ≥ 1079** (checked once) | 945 | – | [`K4_K50_n1078.g6`](graphs/K4_K50_n1078.g6) | [35 copies and a 102-vertex donor on 941 vertices](records/K4_K50_n1078.md) | 2026-12-23 |
| **R(K5, K33) ≥ 1856** (checked once) | 1001 | – | [`K5_K33_n1855.g6`](graphs/K5_K33_n1855.g6) | [Quartic core with a 13-vertex donor](records/K5_K33_n1855.md) | 2026-12-23 |
| **R(K5, K34) ≥ 1873** (checked once) | 1051 | – | [`K5_K34_n1872.g6`](graphs/K5_K34_n1872.g6) | [Quartic core with a 24-vertex donor](records/K5_K34_n1872.md) | 2026-12-23 |
| **R(K5, K35) ≥ 1895** (checked once) | 1101 | – | [`K5_K35_n1894.g6`](graphs/K5_K35_n1894.g6) | [Quartic core with a 42-vertex donor](records/K5_K35_n1894.md) | 2026-12-23 |
| **R(K5, K36) ≥ 1915** (checked once) | 1201 | – | [`K5_K36_n1914.g6`](graphs/K5_K36_n1914.g6) | [Quartic core with a 58-vertex donor](records/K5_K36_n1914.md) | 2026-12-23 |
| **R(K5, K37) ≥ 1939** (checked once) | 1216 | – | [`K5_K37_n1938.g6`](graphs/K5_K37_n1938.g6) | [Quartic core with a 79-vertex donor](records/K5_K37_n1938.md) | 2026-12-23 |
| **R(K5, K38) ≥ 1963** (checked once) | 1261 | – | [`K5_K38_n1962.g6`](graphs/K5_K38_n1962.g6) | [Quartic core with a 100-vertex donor](records/K5_K38_n1962.md) | 2026-12-23 |
| **R(K5, K39) ≥ 1996** (checked once) | 1301 | – | [`K5_K39_n1995.g6`](graphs/K5_K39_n1995.g6) | [Quartic core with a 132-vertex donor](records/K5_K39_n1995.md) | 2026-12-23 |
| **R(K5, K40) ≥ 2016** (checked once) | 1361 | – | [`K5_K40_n2015.g6`](graphs/K5_K40_n2015.g6) | [Quartic core with a 148-vertex donor](records/K5_K40_n2015.md) | 2026-12-23 |
| **R(K5, K41) ≥ 2048** (checked once) | 1401 | – | [`K5_K41_n2047.g6`](graphs/K5_K41_n2047.g6) | [Quartic core with a 182-vertex donor](records/K5_K41_n2047.md) | 2026-12-23 |
| **R(K5, K42) ≥ 2092** (checked once) | 1471 | – | [`K5_K42_n2091.g6`](graphs/K5_K42_n2091.g6) | [Quartic core with a 224-vertex donor](records/K5_K42_n2091.md) | 2026-12-23 |
| **R(K5, K43) ≥ 2103** (checked once) | 1521 | – | [`K5_K43_n2102.g6`](graphs/K5_K43_n2102.g6) | [Quartic core with a 240-vertex donor](records/K5_K43_n2102.md) | 2026-12-23 |
| **R(K5, K44) ≥ 2141** (checked once) | 1581 | – | [`K5_K44_n2140.g6`](graphs/K5_K44_n2140.g6) | [Quartic core with a 270-vertex donor](records/K5_K44_n2140.md) | 2026-12-23 |
| **R(K5, K45) ≥ 2163** (checked once) | 1631 | – | [`K5_K45_n2162.g6`](graphs/K5_K45_n2162.g6) | [Quartic core with a 291-vertex donor](records/K5_K45_n2162.md) | 2026-12-23 |
| **R(K5, K46) ≥ 2210** (checked once) | 1696 | – | [`K5_K46_n2209.g6`](graphs/K5_K46_n2209.g6) | [Quartic core with a 336-vertex donor](records/K5_K46_n2209.md) | 2026-12-23 |
| **R(K5, K47) ≥ 2250** (checked once) | 1736 | – | [`K5_K47_n2249.g6`](graphs/K5_K47_n2249.g6) | [Quartic core with a 384-vertex donor](records/K5_K47_n2249.md) | 2026-12-23 |
| **R(K5, K48) ≥ 2299** (checked once) | 1816 | – | [`K5_K48_n2298.g6`](graphs/K5_K48_n2298.g6) | [Quartic core with a 420-vertex donor](records/K5_K48_n2298.md) | 2026-12-23 |
| **R(K5, K49) ≥ 2347** (checked once) | 1851 | – | [`K5_K49_n2346.g6`](graphs/K5_K49_n2346.g6) | [Quartic core with a 468-vertex donor](records/K5_K49_n2346.md) | 2026-12-23 |
| **R(K5, K50) ≥ 2383** (checked once) | 1921 | – | [`K5_K50_n2382.g6`](graphs/K5_K50_n2382.g6) | [Quartic core with a 504-vertex donor](records/K5_K50_n2382.md) | 2026-12-23 |
| **R(K6, K24) ≥ 1101** | 1092 | – | [`K6_K24_n1100.g6`](graphs/K6_K24_n1100.g6) | [Xu–Shao–Radziszowski gluing of orders 1069 and 17](records/K6_K24_n1100.md) | 2026-12-15 |
| **R(K6, K25) ≥ 1123** | 1110 | – | [`K6_K25_n1122.g6`](graphs/K6_K25_n1122.g6) | [Xu–Shao–Radziszowski gluing of orders 1069 and 35](records/K6_K25_n1122.md) | 2026-12-15 |
| **R(K8, K14) ≥ 835** | 831 | – | [`K8_K14_n834.g6`](graphs/K8_K14_n834.g6) | [Four copies of H204 and three of K6 on a 7-cycle](records/K8_K14_n834.md) | 2026-12-06 |
| **R(K8, K16) ≥ 923** | 891 | – | [`K8_K16_n922.g6`](graphs/K8_K16_n922.g6) | [Four layers of Mathon H204 with a split core](records/K8_K16_n922.md) | 2026-12-17 |
| **R(K8, K22) ≥ 1635** | 1631 | – | [`K8_K22_n1634.g6`](graphs/K8_K22_n1634.g6) | [Four copies of the XXER (7,11;404) graph and three of K6 on a 7-cycle](records/K8_K22_n1634.md) | 2026-12-06 |
| **R(K9, K13) ≥ 897** | 873 | 64864 [HW+] | [`K9_K13_n896.g6`](graphs/K9_K13_n896.g6) | [Four copies of the Z16 x Z2 x Z7 (5,12)-graph (XXER Theorem 9)](records/K9_K13_n896.md) | 2026-12-06 |
| **R(K9, K14) ≥ 961** (checked once) | 929 | – | [`K9_K14_n960.g6`](graphs/K9_K14_n960.g6) | [Four copies of the 240-vertex cubic graph](records/K9_K14_n960.md) | 2026-12-23 |
| **R(K10, K14) ≥ 1029** | 1023 | – | [`K10_K14_n1028.g6`](graphs/K10_K14_n1028.g6) | [Four copies of Kuznetsov's Z251 circulant (complement) and three of K8 on a 7-cycle](records/K10_K14_n1028.md) | 2026-12-06 |
| **R(K10, K18) ≥ 2281** | 2275 | – | [`K10_K18_n2280.g6`](graphs/K10_K18_n2280.g6) | [Four copies of Mathon's (9,9;564) graph and three of K8 on a 7-cycle](records/K10_K18_n2280.md) | 2026-12-06 |
| **R(K10, K19) ≥ 2336** | 2321 | – | [`K10_K19_n2335.g6`](graphs/K10_K19_n2335.g6) | [Four layers of Mathon H564 with a split core](records/K10_K19_n2335.md) | 2026-12-17 |
| **R(K10, K20) ≥ 2415** | 2357 | – | [`K10_K20_n2414.g6`](graphs/K10_K20_n2414.g6) | [Four layers of Mathon H564 with a split appendix](records/K10_K20_n2414.md) | 2026-12-17 |

<!-- records-table:end -->

## How they were found

The page for each record describes the search that produced it.

- **Low-choice searches.** We varied masks, group actions and the order of a small base graph.
  The [search guide](LOW_CHOICE.md) explains the benchmarks, the ordered lifts and the
  determinant graphs that came out of this work.
- **Extending a published graph by SAT.** Start from a published record graph, usually
  Steven Van Overberghe's 64-vertex graph that proves R(K5 − e, K7 − e) = 65
  ([circulant-Ramsey](https://github.com/Steven-VO/circulant-Ramsey), `RamseyGraphs/Jn/`), or its
  disjoint union with a small graph, and add vertices with an exact SAT search, possibly deleting a
  few vertices first. Such records state their base graph and their exact difference from it
  (`extends` in `records.json`), and `verify.py` rebuilds them from that.
- **Cayley graphs.** Choose a group and search directly or by SAT for a connection set. For abelian groups the
  connection set is in `records.json` (`structure`) and on the page, and `verify.py` rebuilds the
  graph from it. Most of the larger ones require the connection set to be a union of orbits of a
  small symmetry group (multipliers x ↦ ax for abelian groups, field multiplications and Frobenius
  for GF(q), one group automorphism for non-abelian groups), which cuts the SAT problem to a few
  dozen variables. Older non-abelian records list their connection set on the page, in the element
  order of GAP's `AsList(SmallGroup(n, k))` with the identity first.
- **Block circulants**: a few copies of Z_m joined by circulant blocks (a voltage lift of a small
  base graph), with the same SAT search and orbit restriction; the 237-vertex (5,13)-graph is one.
- **A Cayley graph extended by SAT**, combining the first two.
- **Gluing two graphs.** Search by SAT for a common induced subgraph and a partition that
  meets [Xu, Shao and Radziszowski's Theorem 3](https://doi.org/10.1137/10080868X). The record
  pages link to checks of the seed graphs, the reconstruction, and the independence bound.

Claude (Anthropic’s AI assistant) helped generate the code for the SAT
encodings, the extension and Cayley searches and the OpenEvolve set-up. Claude and Codex also helped prepare the
checkers and tools in this repository. The results do not depend on trusting the search code. Each
graph is an explicit witness, and anyone can check it with the independent checkers below or with
their own.

## Check them yourself

For a quick consistency check, run `python3 verify.py --no-checkers`.
This checks hashes, graph6 and matrix agreement, and recorded base differences
and abelian connection sets. It skips the Ramsey searches.

For a mathematical check, start with the command on the record page.
The ordered lifts, optional layers and asymmetric copies have specialized
checks. The last of these relies on the named parent’s independence bound.
`python3 tools/recheck.py RECORD_ID` runs an independent whole-graph
search with nauty and the repository’s clique checkers. On large graphs
it may take much longer than the original construction check.

For the triangle-free Cayley records at orders 244 through 504, use the commands on each page.
The action files give zero-based permutation generators, the connection set and a subgroup.
The Python encoder needs NumPy and NetworkX. It checks all translated neighbourhoods and the
saved input digest. Compile the independent-set checker with C++17 and OpenMP, keeping assertions
enabled. The largest searches can take tens of CPU hours. Some archived searches used extra
pruning, so replaying the same input can visit a different number of nodes.

The [split projection proof](proofs/split-projection.md) explains the five four-layer gluings.
For the original two-part gluings, the checker reconstructs both embeddings and the partition from the graph itself.
These checks need nauty’s dreadnaut on PATH. The logs summarize the original checks.
Dates for the December 12–19 additions give the date recorded in the project catalog.

```bash
mkdir -p build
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
| `checkers/check_glue.py` (gluing records only) | rebuilds the witness from its input graphs and the lemma's construction, then checks the inputs with `check_kj.py`; the rest follows from the lemma in `proofs/` | same |

Every witness a checker reports is re-verified by counting edges. The outputs from when each
record was added are in `verification/`. The Sage checker's K_s − e test searches from vertex pairs
with Cliquer, where `check_kj.py` searches the common neighbourhoods of nonedges with `kcheck.c`. Before 2026-11-26 it
used Sage's generic `subgraph_search`, which does not finish on large dense graphs (a 256-vertex,
111-regular graph with K8 − e forbidden ran for hours; the pair test takes 20 s). That search is kept
behind `--subgraph`. NetworkX enumerates every clique and is impractical on the
largest graphs (for example the 224-vertex R(K5, K12) witness, whose complement is 140-regular).

**Checked once** means the record rests on one exact verification method.
For a construction this can mean checking the hypotheses of a lemma and
the wiring of the graph. The files in `verification/` include both checker
output and excerpts from archived runs. A matching file hash or a repeat
of the same method does not count as a second independent check.
Dates for the December 20–23 batch use the project’s dated verification or
catalog entry. The [Ramsey Graph Repository](https://www.ramseygraphs.org/numbers)
and the [survey](https://doi.org/10.37236/21) are comparison sources.

Records up to 2026-11-29 were checked here with `checkers/check.c`, an earlier bitset clique search whose logs are
kept in `verification/`; it was retired on 2026-12-02 because it prunes far less than `kcheck.c`
(an R(3,26) witness took over 35 minutes unfinished against 80 seconds), and the records available then were
re-checked with `kj-sym`.

## Files

- `graphs/`: each witness as a graph6 string (`.g6`) and as an n × n 0/1 adjacency matrix (`.txt`).
- `records/`: one page per witness: how it was found, its structure and its checks.
- `bases/`: the published graphs the witnesses extend; `bases/sources.json` gives their sources and hashes.
- `records.json`: one entry per witness: the cell (and `also_proves` for other cells), bounds before
  and after with sources, SHA-256 of both files, and checker results. Where available it also gives
  the exact difference from the base graph, the Cayley connection set or nauty invariants.
- `verification/`: checker output for each record.
- `checkers/`: the checkers (`check_glue.py` and `glue_construct.py` for the gluing records).
- `proofs/`: [ordered lifts](proofs/ORDERED.md), [optional layers](proofs/OPTIONAL.md),
  [copy constructions](proofs/COPIES.md) and the lemmas behind the gluing records, written out (`HEPT4_PROOF.md`, `XSR_ONE_PART_PROOF.md`, `XXER4_PROOF.md`) and in Lean (`Hept4.lean`).
- `tools/glue_build.py`: builds a gluing record's witness from its inputs.
- `verify.py`: re-checks everything.
- `tools/publish.py`: how records are added and released.

## How to cite

See `CITATION.cff`. Each GitHub release is dated.

## Licence

Apache License 2.0 (see `LICENSE`).
