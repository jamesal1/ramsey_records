# Six layers with optional vertices

[Search guide](../LOW_CHOICE.md) · [Checker](../checkers/optional.py) · [Example](../records/K3_K70_n605.md)

Let H be a triangle-free graph with independence at most a. Over
each vertex put the six labels 0 through 5. Pair consecutive labels
starting at 0 and join each pair. Over an edge of H join labels in
the same pair when their parities agree and in different pairs when
their parities differ. There are no edges across other fibers.

Each optional vertex has a distinct anchor in H. In every fiber over
a neighbor of that anchor, it sees all three labels of one parity.
It has no other ordinary neighbors. The options induce a graph F.
The checker tests every edge for a common neighbor in the triangle-free
version. In the diamond-free version it allows one common neighbor
on edges inside F and none on other edges.

## Counting an independent set

A support is the set of selected labels in a fiber. There are 27
possibilities because at most one endpoint of each pair may be chosen.
Assign each occupied label i to window $(\lfloor i/2\rfloor+(i\bmod 2))\bmod 3$.
For a mixed-parity triple instead take all three windows except those
of labels having no cross edge to the support. If fewer windows than
labels were obtained, add a fourth window M.

The checker enumerates all supports and all pairs of supports. It
checks that the assigned windows cover at least the number of labels,
that M requires both parities, and that supports sharing a window
have a cross edge over a base edge. Thus each window selects an
independent set in H. The first three together contribute at most 3a.

For each independent subset T of F, let J be the nonisolated vertices
among its anchors in H. A point in M cannot neighbor any selected
anchor because it uses both parities. Consequently M misses J and
can be augmented by any independent subset of J. This gives

$$
|M|+|T|\le a+|T|-\alpha(H[J]).
$$

The checker enumerates all independent T, including the empty one,
and uses include/exclude recursion to check that $|T|-\alpha(H[J])\le b$. The full independence bound is $4a+b$.
The base and anchors are recovered from the witness. The base test
runs the bundled clique checker on H.

For [R(3,70)](../records/K3_K70_n605.md), 100 points, five options,
$a=17$ and $b=1$ give 605 vertices and independence at most 69.
For [R(K4−e,K70)](../records/K4e_K70_n606.md) the option graph may
contain triangles. Six options fit at the same cost.
