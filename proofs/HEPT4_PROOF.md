# R(k+1, 2p) ≥ 4 R(k,p) + 3k − 6

**Theorem.** Let k ≥ 4 and p ≥ 2. Let H be a graph on n vertices with no K_k and no independent p-set, and let C be a
clique of H. Then there is a graph on 4n + 3|C| vertices with no K_{k+1} and no independent 2p-set. Hence

    R(k+1, 2p) ≥ 4n + 3|C| + 1,   and in particular   R(k+1, 2p) ≥ 4 R(k,p) + 3k − 6.

Formal version: `proofs/Hept4.lean` (`HeptGlue.glued_cliqueFree`, `HeptGlue.glued_indep`, `HeptGlue.ramsey_hept`),
checked against Mathlib on evolve-hk-1 (Lean 4.36, `~/j4j8/final`, `lake env lean`), axioms
`propext, Classical.choice, Quot.sound` only. In Lean, `a = p − 1` is the independence bound of H.

## Construction

Positions are the elements of ℤ/7, arranged on a 7-cycle. Call two positions *neighbours* if they differ by ±1.
Copies of H sit at positions 1, 2, 5, 6; copies of C sit at positions 0, 3, 4:

    V(F) = { (s, x) : s ∈ {1,2,5,6}, x ∈ V(H) }  ∪  { (s, c) : s ∈ {0,3,4}, c ∈ C },   |V(F)| = 4n + 3|C|.

Two distinct vertices (s, x), (t, y) are adjacent in F iff

* s, t are neighbours and x = y, or
* s, t are not neighbours (s = t, or they differ by ±2 or ±3) and xy ∈ E(H).

This is the heptagon wiring of B. Jang's gluing theorems. The vertex set is the one of his "layer + side" construction
(general-gluing, theorem DG) with both the side graph and the common part equal to C, so the bound is a special case
of his DG theorem. The proof below is independent of his and is the one formalised.

## No K_{k+1}

Let K be a clique of F.

1. *Its points form a clique of H.* If (s, x), (t, y) ∈ K with x ≠ y, they cannot be joined by the first rule, so
   xy ∈ E(H). Hence P = {x : (s, x) ∈ K} is a clique of H and |P| ≤ k − 1.
2. *Each point carries at most two vertices of K, at neighbouring positions.* Two vertices of K with the same point x
   can only be joined by the first rule, so their positions are neighbours. Three would need a triangle of
   neighbouring positions, and the 7-cycle has none.
3. *At most one point is doubled, unless K has only four vertices.* Suppose x ≠ x' are both doubled, at neighbouring
   positions {s, t} and {s', t'}. Vertices with different points are joined only by the second rule, so no position of
   one pair neighbours a position of the other. A short check of the 7-cycle (`two_pairs`, decided by Lean) shows that
   then every position neighbours one of s, t, s', t'. So no vertex of K has a third point, and |K| = 4.

So |K| ≤ |P| + 1 ≤ k, or |K| = 4 ≤ k. Here k ≥ 4 is used.

## No independent 2p-set

Write a = p − 1 ≥ α(H). Let I be an independent set of F. For s ∈ {1,2,5,6}, let S_s = {x : (s, x) ∈ I}, and let
Z be the part of I at positions 0, 3, 4.

*Facts about the copies of H.*

* Each S_s is independent in H: same position, so an H-edge would be an F-edge.
* S_1 ∩ S_2 = ∅ and S_5 ∩ S_6 = ∅: neighbouring positions with equal points are adjacent.
* Every position in {1, 2} is a non-neighbour of every position in {5, 6}: the differences are ±3 and ±2. So with
  T = S_1 ∪ S_2 and U = S_5 ∪ S_6, there are no H-edges between T and U except between equal points.

Let B = T ∩ U and

    J_1 = S_1 ∪ S_5 ∪ B,    J_2 = S_2 ∪ S_6 ∪ B.

*Claim: J_1 and J_2 are independent in H.* Take x ≠ y in J_1 with xy ∈ E(H). If x ∈ T, then y ∉ U by the last fact.
Points of J_1 outside U lie in S_1, so y ∈ S_1 ⊆ T, and by the same fact x ∉ U, so x ∈ S_1. This contradicts the
independence of S_1. If x ∉ T, then x ∈ U, y ∉ T, and both lie in S_5, again a contradiction. J_2 is the same.

*Counting the copies of H.* |S_1| + |S_2| = |T| and |S_5| + |S_6| = |U| because the sets are disjoint. Since
T ∪ U ⊆ J_1 ∪ J_2 and B = T ∩ U ⊆ J_1 ∩ J_2,

    |T| + |U| = |T ∪ U| + |T ∩ U| ≤ |J_1 ∪ J_2| + |J_1 ∩ J_2| = |J_1| + |J_2| ≤ 2a.

*The copies of C.* Two vertices of Z at the same position would be distinct points of the clique C at a
non-neighbouring position pair, hence adjacent. So each position holds at most one vertex of Z. Positions 0 and 3,
and 0 and 4, are non-neighbours, so their vertices have the same point; positions 3 and 4 are neighbours, so their
points differ. Hence |Z| ≤ 2, and if |Z| ≤ 1 then |I| ≤ 2a + 1.

