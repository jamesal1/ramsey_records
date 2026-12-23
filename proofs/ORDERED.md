# Ordered six-label lifts

[Search guide](../LOW_CHOICE.md) · [Records](../README.md)

## One lift

Take any triangle-free graph G with independence number a ≥ 3. Use two total orders P and Q on its vertices. A vertex upstairs is (x,b,i), with x in G, b in {0,1}, i modulo 3. Within each fibre use the red K₃,₃ on the two b values. Base edges become complete red joins. On a nonedge the only red pairs are (x,b,i) to (y,b,i+1) when x precedes y in the order for b, P for 0 and Q for 1. All other pairs are blue.

The lift is red K₅-free exactly when neither order has five increasing vertices A,B,C,D,E with red AC, AD, BD, BE, CE. Triangle freedom automatically makes the other pairs blue.

* Three vertices in one fibre cannot form a red triangle. With a doubled fibre every other fibre in a red clique must be a base neighbor. These neighbors form an independent set. A second double prevents a third occupied fibre. Three singleton neighbors cannot form a triangle of matching edges, since the side b is then fixed and in increasing order two successor steps disagree with one.
* With five distinct fibres, both base edges and matching edges must be triangle-free. Each therefore has degree two everywhere, so the matching edges form a pentagon. Traversing it gives five signed steps modulo three. They close only with four steps of one sign and one of the other. This means the matching cycle follows the increasing order then wraps around. Conversely every such cycle gives a K₅ by choosing labels successively on that side.

Independence upstairs is exactly a+3. The projection is independent, and each occupied fibre uses just one side. In one side, a triple forbids every other occupation of that side. Two doubles on the same side conflict by pigeonhole under their matching. With no triples at most two doubles are possible. One triple permits a further double on the other side and two triples give size six. Conversely over a maximum independent set take a triple on one side. Order the other a−1 points by the other side's order, put labels 0,1 on its first point, then use 0 throughout.

## Two lifts

**Claim.** Let G be an ordered triangle-free graph of order n with independence number at most a, where a≥3. Assume there are no increasing A,B,C,D,E with AC, AD, BD, BE, CE all edges. Then R(10,a+7) ≥ 36n+1.

Use the ordered six-label lift twice, using numeric order and the same order for both sides each time. Labels over x are (b,i,c,j) with b,c binary and i,j in {0,1,2}. Number the result 36x+18b+6i+3c+j. The first pair is the inner label. In each lift a single fibre is complete bipartite between its two sides. Over an edge the join is complete. Over a forward nonedge the two sides must agree and the index advances by one modulo three.

**Independence.** In either lift an independent set projects onto an independent set. Each occupied fibre uses one side. A triple excludes all other occupation of its side and there is at most one double per side. Thus without triples at most two extra vertices are possible. With one triple the excess is at most three. Two triples give only six vertices. An independence bound a≥3 therefore becomes a+3 at each step, giving a+6 overall.

**Red clique reduction.** The one-step lift of any admissible base is K₅-free by the six-label argument above. Over any independent set in G, the first lift is itself admissible. This is a local claim about three or five vertices meeting at most five original points. The [finite check](../checkers/ordered/templates.py) tests every such subset in the first lift of five independent points. Hence over any independent set the final clique has size at most four. In particular the neighbors of each original point support at most four clique vertices.

Suppose there were ten clique vertices. Each original point has weight at most four. If it had weight three then at least three further vertices would lie over its nonneighbors. Any two of those vertices must project to distinct adjacent points by the independent-set cap, giving a triangle. At weight four even one nonneighbor is impossible. Only weights one and two remain.

For labels over distinct ordered points the join is forced to be a base edge unless b agrees and i advances by one, or c agrees and j advances by one. Keep exactly these forced edges. This preserves a hypothetical clique, since every removed edge already has a matching alternative on every pair of its labels. Triangle and ordered pentagon freedom are hereditary under edge removal. The independent-set cap thus applies to the forced graph too.

