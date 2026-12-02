// Read a graph6 line from stdin. Print omega and the largest s such that some s-set misses
// at most one edge (largest K_s - e or K_s), for the graph and for its complement.
// gJ = max(omega, max over pairs u<v of 2 + omega(N(u) & N(v))).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 1024
#define W (MAXN / 64)
static uint64_t adj[MAXN][W];
static int n, best;

static int popc(const uint64_t *a) { int c = 0; for (int i = 0; i < W; i++) c += __builtin_popcountll(a[i]); return c; }

static void expand(int size, uint64_t *P) {
    if (!popc(P)) { if (size > best) best = size; return; }
    int order[MAXN], col[MAXN], m = 0, c = 0;
    uint64_t U[W]; memcpy(U, P, sizeof U);
    while (popc(U)) {
        c++;
        uint64_t Q[W]; memcpy(Q, U, sizeof Q);
        for (;;) {
            int v = -1;
            for (int i = 0; i < W; i++) if (Q[i]) { v = i * 64 + __builtin_ctzll(Q[i]); break; }
            if (v < 0) break;
            U[v >> 6] &= ~(1ULL << (v & 63)); Q[v >> 6] &= ~(1ULL << (v & 63));
            for (int i = 0; i < W; i++) Q[i] &= ~adj[v][i];
            order[m] = v; col[m] = c; m++;
        }
    }
    uint64_t PP[W]; memcpy(PP, P, sizeof PP);
    for (int i = m - 1; i >= 0; i--) {
        if (size + col[i] <= best) return;
        int v = order[i]; uint64_t NP[W];
        for (int j = 0; j < W; j++) NP[j] = PP[j] & adj[v][j];
        expand(size + 1, NP);
        PP[v >> 6] &= ~(1ULL << (v & 63));
    }
}
static int omega_of(uint64_t *P) { best = 0; expand(0, P); return best; }

static void report(const char *label) {
    uint64_t P[W] = {0};
    for (int i = 0; i < n; i++) P[i >> 6] |= 1ULL << (i & 63);
    int om = omega_of(P), gj = om;
    for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) {
        for (int i = 0; i < W; i++) P[i] = adj[u][i] & adj[v][i];
        best = gj - 2;  // only look for strictly larger
        expand(0, P);
        if (best + 2 > gj) gj = best + 2;
    }
    printf("%s: omega=%d largest K_s-e-or-K_s s=%d  (no J%d, no K%d)\n", label, om, gj, gj + 1, om + 1);
}

int main(void) {
    static char line[1 << 20];
    if (!fgets(line, sizeof line, stdin)) return 1;
    char *s = line;
    if (s[0] == '~') { n = ((s[1] - 63) << 12) | ((s[2] - 63) << 6) | (s[3] - 63); s += 4; }
    else { n = s[0] - 63; s++; }
    if (n > MAXN) { fprintf(stderr, "too big\n"); return 1; }
    int k = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++) {
        int byte = s[k / 6] - 63, bit = (byte >> (5 - k % 6)) & 1;
        if (bit) { adj[i][j >> 6] |= 1ULL << (j & 63); adj[j][i >> 6] |= 1ULL << (i & 63); }
    }
    printf("n=%d\n", n);
    report("graph     ");
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (i != j) adj[i][j >> 6] ^= 1ULL << (j & 63);
    report("complement");
    return 0;
}
