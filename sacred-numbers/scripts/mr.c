// T151 drift-aware MIRRORED key detector: anti-diagonal twin of T111's kr.c. Build: gcc -O3 -shared -fPIC -o libmr.so mr.c -lm
// States: OFF, or ON at pair sum S (i + i' = S, i' - i >= Dmin): rune i shares its key value with rune i' read from the other end.
// Emission ratio E[(c_i -/+ c_i') mod 29] (form 0 difference, form 1 sum); OFF ratio 1. ON sum moves +-1 (eps1) / +-2 (eps2), leaves with delta,
// OFF enters any sum with rho/NS. Pairs outside the stream (i' >= n or i' - i < Dmin) emit 1.
#include <math.h>
#include <stdlib.h>
#include <string.h>
double mlr(const signed char* c, int n, int Dmin, const double* E, int form, double eps1, double eps2, double delta, double rho, double* occ){
  int Smin = Dmin, Smax = 2 * n - 2 - Dmin, NS = Smax - Smin + 1;
  double *f = calloc(NS + 4, sizeof(double)), *g = calloc(NS + 4, sizeof(double));
  double *F = f + 2, *G = g + 2;
  double off = 1.0, logs = 0.0, stay = 1 - delta - 2 * eps1 - 2 * eps2, ent = rho / NS;
  if (occ) memset(occ, 0, NS * sizeof(double));
  for (int i = 0; i < n; i++){
    double on = 0;
    for (int k = 0; k < NS; k++) on += F[k];
    double noff = off * (1 - rho) + on * delta, e_off = off * ent, tot = noff;
    for (int k = 0; k < NS; k++){
      double v = stay * F[k] + eps1 * (F[k - 1] + F[k + 1]) + eps2 * (F[k - 2] + F[k + 2]) + e_off;
      int j = Smin + k - i;
      double e = 1.0;
      if (j < n && j - i >= Dmin){ int x = form ? (c[i] + c[j]) : (c[i] - c[j]); e = E[((x % 29) + 29) % 29]; }
      G[k] = v * e; tot += G[k];
    }
    for (int k = 0; k < NS; k++){ G[k] /= tot; if (occ) occ[k] += G[k]; }
    off = noff / tot; logs += log(tot);
    double* t = F; F = G; G = t;
  }
  free(f); free(g);
  return logs;
}

// Amendment 2: known-centre version for a unit whose key restarts and reads the same from both ends.
// States: ON at pair sum S in [Slo, Shi] (start uniform over the window), plus OFF (entered with delta, never left).
double mlr2(const signed char* c, int n, int Dmin, int Slo, int Shi, const double* E, int form, double eps1, double eps2, double delta){
  int NS = Shi - Slo + 1;
  double *f = calloc(NS + 4, sizeof(double)), *g = calloc(NS + 4, sizeof(double));
  double *F = f + 2, *G = g + 2, off = 0.0, logs = 0.0, stay = 1 - delta - 2 * eps1 - 2 * eps2;
  for (int k = 0; k < NS; k++) F[k] = 1.0 / NS;
  for (int i = 0; i < n; i++){
    double on = 0; for (int k = 0; k < NS; k++) on += F[k];
    double noff = off + on * delta, tot = noff;
    for (int k = 0; k < NS; k++){
      double v = stay * F[k] + eps1 * (F[k - 1] + F[k + 1]) + eps2 * (F[k - 2] + F[k + 2]);
      int j = Slo + k - i; double e = 1.0;
      if (j < n && j >= 0 && j - i >= Dmin){ int x = form ? (c[i] + c[j]) : (c[i] - c[j]); e = E[((x % 29) + 29) % 29]; }
      G[k] = v * e; tot += G[k];
    }
    for (int k = 0; k < NS; k++) G[k] /= tot;
    off = noff / tot; logs += log(tot);
    double* t = F; F = G; G = t;
  }
  free(f); free(g); return logs;
}
