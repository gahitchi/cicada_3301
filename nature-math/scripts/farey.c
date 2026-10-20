// NM2: exhaustive search over permutations sigma = order of frac(i*alpha), one alpha per Farey interval of order N-1.
// Both directions: D2 seq[r] = L[sigma[r]];  D1 seq[i] = L[rank[i]] with rank[sigma[r]] = r.
// Score = sum of M[seq[k]*K + seq[k+1]].
#include <stdlib.h>
#include <math.h>
#define K 13
static void order(int N, double a, double *x, int *cnt, int *sig) {
    for (int b = 0; b <= N; b++) cnt[b] = 0;
    for (int i = 0; i < N; i++) { double v = (double)i * a; v -= floor(v); x[i] = v; int b = (int)(v * N); if (b >= N) b = N - 1; cnt[b + 1]++; }
    for (int b = 0; b < N; b++) cnt[b + 1] += cnt[b];
    int *pos = cnt; // reuse as running position: need a copy of starts
    for (int i = 0; i < N; i++) { int b = (int)(x[i] * N); if (b >= N) b = N - 1; sig[pos[b]++] = i; }
    // after placement pos[b] = start of bucket b+1; buckets are small: insertion sort whole array (nearly sorted)
    for (int r = 1; r < N; r++) { int s = sig[r]; double v = x[s]; int q = r - 1; while (q >= 0 && x[sig[q]] > v) { sig[q + 1] = sig[q]; q--; } sig[q + 1] = s; }
}
static double score_seq_sig(int N, const int *L, const int *sig, const double *M) {
    double s = 0; for (int r = 0; r + 1 < N; r++) s += M[L[sig[r]] * K + L[sig[r + 1]]]; return s;
}
// returns number of alphas; writes best score/alpha/dir; if all != NULL writes 2 floats per alpha (D2, D1) up to cap
long farey_search(int N, const int *L, const double *M, double *best, double *best_alpha, int *best_dir, float *all, long cap, double *alphas) {
    double *x = malloc(sizeof(double) * N); int *cnt = malloc(sizeof(int) * (N + 2)); int *sig = malloc(sizeof(int) * N); int *rank = malloc(sizeof(int) * N);
    long n = N - 1, a = 0, b = 1, c = 1, d = n, cntA = 0; *best = -1e300;
    while (1) {
        double al = 0.5 * ((double)a / b + (double)c / d);
        order(N, al, x, cnt, sig);
        double s2 = score_seq_sig(N, L, sig, M);
        for (int r = 0; r < N; r++) rank[sig[r]] = r;
        double s1 = score_seq_sig(N, L, rank, M);
        if (s2 > *best) { *best = s2; *best_alpha = al; *best_dir = 2; }
        if (s1 > *best) { *best = s1; *best_alpha = al; *best_dir = 1; }
        if (all && cntA < cap) { all[2 * cntA] = (float)s2; all[2 * cntA + 1] = (float)s1; alphas[cntA] = al; }
        cntA++;
        if (c == 1 && d == 1) break;
        long k = (n + b) / d, e = k * c - a, f = k * d - b; a = c; b = d; c = e; d = f;
    }
    free(x); free(cnt); free(sig); free(rank); return cntA;
}
void perm_of(int N, double a, int *sig) { double *x = malloc(sizeof(double) * N); int *cnt = malloc(sizeof(int) * (N + 2)); order(N, a, x, cnt, sig); free(x); free(cnt); }
