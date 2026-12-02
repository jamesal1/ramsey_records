/*
 * check_thin.c: exact checker for a graph obtained by deleting vertices from a circulant.
 *
 * Input: the witness G, the base graph B (a circulant on Z_N, vertex i = residue i) and the
 * deleted set D. G must be B minus D with the remaining vertices in their original order.
 * Everything below is checked here; nothing about B, its symmetries or D is taken on trust.
 *
 * Method (for "G avoids A, complement of G avoids K_t"):
 *   1. B is a circulant: N(i) = i + S for every i, with S = N(0).
 *   2. M = { a : gcd(a, N) = 1 and a*S = S } is computed by trying every unit. The maps
 *      x -> a*x + b (a in M, b in Z_N) are automorphisms of B and of its complement.
 *   3. G is B minus D (same edges among the kept vertices, kept order).
 *   4. A in G: an induced subgraph of B, so it suffices that B has no A. B is vertex-transitive
 *      (translations), so one root (vertex 0) is searched, as in check.c --auts.
 *   5. K_t in the complement of G is an independent t-set I of B that misses D. I has two
 *      vertices u, v with v - u = d not in S. The map x -> a*(x - u) (or with u and v swapped)
 *      sends {u, v} to {0, a*d} (or {0, -a*d}); choosing a in M lands on one representative
 *      d0 of the orbit of d under multiplication by M and by -1. So every such I is an image
 *      sigma^-1(T) of an independent t-set T of B through {0, d0}, and I misses D exactly when
 *      T misses sigma(D). All T are enumerated (cliques of size t - 2 in the complement of B,
 *      inside the common non-neighbourhood of 0 and d0), and for each T and each a in M the
 *      shifts b with (a*T + b) n D = {} are counted; there must be none.
 *
 * Build and run:
 *   cc -O2 -o check_thin checkers/check_thin.c
 *   ./check_thin graphs/K4_K24_n368.g6 K4 K24 --base bases/LinCa_Z457_quartic.g6 --deleted 17,20,...
 * Exit status: 0 valid, 1 invalid, 2 usage or input error (including unsupported inputs).
 */

#define CHECK_NO_MAIN
#include "check.c"

static set_t base[MAXN], cbase[MAXN];
static int nb, S[MAXN], ns, mult[MAXN], nmult, isdel[MAXN], dl[MAXN], nd;
static long n_sets;
static int bad_found, bad_set[MAXN], t_target;

static int mod(long x) { long r = x % nb; return (int)(r < 0 ? r + nb : r); }
static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }

/* every affine image a*T + b of the independent set T = witness[0..t-1] must meet D */
static int check_images(void) {
    static unsigned char hit[MAXN];
    for (int k = 0; k < nmult; k++) {
        long a = mult[k];
        memset(hit, 0, nb);
        int covered = 0;
        for (int i = 0; i < t_target && covered < nb; i++) {
            int ax = mod(a * witness[i]);
            for (int j = 0; j < nd; j++) {
                int b = mod((long)dl[j] - ax);
                if (!hit[b]) { hit[b] = 1; covered++; }
            }
        }
        if (covered < nb) {
            for (int b = 0; b < nb; b++)
                if (!hit[b]) {
                    for (int i = 0; i < t_target; i++) bad_set[i] = mod(a * witness[i] + b);
                    return 0;
                }
        }
    }
    return 1;
}

/* Enumerate all cliques of cbase of size t_target extending witness[0..depth-1] inside cand
 * (Tomita's MCQ order): greedily colour cand, then branch on vertices from the highest colour
 * down. A vertex of colour c heads at most a c-clique within the vertices not yet branched on
 * (they all have colour <= c), so once depth + c < t_target nothing further can complete. */
static int enum_sets(int depth, set_t cand) {
    if (depth == t_target) {
        n_sets++;
        return check_images();
    }
    int need = t_target - depth, cnt = popc(&cand);
    if (cnt < need) return 1;
    int order[MAXN], col[MAXN], m = 0, c = 0;
    set_t rest = cand;
    while (first(&rest) >= 0) { /* colour classes, each a greedy independent set of cbase */
        c++;
        set_t q = rest;
        int v;
        while ((v = first(&q)) >= 0) {
            del(&q, v);
            del(&rest, v);
            for (int i = 0; i < nw; i++) q.w[i] &= ~cbase[v].w[i];
            order[m] = v;
            col[m++] = c;
        }
    }
    for (int i = m - 1; i >= 0; i--) {
        if (col[i] < need) return 1;
        int v = order[i];
        witness[depth] = v;
        set_t next;
        and_(&next, &cand, &cbase[v]);
        if (!enum_sets(depth + 1, next)) return 0;
        del(&cand, v);
    }
    return 1;
}

static void parse_list(const char *s) {
    char *end;
    while (*s) {
        long v = strtol(s, &end, 10);
        if (end == s || v < 0 || v >= nb || isdel[v]) die("--deleted must list distinct base vertices");
        isdel[v] = 1;
        dl[nd++] = (int)v;
        s = (*end == ',') ? end + 1 : end;
        if (*end && *end != ',') die("--deleted must be a comma-separated list");
    }
}

