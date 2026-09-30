// T111 drift-aware key-reuse detector (HMM forward over lags). Build: gcc -O3 -march=native -shared -fPIC -o libkr.so kr.c -lm
// States: OFF, or ON at lag L (Lmin..Lmax): position i is enciphered with the same key value as position i+L.
// Emission likelihood ratio vs no reuse: E[(c_i - c_(i+L)) mod 29] (key cancels, so this is the plaintext difference); OFF ratio 1.
// Equality-only (language-free): E[0] = kappa*29, E[d>0] = (1-kappa)*29/28. Language model: E[d] = 29 * sum_x f(x) f(x-d).
// ON lag moves +-1 (eps1 each) or +-2 (eps2 each) per position (redraw skips at either end), leaves with delta; OFF enters any lag with rho/NL.
// Returns log LR of the whole ciphertext; occ[L-Lmin] accumulates the normalised ON mass per lag (for locating a hit).
#include <math.h>
#include <stdlib.h>
#include <string.h>
double klr(const signed char* c, int n, int Lmin, int Lmax, const double* E, double eps1, double eps2, double delta, double rho, double* occ){
  int NL = Lmax - Lmin + 1;
  double *f = calloc(NL + 4, sizeof(double)), *g = calloc(NL + 4, sizeof(double));
  double *F = f + 2, *G = g + 2;       // padding for L-2..L+2
  double off = 1.0, logs = 0.0, stay = 1 - delta - 2 * eps1 - 2 * eps2, ent = rho / NL;
  if (occ) memset(occ, 0, NL * sizeof(double));
  for (int i = 0; i < n; i++){
    double on = 0;
    for (int k = 0; k < NL; k++) on += F[k];
    double noff = off * (1 - rho) + on * delta;
    double e_off = off * ent;
    for (int k = 0; k < NL; k++){
      double v = stay * F[k] + eps1 * (F[k - 1] + F[k + 1]) + eps2 * (F[k - 2] + F[k + 2]) + e_off;
      int j = i + Lmin + k;
      double e = (j < n) ? E[((c[i] - c[j]) % 29 + 29) % 29] : 1.0;
      G[k] = v * e;
    }
    double tot = noff;
    for (int k = 0; k < NL; k++) tot += G[k];
    for (int k = 0; k < NL; k++){ G[k] /= tot; if (occ) occ[k] += G[k]; }
    off = noff / tot; logs += log(tot);
    double* t = F; F = G; G = t;
  }
  free(f); free(g);
  return logs;
}
