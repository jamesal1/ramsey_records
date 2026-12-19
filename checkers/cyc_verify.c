// cyc_verify.c: exact Ramsey verifier for cyclotomic graphs.  Parallel (OpenMP) bitset branch and bound.
//
// Graph.  p prime, d | p-1, g the least primitive root, H = <g^d> (index d), C_i = g^i H.  MASK is a 0/1 string
// of length d; x ~ y iff y - x lies in a C_i with MASK[i] = 1 (same convention as gen.py).  The mask must give
// an undirected graph (invariant under i -> i + (p-1)/2 mod d).
//
// Claim checked: no S in the graph and no T in the complement, i.e. R(S,T) >= p + 1, where S and T are K_k
// (written 8 or K8) or K_k - e (written J8).
//
// Reduction (per side; a "good" pair is an edge of the side's graph).
//  * The maps x -> a x + b, a in H, are automorphisms.  They act on unordered pairs with orbits
//    O_i = {{x, y} : y - x in C_i or C_(i + (p-1)/2)}, one per class (two classes merge when -1 is not in H).
//  * Take a clique and let O_i be the first orbit (smallest i) among its pairs.  Move it so that it contains
//    the representative pair {0, g^i}.  All its pairs then lie in orbits O_j, j >= i, of the side.
//    So: a k-clique exists iff for some good orbit i there is a (k-2)-clique in
//    W_i = {x : {0,x} and {g^i,x} good, in orbits >= i}, using only good pairs in orbits >= i.
//    For the last orbit this is a clique in a single-class graph, which is cheap.
//  * Inside W_i (relabelled by non-increasing degree) a clique is found from its two highest labels (u, j):
//    one task per good pair, searching P = N(u) & N(j) & {labels < j} for a (k-4)-clique.  Tasks run under
//    OpenMP dynamic scheduling.  Search = BBMC: bitset greedy colouring, branch from the last colour class,
//    prune when the colour bound cannot reach the target.
//  * K_k - e (target Jk): a k-set with at most one bad pair.  No bad pair is the K_k case above.  Exactly one
//    bad pair {a, b}: it lies in an orbit O_i of the other side, so move it to {0, g^i}; the other k - 2 vertices
//    form a clique of the side inside N(0) & N(g^i).  One search per orbit of the other side, with every orbit
//    of the side allowed (the ordering argument does not apply: the pair moved is the bad one).
//  * Any clique found is printed and re-checked against the definition of the graph.
//
// Usage: cyc_verify p d MASK S T [--side g|c] [--method pairs] [--orbit i]
//   --method pairs: the pair-orbit search below instead of the triangle-orbit search (see further down);
//   --orbit i (pair-orbit search only): one orbit, for splitting a run.
//   --list FILE [--max-list N] (triangle-orbit search): write every k-clique of the searched side and go on;
//     every orbit of x -> ax + b (a in H) appears at least once in an uncapped run.  Exit 3.
// Exit: 0 valid (nothing found in what was searched), 1 forbidden clique found, 2 error.
// Build (Mac):   /usr/bin/clang -O3 -mcpu=native -Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include \
//                -L/opt/homebrew/opt/libomp/lib -lomp -o cyc_verify cyc_verify.c
// Build (Linux): gcc -O3 -march=native -fopenmp -o cyc_verify cyc_verify.c
// -DMAXW=2048 for common neighbourhoods above 1024 vertices.
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef MAXW
#define MAXW 1024
#endif
#define NW (MAXW / 64)
typedef uint64_t Set[NW];

static int p, d, g, nW, nw, norb;
static int *orb;                      // orb[x] = pair-orbit index of difference x (x != 0)
static char mask[64];                 // mask[i] = 1: orbit i is an edge of the graph
static char ok[64];                   // ok[i] = 1: orbit i is allowed in the current search
static int Wl[MAXW];
static Set A[MAXW];
static volatile int stop;
static int hit[MAXW];

static inline int has(const uint64_t *a, int v) { return (a[v >> 6] >> (v & 63)) & 1; }
static inline void put(uint64_t *a, int v) { a[v >> 6] |= 1ULL << (v & 63); }
static inline void del(uint64_t *a, int v) { a[v >> 6] &= ~(1ULL << (v & 63)); }
static inline int good(int x, int y) { int e = x - y; if (e < 0) e += p; return e && ok[orb[e]]; }

