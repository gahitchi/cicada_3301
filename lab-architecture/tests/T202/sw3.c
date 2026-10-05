/* T202: shift-free local alignment of ciphertext against a key stream, scored on plaintext DIFFERENCES.
   With k_j = a*t_j + b (mod 29), p_i - p_{i-1} = (c_i - c_{i-1}) - (k_j - k_{j'}) does not depend on b, so one pass covers all 29 shifts.
   Cell (i,j): rune i decrypted with key j. Moves: from (i-1,j-1); or from (i-1,j-2) when key j-1 was discarded by the skip rule
   (allowed only if k_j - k_{j-1} == c_i - c_{i-1}, i.e. key j-1 would have repeated c[i-1]; vig convention c = p + k.
   beau is vig on -p (pass the reflected score table); varb is vig with a -> -a). score sd[(dc_i - dk) mod 29] (+lskip on a skip, +esc[i] on a kept doublet). Local: max(0,.).
   out: best, end i, end j, start i, start j. */
#include <stdlib.h>
void sw3(const double *sd, const int *dc, const double *esc, const int *K, int n, int N, double lskip, double *out) {
  double *H2 = calloc(N, sizeof(double)), *H1 = calloc(N, sizeof(double)), *H0 = calloc(N, sizeof(double));
  int *I1 = calloc(N, sizeof(int)), *I0 = calloc(N, sizeof(int)), *J1 = calloc(N, sizeof(int)), *J0 = calloc(N, sizeof(int));
  double best = 0; int bi = -1, bj = -1, si = -1, sj = -1;
  (void)H2;
  for (int i = 0; i < n; i++) {
    double e = esc[i]; int d = dc[i];
    for (int j = 0; j < N; j++) {
      double h = 0; int s1 = i, s2 = j;
      if (i > 0 && j > 0) {
        int dk = K[j] - K[j - 1]; if (dk < 0) dk += 29;
        int x = d - dk; if (x < 0) x += 29;
        double v = H1[j - 1] + sd[x] + e;
        if (v > h) { h = v; if (H1[j - 1] > 0) { s1 = I1[j - 1]; s2 = J1[j - 1]; } }
        if (j > 1) {
          int dk1 = K[j] - K[j - 1]; if (dk1 < 0) dk1 += 29;
          if (dk1 == d) {                      /* key j-1 would have repeated c[i-1] given the plaintext c_i - k_j: discarded */
            int dk2 = K[j] - K[j - 2]; if (dk2 < 0) dk2 += 29;
            int y = d - dk2; if (y < 0) y += 29;
            double s = H1[j - 2] + sd[y] + e + lskip;
            if (s > h) { h = s; if (H1[j - 2] > 0) { s1 = I1[j - 2]; s2 = J1[j - 2]; } else { s1 = i; s2 = j; } }
          }
        }
      }
      H0[j] = h; I0[j] = s1; J0[j] = s2;
      if (h > best) { best = h; bi = i; bj = j; si = s1; sj = s2; }
    }
    double *t = H1; H1 = H0; H0 = t; int *ti = I1; I1 = I0; I0 = ti; int *tj = J1; J1 = J0; J0 = tj;
  }
  out[0] = best; out[1] = bi; out[2] = bj; out[3] = si; out[4] = sj;
  free(H2); free(H1); free(H0); free(I1); free(I0); free(J1); free(J0);
}
