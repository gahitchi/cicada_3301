/* digit -> key tables for T205/T206 rules (base 10 or 16): K[s] = first accepted w-digit value at/after s (step w) mod 29, A[s] = next position */
void ktab(const int *d, int N, int w, int base, int lim, int *K, int *A) {
  for (int s = N - 1; s >= 0; s--) {
    if (s + w > N) { K[s] = 0; A[s] = -1; continue; }
    int v = 0; for (int t = 0; t < w; t++) v = v * base + d[s + t];
    if (v < lim) { K[s] = v % 29; A[s] = s + w; }
    else if (s + w < N && A[s + w] >= 0) { K[s] = K[s + w]; A[s] = A[s + w]; }
    else { K[s] = 0; A[s] = -1; }
  }
}
