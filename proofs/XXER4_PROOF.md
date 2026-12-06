# Four copies of a (k, l-1)-graph: R(2k-1, l) >= 4R(k, l-1) - 3

This is Theorem 9 of Xu, Xie, Exoo and Radziszowski, *Constructive lower bounds on classical multicolor Ramsey
numbers*, Electron. J. Combin. 11 (2004) #R35 (DS1.18 item 2.3.i: R(2k-1, l) >= 4R(k, l-1) - 3 for l >= 5 and
k >= 2). `checkers/check_glue.py` (rule `xxer`) checks its hypotheses, and `checkers/glue_construct.py`
(`xxer`) builds the graph. The written proof below is for the construction exactly as that code builds it.

## Construction

Let G be a graph with no K_k and no independent (l-1)-set, on vertex set V. The glued graph F has the vertices
(i, x) for i in {1, 2, 3, 4} and x in V (vertex (i, x) is number (i - 1)|V| + x in the file, with copies indexed
from 0). Call copies 1 and 2 the side A, copies 3 and 4 the side B. For two different vertices (i, x) and (j, y):

* same copy (i = j): adjacent iff xy is an edge of G;
* different copies on the same side ({i, j} = {1, 2} or {3, 4}): adjacent iff x != y;
* copies on different sides: adjacent iff x = y or xy is an edge of G.

F has 4|V| vertices.

## Claim

If l >= 5, F has no K_(2k-1) and no independent l-set. With |V| = R(k, l-1) - 1 this gives
R(2k-1, l) >= 4R(k, l-1) - 3.

## No independent l-set

Let I be independent in F. Inside one copy, I is an independent set of G. Two vertices (1, x) and (2, y) are
non-adjacent only when x = y. So if I meets both copy 1 and copy 2, it meets each in the same single vertex
{(1, x), (2, x)}. The part of I on side A is therefore either

* (a) an independent set J of G inside one copy, so |J| <= l - 2, or
* (b) a pair {(1, x), (2, x)}.

The same holds on side B. Vertices on different sides are non-adjacent iff their points are different and
non-adjacent in G.

* (a)+(a): the two projections are disjoint, and there are no edges between them, so their union is an independent
  set of G. Hence |I| <= l - 2.
* (a)+(b): J together with the point of the pair is independent in G, so |J| <= l - 3 and |I| <= l - 1.
* (b)+(b): |I| = 4 <= l - 1, because l >= 5.

In every case |I| <= l - 1.

## No K_(2k-1)

Let S be a clique of F. For i = 1, 2, write C_i for the points of S in copy i. For j = 3, 4, write D_j for the
points of S in copy j.

* Each C_i and each D_j is a clique of G.
* C_1 and C_2 are disjoint (vertices in copies 1 and 2 with the same point are not adjacent), and likewise D_3 and
  D_4.
* Let X = C_1 + C_2 and Y = D_3 + D_4. Then |S| = |X| + |Y|.
* Every point of X is equal or adjacent in G to every point of Y.

Let T be the intersection of X and Y, with t = |T|. For any i and j, the set C_i + D_j + T is a clique of G:
* C_i and D_j are cliques;
* a point of X and a point of Y are equal or adjacent;
* every point of T lies in both X and Y.

So |C_i + D_j + T| <= k - 1 for each of the four pairs (i, j). Summing over the four pairs:

* the four sizes |C_i + D_j| sum to 2|X| + 2|Y| - t, since each point of T lies in exactly one C_i and one D_j;
* each point of T lies outside C_i + D_j for exactly one of the four pairs, which adds t.

Hence 4(k - 1) >= 2|X| + 2|Y| - t + t, so |S| = |X| + |Y| <= 2k - 2.

## Use in this repository

The witness is xxer(G) for an input G whose (k, l-1) property `check_kj.py` checks. The checker rebuilds xxer(G)
and requires the witness to be identical edge for edge.