* For ten distinct points [single.cpp](../checkers/ordered/single.cpp) relaxes both side equalities by making all sides zero. Normalize the first pair of indices to zero by global shifts. Enumerate the nine possible pairs at each subsequent point. Discard only forced triangles and ordered pentagons.
* For doubles [double.cpp](../checkers/ordered/double.cpp) moves one doubled point to the front by a cyclic rotation. Add two modulo three to both indices of every point moved from the front to the back. This preserves cross-point matching because reversing the order changes a forward difference of one to minus one, then adding two restores one. The ordered pentagon test is cyclically invariant. Normalize one label of the first double to zero by global side swaps and index translations. Within doubles the test allows opposite inner sides unconditionally. With equal inner sides and equal inner indices it requires opposite outer sides, and with distinct inner indices it permits either inner order by requiring equal outer sides and distinct outer indices. This relaxation covers any within-point reordering caused by the normalization. For a realizable word the weighted cap still holds on its forced graph by undoing normalization before using the cap.
* At each appended point the new edges are precisely the earlier points whose labels do not all match all new labels. The two enumerators test each new triangle and each ordered pentagon ending there. In the latter test B and C are earlier neighbors, D is a later neighbor of B after C, and A is a common neighbor of C and D before B. The double search also enforces neighborhood weight at most four and extends the list of every independent subset of the prefix, rejecting weight over four. Both searches have zero terminal words. State counts are checked on replay.

## Testing the double six-label lift for K₉

Use the same ordered base conditions and construction as in the K₁₀ proof above. For a base with α≤t−7 the same independence bound excludes a blue Kₜ. The stronger red test uses the same forced edges, the same cyclic normalization and the same independent-set capacity of four. None of these prerequisites depends on the size of the clique being tested.

**Implication.** If none of 839 ordered edge patterns occurs on the base, the double lift has no K₉. Extra edges are allowed. The patterns are a necessary cover of possible red cliques. The relaxation inside repeated blocks does not require us to claim that every embedding gives a clique.

* Nine distinct points give nine pairs of indices. Forget both sides, translate the first pair to zero and demand every edge where neither index advances by one. The recursive enumeration discards exactly prefixes with forced triangles or increasing pentagons, testing all such configurations ending at the new last point. It gives 828 distinct required graphs.
* A block of size four would need five outside neighbors, violating the independent-set capacity. For a triple rotate a triple to first and run the repeated-block enumeration with weights one to three totaling nine. Generate triples by testing all three pairwise within-block relations, allowing either index order as in the K₁₀ proof. There are no terminal words.
* With at least one double and no triple, rotate a double to first and enumerate weights one and two totaling nine. Deduplicate terminal states by forced adjacency and weights. The result consists of eleven demands, each on eight points. The [enumerator](../checkers/ordered/reject9.py) generates the two repeated-point programs from [double.cpp](../checkers/ordered/double.cpp). A nonzero exit or a wrong demand count fails the check.

[check9.py](../checkers/ordered/check9.py) forms every cyclic cut of the actual adjacency matrix, keeping only identical matrices once. For each pattern its first point maps to zero in that cut. Each later position i has initial domain from i to n−m+i inclusive for m positions, restricted by any required edge to zero. At each choice the remaining domains are intersected with the ordering inequalities and required neighborhoods. This explores every increasing embedding. The function `tests()` compares this test with explicit subset and rotation enumeration on 160 held-out inputs.

Run `python3 checkers/ordered/check9.py GRAPH N 9 T` for a single graph. The checker verifies both lifts edge by edge, triangle and pentagon freedom, the exact independent-set cutoff and the red exclusion. All finite reductions are rerun. No stored pattern list or symmetry claim is taken on trust.


## Replay from the repository root

Use Python 3.10 or later, a C compiler and, for double lifts, a C++17
compiler. Keep assertions enabled. The last two arguments for double
lifts give the forbidden clique sizes. The first number is the order
of the full graph.

~~~sh
python3 checkers/ordered/check.py graphs/K5_K14_n270.g6 14
python3 checkers/ordered/check36.py graphs/K10_K23_n3024.g6 3024 10 23
python3 checkers/ordered/check9.py graphs/K9_K25_n3312.g6 3312 9 25
~~~