static int expand(const uint64_t *P0, int need, int *path, int depth, long *nodes) {
    if (need == 0) return 1;
    if (stop) return 0;
    ++*nodes;
    Set P, U, Q;
    int order[MAXW], col[MAXW], m = 0, c = 0, any = 0;
    for (int x = 0; x < nw; x++) { P[x] = U[x] = P0[x]; any |= P0[x] != 0; }
    while (any) {
        ++c; any = 0;
        memcpy(Q, U, nw * 8);
        for (int w = 0; w < nw; w++)
            while (Q[w]) {
                int v = (w << 6) + __builtin_ctzll(Q[w]);
                del(U, v);
                order[m] = v; col[m] = c; m++;
                Q[w] &= Q[w] - 1;
                for (int x = w; x < nw; x++) Q[x] &= ~A[v][x];   // colour classes are independent
            }
        for (int x = 0; x < nw; x++) any |= U[x] != 0;
    }
    if (c < need) return 0;
    Set N;
    for (int i = m - 1; i >= 0; i--) {
        if (col[i] < need) return 0;
        int v = order[i];
        path[depth] = v;
        if (need == 1) return 1;
        for (int x = 0; x < nw; x++) N[x] = P[x] & A[v][x];
        if (expand(N, need - 1, path, depth + 1, nodes)) return 1;
        if (stop) return 0;
        del(P, v);
    }
    return 0;
}

static int degkey[MAXW];
static int cmpdeg(const void *a, const void *b) { return degkey[*(const int *)b] - degkey[*(const int *)a]; }

// k-clique of the allowed graph (ok[]) through the pair {0, v}?  Prints it and returns 1 if so.
// jpair = 1: {0, v} is a bad pair and the k-set found is a K_k - e missing exactly that pair.
static int through_pair(int v, int k, const char *what, int o, int jpair) {
    static int tmp[MAXW], idx[MAXW];
    int nt = 0;
    for (int x = 1; x < p; x++) {
        if (x == v || !good(x, 0) || !good(x, v)) continue;
        if (nt >= MAXW) { fprintf(stderr, "common neighbourhood above MAXW=%d: rebuild with -DMAXW\n", MAXW); exit(2); }
        tmp[nt++] = x;
    }
    nW = nt; nw = (nW + 63) / 64; if (nw == 0) nw = 1;
    for (int i = 0; i < nW; i++) { idx[i] = i; degkey[i] = 0; for (int j = 0; j < nW; j++) degkey[i] += good(tmp[i], tmp[j]); }
    qsort(idx, nW, sizeof(int), cmpdeg);
    for (int i = 0; i < nW; i++) Wl[i] = tmp[idx[i]];
    memset(A, 0, sizeof A);
    for (int i = 0; i < nW; i++) for (int j = 0; j < nW; j++) if (i != j && good(Wl[i], Wl[j])) put(A[i], j);
    int target = k - 2, found = 0;
    long ntask = 0, tot = 0, done = 0;
    double t0 = omp_get_wtime();
    stop = 0;
    if (target <= 0) found = 1, hit[0] = -1;
    else if (target == 1) { if (nW) { found = 1; hit[0] = 0; hit[1] = -1; } }
    else {
        for (int u = 0; u < nW; u++) for (int j = 0; j < u; j++) ntask += has(A[u], j);
        int (*task)[2] = malloc((ntask + 1) * sizeof *task);
        long q0 = 0;
        for (int u = nW - 1; u >= 0; u--) for (int j = u - 1; j >= 0; j--) if (has(A[u], j)) { task[q0][0] = u; task[q0][1] = j; q0++; }
        #pragma omp parallel for schedule(dynamic, 8) reduction(+:tot)
        for (long q = 0; q < ntask; q++) {
            if (stop) continue;
            int u = task[q][0], j = task[q][1], path[MAXW];
            long nodes = 0;
            Set P;
            for (int x = 0; x < nw; x++) {
                int lo = x << 6;
                uint64_t keep = lo >= j ? 0 : (lo + 64 <= j ? ~0ULL : (1ULL << (j - lo)) - 1);
                P[x] = A[u][x] & A[j][x] & keep;
            }
            int r = expand(P, target - 2, path, 0, &nodes);
            tot += nodes;
            if (r) {
                #pragma omp critical
                if (!found) { found = 1; stop = 1; hit[0] = u; hit[1] = j; for (int i = 0; i < target - 2; i++) hit[2 + i] = path[i]; hit[target] = -1; }
            }
            long dn;
            #pragma omp atomic capture
            dn = ++done;
            if (dn % 50000 == 0) {
                #pragma omp critical
                fprintf(stderr, "    %ld/%ld tasks  %.0f s\n", dn, ntask, omp_get_wtime() - t0);
            }
        }
        free(task);
    }
    printf("  %s K%d%s, orbit %d (%spair {0,%d}): |W| %d, tasks %ld, nodes %ld, %.1f s: %s\n", what, k, jpair ? "-e" : "", o,
           jpair ? "missing " : "", v, nW, ntask, tot, omp_get_wtime() - t0, found ? "FOUND" : "none");
    fflush(stdout);
    if (found) {
        int set[MAXW], ns = 0, good_all = 1;
        set[ns++] = 0; set[ns++] = v;
        for (int i = 0; i < target && hit[i] >= 0; i++) set[ns++] = Wl[hit[i]];
        for (int a = 0; a < ns; a++) for (int b = a + 1; b < ns; b++)
            good_all &= (jpair && a == 0 && b == 1) ? !good(set[a], set[b]) : good(set[a], set[b]);
        printf("  %s K%d%s%s:", what, ns, jpair ? "-e (missing the first pair)" : "", good_all && ns == k ? "" : " (INTERNAL CHECK FAILED)");
        for (int a = 0; a < ns; a++) printf(" %d", set[a]);
        printf("\n");
        if (!good_all || ns != k) exit(2);
    }
    return found;
}