int main(int argc, char **argv) {
    if (argc != 8 || strcmp(argv[4], "--base") || strcmp(argv[6], "--deleted")) {
        fprintf(stderr, "usage: %s GRAPH G_AVOIDS COMPLEMENT_AVOIDS --base BASE --deleted v1,v2,...\n", argv[0]);
        return 2;
    }
    setvbuf(stdout, NULL, _IOLBF, 0);
    char ka, kb;
    int sa, sb;
    parse_forbidden(argv[2], &ka, &sa);
    parse_forbidden(argv[3], &kb, &sb);
    if (kb != 'K') die("check_thin handles a complete graph on the complement side only");

    /* base graph */
    char *buf = read_file(argv[5]);
    char *start = buf + strspn(buf, " \t\r\n");
    if (start[0] == '0' || start[0] == '1') parse_matrix(start); else parse_graph6(start);
    nb = n;
    nw = (nb + 63) / 64;
    for (int i = 0; i < nb; i++) {
        base[i] = adj[i];
        memset(&cbase[i], 0, sizeof cbase[i]);
        for (int j = 0; j < nb; j++)
            if (j != i && !has(&base[i], j)) add(&cbase[i], j);
    }
    free(buf);
    for (int s = 1; s < nb; s++)
        if (has(&base[0], s)) S[ns++] = s;
    for (int i = 0; i < nb; i++)
        for (int j = 0; j < nb; j++)
            if (j != i && has(&base[i], j) != has(&base[0], mod(j - i))) die("base is not a circulant on Z_N");
    for (int a = 1; a < nb; a++) {
        if (gcd(a, nb) != 1) continue;
        int ok = 1;
        for (int k = 0; k < ns && ok; k++) ok = has(&base[0], mod((long)a * S[k]));
        if (ok) mult[nmult++] = a;
    }

    /* witness = base minus D */
    parse_list(argv[7]);
    memset(adj, 0, sizeof adj);
    buf = read_file(argv[1]);
    start = buf + strspn(buf, " \t\r\n");
    if (start[0] == '0' || start[0] == '1') parse_matrix(start); else parse_graph6(start);
    free(buf);
    if (n != nb - nd) die("witness size is not base size minus |D|");
    int keep[MAXN], k = 0;
    for (int v = 0; v < nb; v++)
        if (!isdel[v]) keep[k++] = v;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (has(&adj[i], j) != has(&base[keep[i]], keep[j])) die("witness is not the base minus D in kept order");

    printf("checker: check_thin.c (circulant base, deleted set, affine symmetry of the base)\n");
    printf("file: %s\nbase: %s (circulant on Z_%d, |S| = %d, %d multipliers)\n", argv[1], argv[5], nb, ns, nmult);
    printf("vertices: %d (base %d minus %d deleted)\n", n, nb, nd);

    /* 4. G side: B has no A, searched through vertex 0 (translations make B vertex-transitive) */
    n = nb;
    norbits = 1;
    root_of[0] = 0;
    for (int v = 0; v < nb; v++) orbit_of[v] = 0;
    int fa = contains_roots(base, ka, sa);
    printf("base contains %c%d: %s\n", ka, sa, fa ? "YES (cannot certify G this way)" : "no, so G has none");
    if (fa) { printf("result: ERROR\n"); return 2; }

    /* 5. complement side */
    int seen[MAXN] = {0}, nreps = 0;
    g = cbase;
    t_target = sb;
    for (int d = 1; d < nb; d++) {
        if (has(&base[0], d) || seen[d]) continue;
        for (int q = 0; q < nmult; q++) {
            seen[mod((long)mult[q] * d)] = 1;
            seen[mod(-(long)mult[q] * d)] = 1;
        }
        nreps++;
        long before = n_sets;
        witness[0] = 0;
        witness[1] = d;
        set_t cand;
        and_(&cand, &cbase[0], &cbase[d]);
        int ok = enum_sets(2, cand);
        printf("nonedge orbit of {0, %d}: %ld independent %d-sets of the base through it%s\n", d, n_sets - before, sb,
               ok ? ", every affine image meets D" : "");
        if (!ok) {
            bad_found = 1;
            break;
        }
    }
    int pos[MAXN];
    for (int i = 0; i < n - nd; i++) pos[keep[i]] = i;
    printf("G contains %c%d: no\n", ka, sa);
    printf("complement contains K%d: %s", sb, bad_found ? "YES on" : "no");
    if (bad_found)
        for (int i = 0; i < sb; i++) printf(" %d", pos[bad_set[i]]);
    printf("\n");
    printf("result: %s\n", bad_found ? "INVALID" : "VALID");
    if (!bad_found) printf("proves: R(%c%d, K%d) >= %d (%d nonedge orbits)\n", ka, sa, sb, nb - nd + 1, nreps);
    return bad_found;
}
