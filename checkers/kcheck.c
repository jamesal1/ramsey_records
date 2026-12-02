// kcheck: decide whether a graph is a (K_a, K_b)-graph: no K_a in the graph and no K_b in its complement.
// Decision version only (no clique numbers, no K_s - e), for big K/K witnesses where jcheck's full profile is slow.
//
// Method: a clique K_s exists iff for some vertex v (its first vertex in a degeneracy order) the later
// neighbours of v contain a K_{s-1}. Each such piece is searched by branch and bound with greedy colouring
// (Tomita's MCQ bound), pruning any branch that cannot reach the target size. Each side is relabelled by
// non-increasing degree first, so the greedy colouring (which takes vertices in label order) gives MCQ's
// tighter bound. Pieces are independent, so "--part i/N" checks only the pieces with index = i mod N.
//
// "--must LO:HI" (complement side only) searches just the K_b that contain a vertex in LO..HI-1: those vertices
// come first in the order and only their pieces are searched. Use it when the complement minus that range is
// known to have no K_b by other means (e.g. a glued graph: the two seed copies have independence <= 11 each).
//
// "--through V1,V2,..." (complement side only) searches just the K_b through one of the listed vertices, each
// in its whole neighbourhood. With a group K of automorphisms and a set S every K_b must meet, one vertex per
// K-orbit of S suffices (any K_b meeting S has an image through a listed vertex).
//
// "--limit L" (L > 1) keeps searching after a hit and prints up to L cliques (one per line, a clique may repeat
// when it passes through several --through vertices), then stops; lazy_extend.py uses it to collect violations.
//
// Usage: kcheck FILE.g6 A B [--part i/N] [--must LO:HI | --through LIST] [--limit L]
// Exit status: 0 no forbidden clique found (in this part), 1 one found (printed), 2 usage or input error.
// Build: cc -O3 -march=native -o kcheck kcheck.c
//        cc -O3 -march=native -DMAXN=4096 -o kcheck_big kcheck.c   (graphs above 1024 vertices; or `make kcheck-big`)
// A graph above MAXN vertices is an input error (exit 2); ramsey_graphs.kcheck_path(n) picks the binary.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef MAXN
#define MAXN 1024  // the word count W is fixed at compile time, so a larger MAXN slows small graphs
#endif
#define W (MAXN / 64)
typedef uint64_t Set[W];

static int n, nw;                 // vertices, 64-bit words in use
static Set adj[2][MAXN];          // [0] graph, [1] complement (original labels)
static Set B[MAXN];               // the side being searched, relabelled by degree
static int lab[MAXN], unlab[MAXN];  // original -> relabelled, relabelled -> original
static int found[MAXN], nfound, path[MAXN];
static int must_lo = -1, must_hi = -1;
static int through[MAXN], nthrough = -1;

static inline int popc(const uint64_t *a) {
    int c = 0;
    for (int i = 0; i < nw; i++) c += __builtin_popcountll(a[i]);
    return c;
}
static inline int has(const uint64_t *a, int v) { return (a[v >> 6] >> (v & 63)) & 1; }
static inline void put(uint64_t *a, int v) { a[v >> 6] |= 1ULL << (v & 63); }

static int read_g6(const char *file) {
    FILE *f = fopen(file, "r");
    if (!f) return -1;
    static char line[MAXN * MAXN / 6 + 64];
    if (!fgets(line, sizeof line, f)) { fclose(f); return -1; }
    fclose(f);
    char *s = line;
    if (!strncmp(s, ">>graph6<<", 10)) s += 10;
    int p;
    if (s[0] == '~') {
        if (s[1] == '~') return -1;
        n = ((s[1] - 63) << 12) | ((s[2] - 63) << 6) | (s[3] - 63);
        p = 4;
    } else {
        n = s[0] - 63;
        p = 1;
    }
    if (n < 1 || n > MAXN) return -1;
    nw = (n + 63) / 64;
    int bit = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++, bit++) {
            int ch = s[p + bit / 6] - 63;
            if (ch < 0 || ch > 63) return -1;
            if ((ch >> (5 - bit % 6)) & 1) { put(adj[0][i], j); put(adj[0][j], i); }
        }
    for (int v = 0; v < n; v++)
        for (int u = 0; u < n; u++)
            if (u != v && !has(adj[0][v], u)) put(adj[1][v], u);
    return 0;
}