// ---------------------------------------------------------------------------------------------------------
// Triangle-orbit search (default for k >= 5; --pairs selects the pair-orbit search above).
//
// The pair-orbit search finds each k-clique once per pair it holds in the first orbit, and an exhaustive search
// repeats that redundancy on every partial clique.  One level deeper the affine group G = {x -> ax + b, a in H}
// has trivial (or tiny) stabilisers, so its orbits on triangles are a much finer invariant:
//  * key(T), for a triangle T of the side: translate each vertex of T to 0 in turn; the other two vertices
//    (x, y) have two normal forms under H: scale x to the representative g^j of its class (giving (j, y')), or
//    scale y likewise.  key(T) = the least j * p + y' over the six forms.  Triangles in one G-orbit have the
//    same key (and equal keys mean the same orbit), and T is in the orbit of {0, g^j, y'}.
//  * Take a k-clique and a triangle T of least key kappa in it.  Move T to its normal form {0, a, b}.  Every
//    triangle of the moved clique has key >= kappa.  So a k-clique exists iff for some normal-form triangle
//    {0, a, b} with key kappa there is a (k-3)-clique on
//        V = {x : x good with 0, a, b; key{0,a,x}, key{0,b,x}, key{a,b,x} >= kappa}
//    using only pairs {x, y} that are good and have key{0,x,y}, key{a,x,y}, key{b,x,y} >= kappa.
//    (Only the triangles through 0, a, b are constrained; ignoring the others keeps the search sound.)
//    The vertex set and the edge density both shrink as kappa grows, so only the first few percent of the
//    normal-form triangles cost anything.
//  * K_k - e: a k-set with exactly one bad pair {a, b} is a (k-1)-clique Q plus a vertex with exactly one bad
//    pair into Q.  So list every (k-1)-clique up to G by the same search (without stopping at the first) and
//    test each for such a vertex.
static int *cl, *inv_, *sgoodv;       // class of x (log mod d); inverse mod p; sgoodv[x] = difference x is a side pair
static long cj[64];
static uint32_t *Kt;                  // Kt[x * p + y] = key of {0, x, y}
static inline int md(int x) { return x < 0 ? x + p : x; }
static inline uint32_t form(int a, int b) { return (uint32_t)(cl[a] * p + (long)b * cj[cl[a]] % p * inv_[a] % p); }
static uint32_t key_slow(int x, int y) {
    uint32_t k = form(x, y), t;
    if ((t = form(y, x)) < k) k = t;
    int nx = md(-x), ny = md(-y), yx = md(y - x), xy = md(x - y);
    if ((t = form(nx, yx)) < k) k = t;
    if ((t = form(yx, nx)) < k) k = t;
    if ((t = form(ny, xy)) < k) k = t;
    if ((t = form(xy, ny)) < k) k = t;
    return k;
}
static inline uint32_t key3(int a, int x, int y) { return Kt[(long)md(x - a) * p + md(y - a)]; }  // key of {a, x, y}

struct Rep { int a, b; uint32_t kappa; };
struct TG {                            // one normal-form triangle's search graph
    int n, nw, *V; uint64_t *rows; int a, b; uint32_t kappa;
};
static int tri_k, tri_enum, tri_side_id, tri_found, tri_clique[MAXW];
static long tri_nodes, tri_leaves;
static int tri_bigV;
static int tri_recolor = 0;             // --recolor 1: Re-NUMBER recolouring (37% fewer nodes on Z1213, no faster)
static int tri_fast64 = 0;              // --fast64 1: single-word path below 65 candidates (slower: Z1213 19 vs 14 CPU-s)
static FILE *list_fp = NULL;          // --list FILE: write every k-clique found (one per line) and do not stop
static long list_n = 0, list_max = 0;  // --max-list N: stop after N cliques (0 = no cap)
static int tri_depth = 0;             // --tri-depth L: also require key >= kappa for triangles among the first L
                                      // search vertices and a candidate (all triangles of the clique when L is large)

