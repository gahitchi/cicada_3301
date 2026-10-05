/* T211: local alignment of ciphertext c[0..n) against a known key stream K[0..N) under the LP2 skip rule.
   Cell (i,j): rune i decrypted with key K[j]. tab[i*29 + k] = score of rune i decrypted with key value k (sign and shift folded in).
   Moves: (i-1,j-1) normal; (i-1,j-2) one discarded key, allowed only if that key would have repeated c[i-1]:
   dK[j] == need[i] where dK[j] = K[j]-K[j-1] mod 29 and need[i] = +/-(c[i]-c[i-1]) (sign-dependent, shift-free).
   Escape (c[i]==c[i-1]) adds lesc; a skip adds lskip. Local: max(0, .). out: best, end i, end j, start i, start j. */
#include <stdlib.h>
void sw2(const double *tab, const int *need, const double *esc, const int *K, const int *dK, int n, int N, double lskip, double *out) {
  double *Hp = calloc(N, sizeof(double)), *Hc = calloc(N, sizeof(double));
  int *Ip = calloc(N, sizeof(int)), *Ic = calloc(N, sizeof(int)), *Jp = calloc(N, sizeof(int)), *Jc = calloc(N, sizeof(int));
  double best = 0; int bi = -1, bj = -1, si = -1, sj = -1;
  for (int i = 0; i < n; i++) {
    const double *t = tab + (long)i * 29; double e = esc[i]; int nd = need[i];
    for (int j = 0; j < N; j++) {
      double v = t[K[j]] + e;
      double h = 0; int s1 = i, s2 = j;
      if (i > 0 && j > 0) {
        double d = Hp[j - 1] + v;
        if (d > h) { h = d; if (Hp[j - 1] > 0) { s1 = Ip[j - 1]; s2 = Jp[j - 1]; } }
        if (j > 1 && dK[j] == nd) {
          double s = Hp[j - 2] + v + lskip;
          if (s > h) { h = s; if (Hp[j - 2] > 0) { s1 = Ip[j - 2]; s2 = Jp[j - 2]; } else { s1 = i; s2 = j; } }
        }
      } else if (v > 0) h = v;
      Hc[j] = h; Ic[j] = s1; Jc[j] = s2;
      if (h > best) { best = h; bi = i; bj = j; si = s1; sj = s2; }
    }
    double *tt = Hp; Hp = Hc; Hc = tt; int *ti = Ip; Ip = Ic; Ic = ti; int *tj = Jp; Jp = Jc; Jc = tj;
  }
  out[0] = best; out[1] = bi; out[2] = bj; out[3] = si; out[4] = sj;
  free(Hp); free(Hc); free(Ip); free(Ic); free(Jp); free(Jc);
}
