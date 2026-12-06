# Gluing two Ramsey graphs over a common K_{k−1}-free subgraph

**Theorem.** Let k ≥ 3 and s, t ≥ 2. Let G be a graph with no K_k and no independent s-set, H a graph with no K_k and
no independent t-set, and M a graph with no K_{k−1} that is an induced subgraph of both G and H. Then there is a graph
F on |G| + |H| + |M| vertices with no K_k and no independent (s + t − 1)-set. Hence

    R(k, s + t − 1) ≥ |G| + |H| + |M| + 1.

F is the graph of Xu, Shao and Radziszowski (SIAM J. Discrete Math. 25 (2011) 394–400, Theorem 3; DS1 2.3.h) with all
of M in one part (W1 = V(M), W2 empty). Their theorem is stated for two nonempty parts, so this case is proved here.
`checkers/glue_construct.py` builds F (`xsr(G, H, embG, embH, W1, W2)` with `W2 = []`) and `checkers/check_glue.py`
(rule `xsr`) checks the hypotheses and that a witness is exactly F.

## Construction

Let M have vertices 1, …, m, embedded in G as u_1, …, u_m and in H as v_1, …, v_m, so that u_i u_j ∈ E(G) ⇔
v_i v_j ∈ E(H) ⇔ ij ∈ E(M). Take new vertices w_1, …, w_m and let

    V(F) = V(G) ∪ V(H) ∪ {w_1, …, w_m}.

Edges of F:

1. the edges of G and the edges of H;
2. the matching u_i v_i (i = 1, …, m); there are no other edges between V(G) and V(H);
3. w_i w_j whenever ij ∈ E(M), so the w's induce a copy of M;
4. w_i x for every G-neighbour x of u_i and every H-neighbour x of v_i (w_i is not adjacent to u_i or v_i).

In words: w_i is a twin of u_i on the G side and a twin of v_i on the H side.

## No K_k

Let K be a clique of F. Write K_G = K ∩ V(G), K_H = K ∩ V(H), K_W = K ∩ W, and S = {i : w_i ∈ K_W}.

*K_H empty.* For i ∈ S, u_i ∉ K (w_i is not adjacent to u_i), and u_i is adjacent to every vertex of K_G (w_i is,
and w_i's G-neighbours are u_i's) and u_i u_j ∈ E(G) for i ≠ j in S (w_i w_j ∈ E(M)). So K_G ∪ {u_i : i ∈ S} is a
clique of G with |K| vertices, and |K| ≤ k − 1. The case K_G empty is symmetric.

*K_G and K_H both nonempty.* The only G–H edges form a matching, so K_G = {u_i} and K_H = {v_i} for one i. Every
w_j ∈ K is adjacent to u_i, so ij ∈ E(M) (j ≠ i, since w_i is not adjacent to u_i). So K_W lies in a clique of M
together with vertex i, giving |K_W| + 1 ≤ ω(M) ≤ k − 2 and |K| = 2 + |K_W| ≤ k − 1.

So F has no K_k.

## No independent (s + t − 1)-set

Let I be independent in F, with A = I ∩ V(G), B = I ∩ V(H), S = {i : w_i ∈ I}. For i ∈ S, u_i has no neighbour in A
(those would be neighbours of w_i), and for i ≠ j in S, u_i u_j ∉ E(G) (w_i w_j is not an edge). So A ∪ {u_i : i ∈ S}
is independent in G, and likewise B ∪ {v_i : i ∈ S} is independent in H:

    |A| + |S| − |A ∩ U_S| ≤ s − 1,     |B| + |S| − |B ∩ V_S| ≤ t − 1,

where U_S = {u_i : i ∈ S} and V_S = {v_i : i ∈ S}. For each i, u_i and v_i are adjacent, so at most one of them is in
I: |A ∩ U_S| + |B ∩ V_S| ≤ |S|. Adding the two inequalities,

    |I| = |A| + |B| + |S| ≤ (s − 1) + (t − 1) + |A ∩ U_S| + |B ∩ V_S| − |S| ≤ s + t − 2.

So F has no independent (s + t − 1)-set. ∎