static void tri_leaf(const struct TG *G, const int *path, int len) {   // path: labels in G, len = k - 3
    int Q[MAXW], nq = 0;
    Q[nq++] = 0; Q[nq++] = G->a; Q[nq++] = G->b;
    for (int i = 0; i < len; i++) Q[nq++] = G->V[path[i]];
    if (list_fp) {
        #pragma omp critical
        {
            for (int i = 0; i < nq; i++) fprintf(list_fp, i ? " %d" : "%d", Q[i]);
            fputc('\n', list_fp);
            if (++list_n % 1000 == 0) fflush(list_fp);
            if (list_max && list_n >= list_max) stop = 1;
        }
        return;
    }
    if (!tri_enum) {
        #pragma omp critical
        if (!tri_found) { tri_found = 1; stop = 1; memcpy(tri_clique, Q, nq * sizeof(int)); tri_clique[nq] = -1; }
        return;
    }
    #pragma omp atomic
    tri_leaves++;
    for (int y = 0; y < p; y++) {      // a vertex with exactly one bad pair into Q makes a K_(k+1) - e
        int badc = 0, in = 0;
        for (int i = 0; i < nq && badc < 2; i++) { if (Q[i] == y) { in = 1; break; } badc += !sgoodv[md(y - Q[i])]; }
        if (in || badc != 1) continue;
        #pragma omp critical
        if (!tri_found) { tri_found = 1; stop = 1; memcpy(tri_clique, Q, nq * sizeof(int)); tri_clique[nq] = y; tri_clique[nq + 1] = -1; }
        return;
    }
}

// Single-word search: the candidate set has at most 64 vertices, relabelled 0..n-1 (vs[i] = label in G), so every
// set is one uint64_t.  Same colouring bound and branching rule as tri_expand.
static void tri_ex64(const struct TG *G, const uint64_t *adj, const int *vs, uint64_t P, int need, int *path, int depth, long *nodes) {
    if (stop) return;
    if (need == 0) { tri_leaf(G, path, depth); return; }
    if (__builtin_popcountll(P) < need) return;
    ++*nodes;
    if (need == 1) {
        for (uint64_t m = P; m; m &= m - 1) {
            path[depth] = vs[__builtin_ctzll(m)];
            tri_leaf(G, path, depth + 1);
            if (stop || (!tri_enum && !list_fp)) return;
        }
        return;
    }
    unsigned char order[64]; int m = 0, c = 0;
    uint64_t U = P;
    while (U) {
        ++c;
        uint64_t Q = U;
        while (Q) {
            int v = __builtin_ctzll(Q);
            Q &= Q - 1; Q &= ~adj[v];
            U &= ~(1ULL << v);
            if (c >= need) order[m++] = (unsigned char)v;
        }
    }
    for (int i = m - 1; i >= 0; i--) {
        int v = order[i];
        path[depth] = vs[v];
        tri_ex64(G, adj, vs, P & adj[v], need - 1, path, depth + 1, nodes);
        if (stop) return;
        P &= ~(1ULL << v);
    }
}

