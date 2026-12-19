# Splitting a closed neighbourhood between two copies

The witnesses for [R(8,16)](../records/K8_K16_n922.md) and [R(10,19)](../records/K10_K19_n2335.md) double vertices in a four-layer core. Those for [R(10,20)](../records/K10_K20_n2414.md), [R(10,21)](../records/K10_K21_n2497.md) and [R(10,22)](../records/K10_K22_n2562.md) double vertices of the appendix.

## Independence

Let X and Y be the two input graphs. Double distinct vertices of X into nonadjacent pairs, inheriting all edges by projection. Assign each pair a label in Y. Partition the closed neighbourhood of that label between the endpoints as their neighbours in Y. Other vertices of X have no neighbours in Y. Require an edge between any two pairs whose labels coincide or are adjacent. This may require adding edges on the doubled side.

Project an independent set onto X and keep its original Y vertices. For each fully occupied pair put its label in Y. Both endpoints together exclude the entire closed neighbourhood, so the added label neither repeats nor neighbours any retained vertex. Two added labels are distinct and nonadjacent by the edge requirement. The two independent sets thus obtained account for every selected vertex. The independence number is at most the sum of those of X and Y.

## The core

The base H avoids both a clique and an independent set of order k−1. Take four copies with layers 0 and 1 opposite, and 2 and 3 opposite. Between opposite layers use only the identity matching. Everywhere else use the adjacency of H on the labels.

A clique meeting both layers of one opposite pair has just one vertex in each, with the same label. If this happens twice its size is at most four. Otherwise its distinct labels form a clique of H, with at most one repetition. Thus its size is below k for the values 8 and 10 used here.

For an independent set, the labels in the first opposite pair are disjoint between its two layers, and likewise for the second pair. Combine layers 0 and 2 to obtain an independent set of labels, and likewise 1 and 3. A label selected in both opposite pairs can repeat in one combination, so we redistribute the repeated labels. Let D be the labels common to the two opposite pairs. Each is nonadjacent in H to every selected label because it occurs on both sides. Put D once into each combination, then include the remaining labels of layers 0 and 2 in the first and 1 and 3 in the second. This counts all vertices and gives the bound 2(k−2).

The appendix avoids a k-clique and an independent q-set. Consequently the completed graph has no independent set of size 2(k−2)+q.

## Clique checks

Before any extra edges, a clique on the doubled side projects injectively. Every new clique there must contain an added edge. The [forward checker](../checkers/projection.py) tests each such edge for a common (k−2)-clique in the final graph on that side. All mixed cliques lie in the subgraph on the appendix and doubled endpoints, which it tests directly.

The [reverse checker](../checkers/reverse_projection.py) leaves all appendix adjacencies inherited. For a mixed clique with one appendix vertex, its core neighbours cannot include opposite matched vertices, so they project injectively into H. For two adjacent appendix vertices, their common core clique must also extend by one label in H. For distinct assigned base labels the checker excludes a common vertex exceptional for both labels and excludes edges between the two exceptional sets. Thus one assigned label is adjacent to the entire projected clique. For coincident labels, if an exceptional vertex occurs, the checker finds a label adjacent to that vertex and every possible companion in the common neighbourhood. Either way at most k−3 core vertices fit. The [mixed clique checker](../checkers/mixed.cpp) handles three or more appendix vertices.

Run the commands on the individual record pages from the repository root. The projection checks require NumPy, a C compiler, a C++17 compiler and nauty’s dreadnaut on PATH. They recover the placements from the graph6 files.