If |Z| = 2, one of J_1, J_2 can be enlarged by a point outside it with no H-neighbour in it, so it has at most
a − 1 elements and |I| ≤ 2a − 1 + 2 = 2a + 1. For a vertex (r, c) ∈ Z, the vertex rule says c is not in S_s when s
neighbours r, and c has no H-neighbour in S_s otherwise. To show c is outside J_1 and non-adjacent to it, it is enough
that c avoids S_1, S_5, S_6 and has no neighbour there, since B ⊆ U. For J_2 the sets are S_1, S_2, S_6, since B ⊆ T.

* *Positions 0 and 3, both with point c.* Position 0 neighbours 1 and 6, and position 3 neighbours 2. So
  c ∉ S_1, S_2, S_6. Every other pair is a non-neighbour pair for 0 or for 3, so c has no H-neighbour in S_1, S_2, S_6.
  Then J_2 ∪ {c} is independent.
* *Positions 0 and 4, both with point c.* This is symmetric, using that 4 neighbours 5. Then J_1 ∪ {c} is
  independent.
* *Position 3 with c and position 4 with c' ≠ c, so cc' ∈ E(H).* Position 3 is a non-neighbour of 1, 5 and 6, so c has
  no H-neighbour in S_1, S_5, S_6. Position 4 is a non-neighbour of 1, 2 and 6, so c' has none in S_1, S_2, S_6. If
  c ∉ S_1 ∪ S_5 ∪ S_6, then J_1 ∪ {c} is independent. If c' ∉ S_1 ∪ S_2 ∪ S_6, then J_2 ∪ {c'} is. Otherwise c lies in
  one of S_1, S_5, S_6. It cannot be S_1 or S_6, where c' has no neighbour, so c ∈ S_5. Likewise c' ∈ S_2. But
  2 and 5 are non-neighbours, so cc' ∉ E(H), a contradiction.

So |I| ≤ 2a + 1 = 2p − 1.

## The Ramsey bound

Take H on n = R(k,p) − 1 vertices with no K_k and no independent p-set. If H has no K_{k−1}, adding a vertex joined to
everything keeps both properties and adds one vertex. So we may take C to be a (k−1)-clique, at worst with more
vertices. This gives R(k+1, 2p) ≥ 4(R(k,p) − 1) + 3(k − 1) + 1 = 4R(k,p) + 3k − 6. The same holds with any known lower
bound L ≤ R(k,p) in place of R(k,p), using a witness graph on L − 1 vertices.

For comparison, the 4R − 3 blow-up followed by the step R(k, s+1) ≥ R(k, s) + 2k − 3 gives only 4R(k,p) + 2k − 4. The
three copies of the clique gain k − 2.

## Atlas cells improved (current atlas, 2026-12-06)

| Cell | Atlas | New | Gain | Input |
|---|---|---|---|---|
| R(8,14) | 830 (implied) | **835** | +5 | R(7,7) ≥ 205 (survey) |
| R(8,16) | 886 (implied) | **891** | +5 | R(7,8) ≥ 219 (survey) |
| R(8,22) | 1630 (implied) | **1635** | +5 | R(7,11) ≥ 405 (survey) |
| R(8,24) | 1690 (implied) | **1695** | +5 | R(7,12) ≥ 420 (author-checked) |
| R(9,16) | 1145 (implied) | **1146** | +1 | R(8,8) ≥ 282 (survey) |
| R(9,22) | 1840 (implied) | **1846** | +6 | R(8,11) ≥ 457 (survey) |
| R(10,14) | 1022 (implied) | **1029** | +7 | R(9,7) ≥ 252 (survey) |
| R(10,16) | 1330 (implied) | **1337** | +7 | R(9,8) ≥ 329 (survey) |
| R(10,18) | 2274 (implied) | **2281** | +7 | R(9,9) ≥ 565 (survey) |
| R(10,22) | 2482 (implied) | **2489** | +7 | R(9,11) ≥ 617 (repo-file) |
| R(10,24) | 2930 (implied) | **2937** | +7 | R(9,12) ≥ 729 (implied) |

R(9,22) is larger still, 1968, by Jang's heptagon theorem D applied to Paley(281). That theorem, and the D1 bound
R(8,20) ≥ 1443, are not covered by this proof.

## Checks

* a brute-force selftest (OpenEvolve repository, `experiments/blowup_patterns/hept4.py`): the construction exactly as above, on every graph with at most 5
  vertices and every clique C, plus 150 random graphs on 6 to 8 vertices (13,674 cases). It checked
  ω(F) ≤ max(ω(H) + 1, 4) and α(F) ≤ 2α(H) + 1 by brute force: 0 violations.
* Real inputs glued and checked with `kcheck.c` (evolve-hk-1, 12-06):
  * the (4,4;17) graph gives 77 vertices, no K_5 and no independent 8-set;
  * a (4,5;24) graph gives 105 vertices, no K_5 and no independent 10-set;
  * a (5,5;42) graph gives 180 vertices, no K_6 and no independent 10-set.