static void tri_expand(const struct TG *G, const uint64_t *P0, int need, int *path, int depth, long *nodes) {
    if (stop) return;
    if (need == 0) { tri_leaf(G, path, depth); return; }
    const int nw_ = G->nw;
    Set P, U, Q;
    int any = 0, pc = 0;
    for (int x = 0; x < nw_; x++) { P[x] = U[x] = P0[x]; any |= P0[x] != 0; pc += __builtin_popcountll(P0[x]); }
    if (pc < need) return;
    ++*nodes;
    if (!any) return;
    if (need == 1) {
        for (int w = 0; w < nw_; w++) for (uint64_t m = P[w]; m; m &= m - 1) {
            path[depth] = (w << 6) + __builtin_ctzll(m);
            tri_leaf(G, path, depth + 1);
            if (stop || (!tri_enum && !list_fp)) return;
        }
        return;
    }
    // Greedy colouring, class by class.  Only vertices of colour >= need can extend to a clique of `need` more
    // vertices, so only those are listed for branching.  Recolouring (Tomita's Re-NUMBER, as in BBMCR): before a
    // vertex v takes a colour >= need, look for a class k1 < need with exactly one neighbour w of v and a class
    // k2 < need, k2 != k1, with no neighbour of w; then w moves to k2 and v takes k1, so v needs no branch.
    int order[MAXW], col[MAXW], m = 0, c = 0;
    Set Cl[tri_recolor ? need : 1];
    while (any) {
        ++c; any = 0;
        memcpy(Q, U, nw_ * 8);
        if (tri_recolor && c < need) memset(Cl[c], 0, nw_ * 8);
        for (int w = 0; w < nw_; w++)
            while (Q[w]) {
                int v = (w << 6) + __builtin_ctzll(Q[w]);
                del(U, v);
                Q[w] &= Q[w] - 1;
                const uint64_t *r = G->rows + (size_t)v * nw_;
                if (c < need) {
                    if (tri_recolor) put(Cl[c], v);
                } else {
                    int moved = 0;
                    if (tri_recolor) for (int k1 = 1; k1 < need && !moved; k1++) {
                        int cnt = 0, wv = -1;
                        for (int x = 0; x < nw_ && cnt < 2; x++) {
                            uint64_t t = Cl[k1][x] & r[x];
                            if (t) { cnt += (t & (t - 1)) ? 2 : 1; wv = (x << 6) + __builtin_ctzll(t); }
                        }
                        if (cnt == 0) { put(Cl[k1], v); moved = 1; break; }
                        if (cnt != 1) continue;
                        const uint64_t *rw = G->rows + (size_t)wv * nw_;
                        for (int k2 = 1; k2 < need; k2++) {
                            if (k2 == k1) continue;
                            int free2 = 1;
                            for (int x = 0; x < nw_; x++) if (Cl[k2][x] & rw[x]) { free2 = 0; break; }
                            if (free2) { del(Cl[k1], wv); put(Cl[k2], wv); put(Cl[k1], v); moved = 1; break; }
                        }
                    }
                    if (moved) continue;            // v has a colour < need: not a branching vertex, not in class c
                    order[m] = v; col[m] = c; m++;
                }
                for (int x = w; x < nw_; x++) Q[x] &= ~r[x];
            }
        for (int x = 0; x < nw_; x++) any |= U[x] != 0;
    }
    if (m == 0) return;
    if (pc <= 64 && tri_fast64 && depth > tri_depth) {
        // This node branches and its candidates fit one word: re-index them (vs[i] = label in G) and run the
        // children in the single-word search.  Done only after the bound, since most small nodes end here.
        int vs[64], n = 0; uint64_t adj[64], P1;
        short idx[MAXW];
        for (int w = 0; w < nw_; w++) for (uint64_t mm = P[w]; mm; mm &= mm - 1) { int y = (w << 6) + __builtin_ctzll(mm); idx[y] = (short)n; vs[n++] = y; }
        for (int i = 0; i < n; i++) {
            const uint64_t *r = G->rows + (size_t)vs[i] * nw_; uint64_t a = 0;
            for (int w = 0; w < nw_; w++) for (uint64_t mm = r[w] & P[w]; mm; mm &= mm - 1) a |= 1ULL << idx[(w << 6) + __builtin_ctzll(mm)];
            adj[i] = a;
        }
        P1 = n == 64 ? ~0ULL : (1ULL << n) - 1;
        for (int i = m - 1; i >= 0; i--) {
            int v = idx[order[i]];
            path[depth] = order[i];
            tri_ex64(G, adj, vs, P1 & adj[v], need - 1, path, depth + 1, nodes);
            if (stop) return;
            P1 &= ~(1ULL << v);
        }
        return;
    }
    Set N;
    for (int i = m - 1; i >= 0; i--) {
        int v = order[i];
        path[depth] = v;
        const uint64_t *r = G->rows + (size_t)v * nw_;
        for (int x = 0; x < nw_; x++) N[x] = P[x] & r[x];
        if (depth <= tri_depth) {       // triangles {c, v, y}, c an earlier search vertex
            const int ev = G->V[v];
            for (int w = 0; w < nw_; w++) for (uint64_t mm = N[w]; mm; mm &= mm - 1) {
                int y = (w << 6) + __builtin_ctzll(mm), ey = G->V[y];
                for (int i = 0; i < depth; i++) if (key3(G->V[path[i]], ev, ey) < G->kappa) { N[w] &= ~(1ULL << (y & 63)); break; }
            }
        }
        tri_expand(G, N, need - 1, path, depth + 1, nodes);
        if (stop) return;
        del(P, v);
    }
}

