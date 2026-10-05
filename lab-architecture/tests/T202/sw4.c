/* T202 kernel: local alignment like T211's sw2, but scoring all 29 additive shifts b at once (vector of 32 lanes per cell).
   Key value at term j is k_j = (a*T_j + b) mod 29. K[j] = a*T_j mod 29 (b-free). Cell (i,j), lane b: rune i decrypted with K[j]+b.
   x = (c_i - K[j]) mod 29 for vig (varb = vig with -a,-b), x = (K[j] - c_i) mod 29 for beau; R[x*32 + b] = unigram score with b folded in.
   Skip move (i-1,j-2): allowed when K[j]-K[j-1] == c_i - c_{i-1} (b cancels; same test for vig and beau). Escape adds esc[i].
   out per lane: best score, end i, end j. */
#include <stdlib.h>
#include <string.h>
#define L 32
void sw4(const float *R, const int *c, const float *esc, const int *K, int n, int N, int beau, float lskip, float *obest, int *oi, int *oj) {
  float *Hp = aligned_alloc(64, (size_t)N * L * sizeof(float)), *Hc = aligned_alloc(64, (size_t)N * L * sizeof(float));
  memset(Hp, 0, (size_t)N * L * sizeof(float)); memset(Hc, 0, (size_t)N * L * sizeof(float));
  float bv[L]; int bi[L], bj[L];
  for (int b = 0; b < L; b++) { bv[b] = 0; bi[b] = -1; bj[b] = -1; }
  for (int i = 0; i < n; i++) {
    float e = esc[i]; int nd = i > 0 ? ((c[i] - c[i - 1]) % 29 + 29) % 29 : -1; int ci = c[i];
    for (int j = 0; j < N; j++) {
      int x = beau ? (K[j] - ci + 29) % 29 : (ci - K[j] + 29) % 29;
      const float *r = R + x * L; float *h = Hc + (size_t)j * L;
      if (i > 0 && j > 0) {
        const float *d = Hp + (size_t)(j - 1) * L;
        if (j > 1 && ((K[j] - K[j - 1] + 29) % 29) == nd) {
          const float *s = Hp + (size_t)(j - 2) * L;
          for (int b = 0; b < L; b++) { float v = r[b] + e, a1 = d[b] + v, a2 = s[b] + v + lskip; float m = a1 > a2 ? a1 : a2; h[b] = m > 0 ? m : 0; }
        } else {
          for (int b = 0; b < L; b++) { float a1 = d[b] + r[b] + e; h[b] = a1 > 0 ? a1 : 0; }
        }
      } else {
        for (int b = 0; b < L; b++) { float a1 = r[b] + e; h[b] = a1 > 0 ? a1 : 0; }
      }
      for (int b = 0; b < L; b++) { int u = h[b] > bv[b]; bv[b] = u ? h[b] : bv[b]; bi[b] = u ? i : bi[b]; bj[b] = u ? j : bj[b]; }
    }
    float *t = Hp; Hp = Hc; Hc = t;
  }
  for (int b = 0; b < L; b++) { obest[b] = bv[b]; oi[b] = bi[b]; oj[b] = bj[b]; }
  free(Hp); free(Hc);
}