static int limit_cliques = 1, nreported = 0, report_side = 0;  // --limit L: report up to L cliques, then stop

static void print_path(int size) {  // the clique in path[0..size-1], in original labels, verified
    int orig[MAXN];
    for (int i = 0; i < size; i++) orig[i] = unlab[path[i]];
    for (int i = 0; i < size; i++)
        for (int j = i + 1; j < size; j++)
            if (!has(adj[report_side][orig[i]], orig[j])) {
                fprintf(stderr, "internal error: witness is not a clique\n");
                exit(2);
            }
    printf("%s contains K%d:", report_side ? "complement" : "graph", size);
    for (int i = 0; i < size; i++) printf(" %d", orig[i]);
    printf("\n");
}

static int expand(const uint64_t *P0, int size, int target) {
    if (size >= target) {
        if (limit_cliques > 1) {  // collect mode: print it and keep searching until the limit
            print_path(size);
            return ++nreported >= limit_cliques;
        }
        nfound = size;
        memcpy(found, path, sizeof(int) * size);
        return 1;
    }
    Set P;
    memcpy(P, P0, sizeof(uint64_t) * nw);
    if (size + popc(P) < target) return 0;
    int order[MAXN], col[MAXN], m = 0, c = 0;
    Set U;
    memcpy(U, P, sizeof(uint64_t) * nw);
    int left = popc(U);
    while (left) {  // greedy colouring in label (= degree) order: colour classes are independent sets
        c++;
        Set Q;
        memcpy(Q, U, sizeof(uint64_t) * nw);
        for (int i = 0; i < nw; i++)
            while (Q[i]) {
                int v = i * 64 + __builtin_ctzll(Q[i]);
                U[i] &= ~(1ULL << (v & 63));
                for (int w = i; w < nw; w++) Q[w] &= ~B[v][w];
                Q[i] &= ~(1ULL << (v & 63));
                order[m] = v;
                col[m] = c;
                m++;
                left--;
            }
    }
    for (int i = m - 1; i >= 0; i--) {
        if (size + col[i] < target) return 0;  // colours bound the clique size in what is left
        int v = order[i];
        Set NP;
        for (int w = 0; w < nw; w++) NP[w] = P[w] & B[v][w];
        path[size] = v;
        if (expand(NP, size + 1, target)) return 1;
        P[v >> 6] &= ~(1ULL << (v & 63));
    }
    return 0;
}

static int by_deg_desc(const void *a, const void *b) {
    const int *x = a, *y = b;  // pairs (degree, vertex)
    return x[0] != y[0] ? y[0] - x[0] : x[1] - y[1];
}

static void relabel(int g) {
    static int pr[MAXN][2];
    for (int v = 0; v < n; v++) { pr[v][0] = popc(adj[g][v]); pr[v][1] = v; }
    qsort(pr, n, sizeof pr[0], by_deg_desc);
    for (int k = 0; k < n; k++) { unlab[k] = pr[k][1]; lab[pr[k][1]] = k; }
    for (int k = 0; k < n; k++) {
        memset(B[k], 0, sizeof B[k]);
        for (int u = 0; u < n; u++)
            if (has(adj[g][unlab[k]], u)) put(B[k], lab[u]);
    }
}

static void degeneracy(int *ord) {  // relabelled vertices, repeatedly removing one of minimum remaining degree
    int deg[MAXN], removed[MAXN] = {0};
    for (int v = 0; v < n; v++) deg[v] = popc(B[v]);
    for (int k = 0; k < n; k++) {
        int best = -1;
        for (int v = 0; v < n; v++)
            if (!removed[v] && (best < 0 || deg[v] < deg[best])) best = v;
        ord[k] = best;
        removed[best] = 1;
        for (int u = 0; u < n; u++)
            if (!removed[u] && has(B[best], u)) deg[u]--;
    }
}

