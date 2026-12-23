# Copy constructions

[Search guide](../LOW_CHOICE.md) · [Records](../README.md)

## Asymmetric copies

Start with a graph G, a donor D and distinct anchors in G. Add one
copy of each anchor with its original neighborhood in G. Between
copies retain at least the edges among their anchors. The donor can
see different members of each pair. Make an auxiliary graph on D
and the copies by adding all donor edges of each original anchor to
its copy.

An independent set in the result has size at most the sum of the
independence numbers of G and the auxiliary graph. Move a selected
copy to its anchor whenever that anchor was absent. The resulting
vertices in G are independent because adjacent anchors have adjacent
copies. Each remaining copy had its anchor selected too, so no
selected donor vertex sees either member of the pair. The remaining
copies and selected donor vertices are independent in the auxiliary
graph.

[The checker](../checkers/asymmetric.py) reads G, D and the copies in
that order. It matches the hash of G, recovers the anchors, checks
the required edges and tests the auxiliary graph. For every red edge
it checks whether two earlier common neighbors are adjacent. This
finds any four-clique at its two largest labels. The parent independence
bounds used in this batch come from [Mitchell’s 510-vertex graph](https://www.ramseygraphs.org/graph/4-27-510-1)
and the fifth-power graphs on [761](../records/K4_K36_n761.md) and
[941](../records/K4_K40_n941.md) vertices.

For the [516-vertex example](../records/K4_K28_n516.md), take anchors
0, 2, 4. Make both the donor and the three copies triangles.
Donor i sees copy i and the other two anchors. The auxiliary graph
is complete on six vertices, so the independence bound rises by one.

## Two-part overlaps

Let $G,H$ contain the same induced graph on distinct matched labels
$a_1,\ldots,a_m$ in $G$ and $b_1,\ldots,b_m$ in $H$.
Use only the matching $a_j b_j$ between these parents initially.
For each $j$ add an old copy $p_j$ with neighborhoods $N_G(a_j)$
and $N_H(b_j)$ in the parents. Partition the labels into two parts.
Inside either part reproduce the matched graph on the copies. Omit
edges between the two parts of the copy set.

Choose distinct $x_i$ in $G$ outside the matched labels and add
copies $c_i$. Each $c_i$ sees exactly $N_G(x_i)$ in $G$ and sees
$p_j$ precisely when $x_i$ sees $a_j$. Reproduce $G[\{x_i\}]$ on
the new copies. In $H$ give $x_i,c_i$ neighborhoods $Y_i,S_i$
respectively. Call this graph $F$.

Make $B$ from $H$ and a copy of $G[\{x_i\}]$ with labels $z_i$.
The neighborhood of $z_i$ in $H$ is

$$
(Y_i\cup S_i)\setminus\{b_j:x_i a_j\notin E(G)\}.
$$

Then $\alpha(F)\le\alpha(G)+\alpha(B)$. Moreover, for $G$ free of
$K_k$, the graph $F$ is free of $K_k$ exactly when its restriction
to $H$, both sets of copies and all $a_j,x_i$ is free of $K_k$.

### Proof

Fix an independent set in $F$. Keep the selected original vertices
in their respective parents. Assign selected old copies in the first
part to $a_j$ and in the second to $b_j$, switching sides whenever
the intended representative was selected. The matching guarantees
the opposite representative is then free. No representative conflicts
with a selected original in that parent by the corresponding copy
neighborhood. Two unswitched copies assigned to one parent have
nonadjacent representatives by the within-part edges. At a switch,
the occupied representative sees no other selected old copy, so
the switched label is nonadjacent to every other selected copy
label in the common induced graph.

Charge a selected $c_i$ with absent $x_i$ to $x_i$ in $G$.
The edges to $G$, to old copies and among new copies make these
charges compatible with every previous charge in $G$ and with one
another. For each remaining selected $c_i$, the original $x_i$
was selected too. Charge $c_i$ to $z_i$ in $B$. No selected original
in $H$ belongs to $Y_i\cup S_i$. An old copy assigned to $b_j$
could be selected only when $x_i$ misses $a_j$, so that $b_j$ was
removed from this neighborhood in $B$. The selected $x_i$ are
independent. Thus the charges in $B$ are also independent and every
selected vertex has been counted once.

A clique missing $H$ projects injectively into $G$ by sending each
copy to its anchor. Every edge projects to an edge and each copy
misses its own anchor. A clique meeting $H$ uses only the stated
restriction since all other vertices miss $H$. This proves the
second claim.

For the [1,832-vertex core](../records/K5_K31_n1832.md), the first
term is 30. We split every four-clique of the matched graph two and
two. A five-clique meeting both parents in the initial construction
would require a matched edge and three copies of the same color.
Those three indices and the matched index would violate the split.

In some extensions the extra anchors and their donor representatives
are both independent, and the two halves of each pair partition a
closed donor neighborhood. Then a selected pair can send its copy to
that donor representative. Delete any edge from the representative
to a matched donor label whose corresponding core anchor misses
the extra anchor. This protects against conflicts with projected
old copies. At [t = 47](../records/K5_K47_n2249.md) the independence
check uses eight such deletions in the comparison graph. The witness
keeps all eight edges.

## Layer attachments

Use the finite layers in the [determinant construction](../LOW_CHOICE.md#determinant-graphs).
A new group of independent vertices sees every vertex in one layer
and no other old vertices. Join distinct new groups completely.
A red clique using two groups has no old vertex. A red clique using
one group takes one new vertex and a clique in its layer. A blue
clique using new vertices uses only one group and misses its layer.

| Witness | Old independence bound | After omitting the attached layer | Added vertices |
|---|---:|---:|---|
| [F457, layers 0 and 2](../records/K5_K27_n918.md) | 26 | 24 | Two per layer |
| [F457, layers 1, 2 and 3](../records/K5_K30_n1374.md) | 29 | 26 | Three at layer 2 |
| [F877, layers 1 and 2](../records/K7_K24_n1762.md) | 23 | 19 | Four per layer |

The three-layer and two-layer cores in the last two rows are the
nonneighbors of a vertex at infinity in the full [quartic](../records/K5_K31_n1832.md)
and [cubic](../records/K7_K25_n2634.md) graphs. An independent set
there extends by that vertex. The opposite quartic pair has a separate
two-layer check. Each single layer is a power-residue graph by scaling.
The quartic layers have no four-clique and the cubic layers have no
six-clique.
