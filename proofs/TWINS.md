# Twin-partition gluing

This is the case of [Will Mitchell’s twin-partition theorem](https://doi.org/10.5281/zenodo.25281523) used for [R(9,11) ≥ 622](../records/K9_K11_n621.md) and [R(10,12) ≥ 862](../records/K10_K12_n861.md).

Let G have neither a k-clique nor an independent k-set. Choose distinct vertices S in G and give each a nonadjacent twin. Within this enlarged base, adjacency is exactly adjacency of the original labels in G. Add a graph H with no k-clique and no independent triple. Only the selected originals and their twins may have edges to H.

The following conditions suffice.

1. S contains no independent triple.
2. For each original and twin pair, the vertices of H adjacent to neither form a clique.
3. For each vertex of H, the originals whose pairs both miss that vertex form a clique in G.
4. The subgraph on S, the twins and H has no k-clique.

A clique confined to the enlarged base projects injectively to G. A clique meeting H lies inside the subgraph in condition 4.

Now take any independent set. Its base vertices project to at most k−1 labels. Let d count labels used twice and h count selected vertices of H. Condition 1 gives d ≤ 2 and the appendix gives h ≤ 2. If d is positive, condition 2 gives h ≤ 1. If h is positive, condition 3 gives d ≤ 1. Hence d + h ≤ 2 in every case. The set has size at most k+1, proving R(k,k+2) ≥ |G| + |S| + |H| + 1.

## Verification

The graph6 order is G, then the twins, then H. The [checker](../checkers/check_glue.py) recovers each original from its twin’s neighbours in G. It checks all inherited edges, the restriction on cross edges, and conditions 1–4. It also checks that the two endpoints of each pair have disjoint neighbourhoods in H, as in the archived construction. For the mixed subgraph only the clique test matters, so the complement target is its order plus one.

Run the command on either record page from the repository root after compiling the checkers. Install nauty’s `dreadnaut` for orbit reduction.