static void tri_rep(struct Rep R) {
    int a = R.a, b = R.b; uint32_t kap = R.kappa;
    int *tmp = malloc(p * sizeof(int)), nt = 0;
    for (int x = 1; x < p; x++) {
        if (x == a || x == b) continue;
        if (!sgoodv[x] || !sgoodv[md(x - a)] || !sgoodv[md(x - b)]) continue;
        if (Kt[(long)a * p + x] < kap || Kt[(long)b * p + x] < kap || key3(a, b, x) < kap) continue;
        tmp[nt++] = x;
    }
    if (nt < tri_k - 3) { free(tmp); return; }
    if (nt > MAXW) { fprintf(stderr, "search graph above MAXW=%d: rebuild with -DMAXW\n", MAXW); exit(2); }
    struct TG G; G.n = nt; G.nw = (nt + 63) / 64; G.a = a; G.b = b; G.kappa = kap;
    uint64_t *raw = calloc((size_t)nt * G.nw, 8);
    int *deg = calloc(nt, sizeof(int));
    #define TADJ(i, j) (sgoodv[md(tmp[i] - tmp[j])] && Kt[(long)tmp[i] * p + tmp[j]] >= kap && \
                        key3(a, tmp[i], tmp[j]) >= kap && key3(b, tmp[i], tmp[j]) >= kap)
    for (int i = 0; i < nt; i++) for (int j = i + 1; j < nt; j++) if (TADJ(i, j)) {
        raw[(size_t)i * G.nw + (j >> 6)] |= 1ULL << (j & 63); raw[(size_t)j * G.nw + (i >> 6)] |= 1ULL << (i & 63);
        deg[i]++; deg[j]++;
    }
    // relabel by non-increasing degree (counting sort keeps it thread-safe)
    int *ordr = malloc(nt * sizeof(int)), *pos = malloc(nt * sizeof(int)), q = 0;
    for (int dg = nt; dg >= 0; dg--) for (int i = 0; i < nt; i++) if (deg[i] == dg) { pos[i] = q; ordr[q++] = i; }
    G.V = malloc(nt * sizeof(int)); G.rows = calloc((size_t)nt * G.nw, 8);
    for (int i = 0; i < nt; i++) {
        G.V[pos[i]] = tmp[i];
        const uint64_t *r = raw + (size_t)i * G.nw; uint64_t *o = G.rows + (size_t)pos[i] * G.nw;
        for (int w = 0; w < G.nw; w++) for (uint64_t m = r[w]; m; m &= m - 1) { int j = pos[(w << 6) + __builtin_ctzll(m)]; o[j >> 6] |= 1ULL << (j & 63); }
    }
    free(raw); free(deg); free(ordr); free(pos); free(tmp);
    #pragma omp critical
    if (nt > tri_bigV) tri_bigV = nt;
    int need = tri_k - 4;               // after the top vertex u
    for (int u = nt - 1; u >= tri_k - 4 && !stop; u--) {
        #pragma omp task firstprivate(u) shared(G)
        {
            // Compact the subproblem below u: the graph induced on u's earlier neighbours, relabelled in the same
            // order, so the sets of this subtree span few words.
            int path[MAXW]; long nodes = 0; Set P;
            const uint64_t *r = G.rows + (size_t)u * G.nw;
            int *loc = malloc(G.n * sizeof(int)), n2 = 0;
            for (int w = 0; w < G.nw; w++) for (uint64_t mm = r[w]; mm; mm &= mm - 1) {
                int y = (w << 6) + __builtin_ctzll(mm);
                if (y < u) loc[n2++] = y;
            }
            if (n2 >= need && !stop) {
                struct TG S; S.n = n2 + 1; S.nw = (n2 + 1 + 63) / 64; S.a = G.a; S.b = G.b; S.kappa = G.kappa;
                S.V = malloc((n2 + 1) * sizeof(int)); S.rows = calloc((size_t)(n2 + 1) * S.nw, 8);
                for (int i = 0; i < n2; i++) {
                    S.V[i] = G.V[loc[i]];
                    const uint64_t *ri = G.rows + (size_t)loc[i] * G.nw; uint64_t *o = S.rows + (size_t)i * S.nw;
                    for (int j = 0; j < n2; j++) if (has(ri, loc[j])) o[j >> 6] |= 1ULL << (j & 63);
                }
                S.V[n2] = G.V[u];                   // u keeps a label (n2) so the path can name it
                for (int x = 0; x < S.nw; x++) P[x] = 0;
                for (int i = 0; i < n2; i++) put(P, i);
                path[0] = n2;
                tri_expand(&S, P, need, path, 1, &nodes);
                free(S.V); free(S.rows);
            }
            free(loc);
            #pragma omp atomic
            tri_nodes += nodes;
        }
    }
    #pragma omp taskwait
    free(G.V); free(G.rows);
}

static void tri_tables(void) {
    if (Kt) return;
    cl = malloc(p * sizeof(int)); inv_ = malloc(p * sizeof(int)); sgoodv = malloc(p * sizeof(int));
    long x = 1;
    for (int e = 0; e < p - 1; e++, x = x * g % p) { cl[x] = e % d; if (e < 64) cj[e] = x; }
    inv_[1] = 1;
    for (int i = 2; i < p; i++) inv_[i] = (int)((p - (long)(p / i) * inv_[p % i] % p) % p);
    Kt = malloc((size_t)p * p * sizeof(uint32_t));
    #pragma omp parallel for schedule(dynamic, 16)
    for (int a = 1; a < p; a++) for (int b = 1; b < p; b++) Kt[(long)a * p + b] = a == b ? 0 : key_slow(a, b);
}