static int report(int g, int s) {
    for (int i = 0; i < nfound; i++) found[i] = unlab[found[i]];
    for (int i = 0; i < nfound; i++)  // re-verify on the original adjacency
        for (int j = i + 1; j < nfound; j++)
            if (!has(adj[g][found[i]], found[j])) {
                fprintf(stderr, "internal error: witness is not a clique\n");
                exit(2);
            }
    printf("%s contains K%d:", g ? "complement" : "graph", s);
    for (int i = 0; i < nfound; i++) printf(" %d", found[i]);
    printf("\n");
    return 1;
}

static int side(int g, int s, int part, int parts) {
    relabel(g);
    report_side = g;
    if (g == 1 && nthrough >= 0) {
        for (int k = 0; k < nthrough; k++) {
            if (k % parts != part) continue;
            int v = lab[through[k]];
            path[0] = v;
            if (expand(B[v], 1, s)) return limit_cliques > 1 ? 1 : report(g, s);
        }
        return limit_cliques > 1 && nreported > 0;
    }
    int ord[MAXN], pos[MAXN], limit = n;
    degeneracy(ord);
    if (g == 1 && must_lo >= 0) {  // vertices of the must range first, in degeneracy order, then the rest
        int tmp[MAXN], m = 0;
        for (int k = 0; k < n; k++) if (unlab[ord[k]] >= must_lo && unlab[ord[k]] < must_hi) tmp[m++] = ord[k];
        limit = m;
        for (int k = 0; k < n; k++) if (!(unlab[ord[k]] >= must_lo && unlab[ord[k]] < must_hi)) tmp[m++] = ord[k];
        memcpy(ord, tmp, sizeof(int) * n);
    }
    for (int k = 0; k < n; k++) pos[ord[k]] = k;
    for (int k = 0; k < limit; k++) {
        if (k % parts != part) continue;
        int v = ord[k];
        Set P = {0};
        for (int u = 0; u < n; u++)
            if (pos[u] > k && has(B[v], u)) put(P, u);
        path[0] = v;
        if (expand(P, 1, s)) return limit_cliques > 1 ? 1 : report(g, s);
    }
    return limit_cliques > 1 && nreported > 0;
}

int main(int argc, char **argv) {
    if (argc < 4 || argc % 2) {
        fprintf(stderr, "usage: kcheck FILE.g6 A B [--part i/N] [--must LO:HI | --through LIST]\n");
        return 2;
    }
    int a = atoi(argv[2]), b = atoi(argv[3]), part = 0, parts = 1;
    for (int i = 4; i + 1 < argc; i += 2) {
        if (!strcmp(argv[i], "--part")) {
            if (sscanf(argv[i + 1], "%d/%d", &part, &parts) != 2 || parts < 1 || part < 0 || part >= parts) {
                fprintf(stderr, "bad --part\n");
                return 2;
            }
        } else if (!strcmp(argv[i], "--must")) {
            if (sscanf(argv[i + 1], "%d:%d", &must_lo, &must_hi) != 2 || must_lo < 0 || must_hi <= must_lo) {
                fprintf(stderr, "bad --must\n");
                return 2;
            }
        } else if (!strcmp(argv[i], "--limit")) {
            limit_cliques = atoi(argv[i + 1]);
            if (limit_cliques < 1) {
                fprintf(stderr, "bad --limit\n");
                return 2;
            }
        } else if (!strcmp(argv[i], "--through")) {
            nthrough = 0;
            for (char *t = strtok(argv[i + 1], ","); t; t = strtok(NULL, ",")) through[nthrough++] = atoi(t);
        } else {
            fprintf(stderr, "unknown option %s\n", argv[i]);
            return 2;
        }
    }
    if (a < 2 || b < 2 || read_g6(argv[1])) {
        fprintf(stderr, "bad arguments or graph file\n");
        return 2;
    }
    for (int k = 0; k < nthrough; k++)
        if (through[k] < 0 || through[k] >= n) { fprintf(stderr, "bad --through vertex\n"); return 2; }
    if (side(0, a, part, parts) || side(1, b, part, parts)) return 1;
    printf("n=%d part %d/%d: no K%d in the graph, no K%d in the complement%s\n", n, part, parts, a, b,
           must_lo >= 0 ? " through the --must range" : nthrough >= 0 ? " through the --through vertices" : "");
    return 0;
}
