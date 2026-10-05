/* T205 kernel: local alignment of LP2 against a decimal-digit key program.
   Program: key = digits read at position s (rule-dependent, gives value K[s] mod 29 and next position A[s]); output y = enc(p, K+b).
   If y repeats the previous output a coin digit is read (1 digit): discard -> read the next key at A[s]+1; keep -> doublet stands.
   DP state = digit position e where the next rune's reading starts. For rune i, from start s (base = max(0, H[i-1][s]), local):
     c_i != c_{i-1}: normal  e = A[s],      score R[x(K[s])]
                     discard (needs K[s]-K[s2] == c_{i-1}-c_i), s2 = A[s]+1: e = A[s2], score R[x(K[s2])] + lskip
     c_i == c_{i-1}: escape  e = A[s]+1,    score R[x(K[s])] + lesc
   All 29 shifts b in lanes (b cancels in the collision test). beau: x = K - c, else x = c - K (varb: pass -K).
   out per lane: best, end rune, end digit position. */
#include <stdlib.h>
#include <string.h>
#define L 32
void swb(int cr, const float *R, const int *c, const int *K, const int *A, int n, int N, int beau, float lskip, float lesc, float *obest, int *oi, int *oj) {
  size_t sz = (size_t)(N + 8) * L * sizeof(float);
  float *Hp = aligned_alloc(64, sz), *Hc = aligned_alloc(64, sz); memset(Hp, 0, sz); memset(Hc, 0, sz);
  float bv[L]; int bi[L], bj[L]; for (int b = 0; b < L; b++) { bv[b] = 0; bi[b] = -1; bj[b] = -1; }
  for (int i = 0; i < n; i++) {
    memset(Hc, 0, sz);
    int ci = c[i], dbl = i > 0 && c[i] == c[i - 1], need = i > 0 ? ((c[i - 1] - c[i]) % 29 + 29) % 29 : -1;
    for (int s = 0; s < N; s++) {
      if (A[s] < 0) continue;
      const float *hp = Hp + (size_t)s * L; float base[L];
      for (int b = 0; b < L; b++) base[b] = hp[b] > 0 ? hp[b] : 0;
      int x = beau ? (K[s] - ci + 29) % 29 : (ci - K[s] + 29) % 29; const float *r = R + x * L;
      if (!dbl) {
        int e = A[s]; if (e <= N) { float *h = Hc + (size_t)e * L; for (int b = 0; b < L; b++) { float v = base[b] + r[b]; h[b] = v > h[b] ? v : h[b]; } }
        int s2 = A[s] + cr;
        if (i > 0 && s2 < N && A[s2] >= 0 && ((K[s] - K[s2] + 29) % 29) == need) {
          int x2 = beau ? (K[s2] - ci + 29) % 29 : (ci - K[s2] + 29) % 29; const float *r2 = R + x2 * L;
          float *h = Hc + (size_t)A[s2] * L; for (int b = 0; b < L; b++) { float v = base[b] + r2[b] + lskip; h[b] = v > h[b] ? v : h[b]; }
        }
      } else {
        int e = A[s] + cr; if (e <= N) { float *h = Hc + (size_t)e * L; for (int b = 0; b < L; b++) { float v = base[b] + r[b] + lesc; h[b] = v > h[b] ? v : h[b]; } }
      }
    }
    for (int e = 0; e <= N; e++) { const float *h = Hc + (size_t)e * L;
      for (int b = 0; b < L; b++) { int u = h[b] > bv[b]; bv[b] = u ? h[b] : bv[b]; bi[b] = u ? i : bi[b]; bj[b] = u ? e : bj[b]; } }
    float *t = Hp; Hp = Hc; Hc = t;
  }
  for (int b = 0; b < L; b++) { obest[b] = bv[b]; oi[b] = bi[b]; oj[b] = bj[b]; }
  free(Hp); free(Hc);
}