// k-clique of the side (enumerate = 0), or with enumerate = 1 a k-clique plus a vertex with exactly one bad pair
// into it (a K_(k+1) - e).  Returns 1 if found (printed and re-checked).  Needs k >= 4.
static int tri_search(int side, int k, int enumerate, const char *what) {
    tri_tables();
    sgoodv[0] = 0;
    for (int x = 1; x < p; x++) sgoodv[x] = mask[orb[x]] == side;
    int nrep = 0, cap = 1024;
    struct Rep *reps = malloc(cap * sizeof *reps);
    for (int j = 0; j < d; j++) {                     // keys ascend with (j, z)
        int a = (int)cj[j];
        if (!sgoodv[a]) continue;
        for (int z = 1; z < p; z++) {
            if (z == a || !sgoodv[z] || !sgoodv[md(z - a)]) continue;
            if (Kt[(long)a * p + z] != (uint32_t)(j * p + z)) continue;
            if (nrep == cap) reps = realloc(reps, (cap *= 2) * sizeof *reps);
            reps[nrep++] = (struct Rep){a, z, (uint32_t)(j * p + z)};
        }
    }
    tri_k = k; tri_enum = enumerate; tri_side_id = side; tri_found = 0; tri_nodes = 0; tri_leaves = 0; tri_bigV = 0; stop = 0;
    double t0 = omp_get_wtime();
    long done = 0;
    #pragma omp parallel
    #pragma omp single
    for (int i = 0; i < nrep && !stop; i++) {
        #pragma omp task firstprivate(i) untied
        {
            if (!stop) tri_rep(reps[i]);
            long dn;
            #pragma omp atomic capture
            dn = ++done;
            if (dn % 50 == 0 || dn == 5 || dn == 20) {
                #pragma omp critical
                fprintf(stderr, "    %ld/%d triangle classes  %.0f s\n", dn, nrep, omp_get_wtime() - t0);
            }
        }
    }
    free(reps);
    if (enumerate)
        printf("  %s K%d-e via its K%d cliques (triangle orbits): %d classes, largest graph %d, nodes %ld, K%d images %ld, %.1f s: %s\n",
               what, k + 1, k, nrep, tri_bigV, tri_nodes, k, tri_leaves, omp_get_wtime() - t0, tri_found ? "FOUND" : "none");
    else
        printf("  %s K%d (triangle orbits): %d classes, largest graph %d, nodes %ld, %.1f s: %s\n",
               what, k, nrep, tri_bigV, tri_nodes, omp_get_wtime() - t0, tri_found ? "FOUND" : "none");
    fflush(stdout);
    if (tri_found) {
        int ns = 0, badc = 0;
        while (tri_clique[ns] >= 0) ns++;
        for (int i = 0; i < ns; i++) for (int j = i + 1; j < ns; j++) {
            if (tri_clique[i] == tri_clique[j]) badc += 100;
            badc += !sgoodv[md(tri_clique[i] - tri_clique[j])];
        }
        int fine = enumerate ? (ns == k + 1 && badc == 1) : (ns == k && badc == 0);
        printf("  %s K%d%s%s:", what, ns, enumerate ? "-e" : "", fine ? "" : " (INTERNAL CHECK FAILED)");
        for (int i = 0; i < ns; i++) printf(" %d", tri_clique[i]);
        printf("\n");
        if (!fine) exit(2);
    }
    return tri_found;
}

static int use_pairs = 0;

