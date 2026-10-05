/* T210 local alignment (Smith-Waterman, linear gaps) of a rune stream against itself or its reverse.
   cell (i,j): pair a[i] with b[j]; x = (b[j] - a[i]) mod 29 (op 0) or (b[j] + a[i]) mod 29 (op 1); score T[x].
   valid(i,j): rev=0 -> j > i + minsep; rev=1 -> original index n-1-j > i + minsep. Invalid cells are 0.
   out: best score, end i, end j, start i, start j. */
#include <stdlib.h>
#include <string.h>
void sw(const int *a, const int *b, int n, int op, int rev, const double *T, double g, int minsep, double *out) {
  double *Hp = calloc(n + 1, sizeof(double)), *Hc = calloc(n + 1, sizeof(double));
  int *Ip = calloc(n + 1, sizeof(int)), *Ic = calloc(n + 1, sizeof(int));
  int *Jp = calloc(n + 1, sizeof(int)), *Jc = calloc(n + 1, sizeof(int));
  double best = 0; int bi = -1, bj = -1, si = -1, sj = -1;
  for (int i = 1; i <= n; i++) {
    int ai = a[i - 1];
    Hc[0] = 0;
    for (int j = 1; j <= n; j++) {
      int jo = rev ? (n - j) : (j - 1);
      if (jo <= (i - 1) + minsep) { Hc[j] = 0; continue; }
      int x = op ? (b[j - 1] + ai) % 29 : (b[j - 1] - ai + 29) % 29;
      double h = 0; int s1 = i - 1, s2 = j - 1;
      double d = Hp[j - 1] + T[x];
      if (d > h) { h = d; if (Hp[j - 1] > 0) { s1 = Ip[j - 1]; s2 = Jp[j - 1]; } else { s1 = i - 1; s2 = j - 1; } }
      double u = Hp[j] + g;
      if (u > h) { h = u; s1 = Ip[j]; s2 = Jp[j]; }
      double l = Hc[j - 1] + g;
      if (l > h) { h = l; s1 = Ic[j - 1]; s2 = Jc[j - 1]; }
      Hc[j] = h; Ic[j] = s1; Jc[j] = s2;
      if (h > best) { best = h; bi = i - 1; bj = j - 1; si = s1; sj = s2; }
    }
    double *t = Hp; Hp = Hc; Hc = t; int *ti = Ip; Ip = Ic; Ic = ti; int *tj = Jp; Jp = Jc; Jc = tj;
  }
  out[0] = best; out[1] = bi; out[2] = bj; out[3] = si; out[4] = sj;
  free(Hp); free(Hc); free(Ip); free(Ic); free(Jp); free(Jc);
}