// side: 1 = graph (orbits with mask 1), 0 = complement.  Returns 1 if a k-clique of that side exists, or with
// J = 1 a K_k - e (k-set with at most one bad pair).
static int side_has(int side, int k, int only, int J) {
    const char *what = side ? "graph" : "complement";
    int any = 0;
    for (int i = 0; i < norb; i++) any |= mask[i] == side;
    if (k <= 1 || (J && k == 2)) return 1;
    if (!any) return 0;
    if (k == 2) return 1;
    if (!use_pairs && only < 0 && k >= 5 + J) {       // triangle-orbit search
        if (tri_search(side, k, 0, what)) return 1;
        return J ? tri_search(side, k - 1, 1, what) : 0;
    }
    long v = 1;
    for (int i = 0; i < norb; i++, v = v * g % p) {
        if (mask[i] != side || (only >= 0 && only != i)) continue;
        for (int j = 0; j < norb; j++) ok[j] = mask[j] == side && j >= i;
        if (through_pair((int)v, k, what, i, 0)) return 1;
    }
    if (!J) return 0;
    v = 1;
    for (int i = 0; i < norb; i++, v = v * g % p) {   // exactly one bad pair, in orbit i of the other side
        if (mask[i] == side || (only >= 0 && only != i)) continue;
        for (int j = 0; j < norb; j++) ok[j] = mask[j] == side;
        if (through_pair((int)v, k, what, i, 1)) return 1;
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: cyc_verify p d MASK S T [--side g|c] [--orbit i]   (S, T: 8, K8 or J8)\n"); return 2; }
    p = atoi(argv[1]); d = atoi(argv[2]);
    const char *ms = argv[3];
    int sJ = argv[4][0] == 'J', tJ = argv[5][0] == 'J';
    int s = atoi(argv[4] + (argv[4][0] == 'J' || argv[4][0] == 'K')), t = atoi(argv[5] + (argv[5][0] == 'J' || argv[5][0] == 'K'));
    int which = 0, only = -1;
    if (s < 2 || t < 2) { fprintf(stderr, "bad targets\n"); return 2; }
    for (int i = 6; i + 1 < argc; i += 2) {
        if (!strcmp(argv[i], "--side")) which = argv[i + 1][0] == 'g' ? 1 : 2;
        else if (!strcmp(argv[i], "--orbit")) only = atoi(argv[i + 1]);
        else if (!strcmp(argv[i], "--method")) use_pairs = !strcmp(argv[i + 1], "pairs");
        else if (!strcmp(argv[i], "--tri-depth")) tri_depth = atoi(argv[i + 1]);
        else if (!strcmp(argv[i], "--recolor")) tri_recolor = atoi(argv[i + 1]);
        else if (!strcmp(argv[i], "--fast64")) tri_fast64 = atoi(argv[i + 1]);
        else if (!strcmp(argv[i], "--list")) { list_fp = fopen(argv[i + 1], "w"); if (!list_fp) { perror(argv[i + 1]); return 2; } }
        else if (!strcmp(argv[i], "--max-list")) list_max = atol(argv[i + 1]);
        else { fprintf(stderr, "unknown option %s\n", argv[i]); return 2; }
    }
    if (p < 3 || d < 1 || d > 63 || (p - 1) % d || (int)strlen(ms) != d) { fprintf(stderr, "need d | p-1 and |MASK| = d\n"); return 2; }
    for (int q = 2; (long)q * q <= p; q++) if (p % q == 0) { fprintf(stderr, "p is not prime\n"); return 2; }
    for (g = 2;; g++) {                               // least primitive root
        long m = p - 1; int isroot = 1;
        for (long q = 2; q <= m && isroot; q++) if (m % q == 0) {
            long e = (p - 1) / q, r = 1, b = g;
            for (; e; e >>= 1, b = b * b % p) if (e & 1) r = r * b % p;
            isroot = r != 1;
            while (m % q == 0) m /= q;
        }
        if (isroot) break;
    }
    int neg = (int)(((p - 1) / 2) % d);                // class of -1
    for (int i = 0; i < d; i++) {
        if (ms[i] != '0' && ms[i] != '1') { fprintf(stderr, "MASK must be 0/1\n"); return 2; }
        if (ms[i] != ms[(i + neg) % d]) { fprintf(stderr, "MASK is not symmetric: the graph would be directed\n"); return 2; }
    }
    norb = neg ? d / 2 : d;                            // neg is 0 or d/2
    for (int i = 0; i < norb; i++) mask[i] = ms[i] - '0';
    orb = malloc(p * sizeof(int));
    long x = 1;
    for (int e = 0; e < p - 1; e++, x = x * g % p) orb[x] = (e % d) % norb;
    printf("Cay(Z_%d, classes %s of index %d), g = %d, %d pair orbits, %d threads; claim: no K%d%s, no co-K%d%s\n",
           p, ms, d, g, norb, omp_get_max_threads(), s, sJ ? "-e" : "", t, tJ ? "-e" : "");
    int bad = 0;
    if (which != 2) bad |= side_has(1, s, only, sJ);
    if (!bad && which != 1) bad |= side_has(0, t, only, tJ);
    if (list_fp) {
        fclose(list_fp);
        printf("LIST MODE: %ld cliques written%s (each orbit of the affine group at least once when uncapped)\n",
               list_n, list_max && list_n >= list_max ? ", CAPPED" : "");
        return 3;
    }
    if (bad) { printf("INVALID\n"); return 1; }
    if (which || only >= 0) printf("PART OK (searched part only)\n");
    else if (sJ || tJ) printf("VALID: R(%c%d,%c%d) >= %d\n", sJ ? 'J' : 'K', s, tJ ? 'J' : 'K', t, p + 1);
    else printf("VALID: R(%d,%d) >= %d\n", s, t, p + 1);
    return 0;
}
