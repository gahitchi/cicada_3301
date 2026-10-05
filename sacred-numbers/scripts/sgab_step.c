// T153: sgab.c plus a stride (key index o + dir*STEP*t).
// T152 copy of assumption-audit/scripts/gab.c: scan reduced to a = 0 and modes 0/1 (IoC and the skip test are invariant to shift and negation).
// T112 = T92 rule-aware beam decoder (cipher-fingerprint/scripts/rab.c) with a language-free path score:
// path score = number of equal-rune pairs in the decoded prefix (sum over runes of count-so-far), i.e. the index of coincidence.
// Original header:
// T92 rule-aware beam decoder. Build: gcc -O3 -march=native -shared -fPIC -o libgab.so gab.c
// Key k_t = (P[o + dir*t] + a + ws*W[(t+ph) % L]) mod 29.  A key skip at rune i is allowed only where the rejected output would have
// equalled the previous rune: dec(c[i-1], k_t) == dec(c[i], k_{t+g}), g = 1 (adv) or 2 (adv2).
#include <stdint.h>
#include <string.h>
static float LT[29*29*29];
static int8_t CT[20000]; static int NCT;
static int8_t P[600000]; static int NP; static int STEP = 1;
void set_step(int s){ STEP = s; }
void set_lm(const float* lt){ memcpy(LT, lt, sizeof(LT)); }
void set_ct(const int8_t* c, int n){ memcpy(CT, c, n); NCT = n; }
void set_p(const int8_t* p, int n){ memcpy(P, p, n); NP = n; }
typedef struct { int o, dir, a, ws, ph, L, mode, gap; const int8_t* W; } Key;
static inline int key(const Key* K, int t){
  long idx = (long)K->o + (long)K->dir * (long)STEP * t; if (idx < 0 || idx >= NP) return -1;
  int v = P[idx] + K->a; if (K->ws) { int w = K->W[(t + K->ph) % K->L]; v += K->ws * w; }
  v %= 29; if (v < 0) v += 29; return v;
}
static inline int dec(int mode, int c, int k){ int p = mode==0 ? c-k : (mode==1 ? c+k : k-c); p %= 29; if (p<0) p+=29; return p; }
#define BW 32
// returns mean log-prob per scored trigram over n runes from start; writes best plaintext to out (if non-null). abandon: mean after 30 runes
static float decode(const Key* K, int start, int n, float abandon, int8_t* out, int* nskips){
  int T[BW], H1[BW], H2[BW], NS[BW]; float S[BW]; int np = 1;
  static uint16_t CN[BW][29], NCN[2*BW][29];
  static int8_t PL[BW][400], NPL[BW][400];
  int T2[2*BW], A1[2*BW], A2[2*BW], NS2[2*BW], par[2*BW], pv[2*BW]; float S2[2*BW];
  T[0]=0; H1[0]=-1; H2[0]=-1; S[0]=0; NS[0]=0; memset(CN[0], 0, sizeof(CN[0]));
  if (n > 400) n = 400;
  for (int j = 0; j < n; j++){
    int i = start + j; if (i >= NCT) { n = j; break; }
    int nn = 0;
    for (int b = 0; b < np; b++){
      int k0 = key(K, T[b]); if (k0 < 0) continue;
      int p = dec(K->mode, CT[i], k0);
      float s = S[b] + CN[b][p];
      T2[nn]=T[b]+1; A1[nn]=p; A2[nn]=H1[b]; S2[nn]=s; NS2[nn]=NS[b]; par[nn]=b; pv[nn]=p; nn++;
      if (i > 0){
        int kg = key(K, T[b] + K->gap); if (kg >= 0){
          int pr = dec(K->mode, CT[i-1], k0), pg = dec(K->mode, CT[i], kg);
          if (pr == pg){
            float s2 = S[b] + CN[b][pg];
            T2[nn]=T[b]+K->gap+1; A1[nn]=pg; A2[nn]=H1[b]; S2[nn]=s2; NS2[nn]=NS[b]+1; par[nn]=b; pv[nn]=pg; nn++;
          }
        }
      }
    }
    if (nn == 0) { if (j >= 76) { n = j; break; } return -9.f; }   // stream ran out: keep the decoded prefix
    // keep top BW
    int keep = nn < BW ? nn : BW;
    for (int x = 0; x < keep; x++){ int m = x; for (int y = x+1; y < nn; y++) if (S2[y] > S2[m]) m = y;
      if (m != x){ int ti; float tf;
        ti=T2[x];T2[x]=T2[m];T2[m]=ti; ti=A1[x];A1[x]=A1[m];A1[m]=ti; ti=A2[x];A2[x]=A2[m];A2[m]=ti; tf=S2[x];S2[x]=S2[m];S2[m]=tf;
        ti=NS2[x];NS2[x]=NS2[m];NS2[m]=ti; ti=par[x];par[x]=par[m];par[m]=ti; ti=pv[x];pv[x]=pv[m];pv[m]=ti; } }
    if (out) { for (int x = 0; x < keep; x++){ memcpy(NPL[x], PL[par[x]], j); NPL[x][j] = pv[x]; } memcpy(PL, NPL, sizeof(PL)); }
    for (int x = 0; x < keep; x++){ memcpy(NCN[x], CN[par[x]], sizeof(CN[0])); NCN[x][pv[x]]++; }
    for (int x = 0; x < keep; x++) memcpy(CN[x], NCN[x], sizeof(CN[0]));
    np = keep;
    for (int x = 0; x < np; x++){ T[x]=T2[x]; H1[x]=A1[x]; H2[x]=A2[x]; S[x]=S2[x]; NS[x]=NS2[x]; }
    if (j == 74 && S[0] * 2.f * 29.f / (75.f * 74.f) < abandon) return -9.f;
  }
  if (out) memcpy(out, PL[0], n);
  if (nskips) *nskips = NS[0];
  return n > 2 ? S[0] * 2.f * 29.f / ((float)n * (n - 1)) : -9.f;
}
float decode1(int start, int n, int o, int dir, int a, int ws, int ph, int L, const int8_t* W, int mode, int gap, int8_t* out, int* nsk){
  Key K = {o, dir, a, ws, ph, L, mode, gap, W}; return decode(&K, start, n, -1e9f, out, nsk);
}
// scan every (o in [olo,ohi), dir, mode, a, gap, and if ws!=0 every ws sign and phase) at one start; write hits with score > thr
// hit record: score, o, dir, a, ws, ph, mode, gap  (8 floats)
int scan(int start, int n, int olo, int ohi, int useW, int L, const int8_t* W, float abandon, float thr, float* hits, int cap, float* best){
  int nh = 0; *best = -9.f;
  int wsl[2] = {1, -1}; int nws = useW ? 2 : 1; int nph = useW ? L : 1;
  for (int o = olo; o < ohi; o++) for (int dir = -1; dir <= 1; dir += 2) for (int mode = 0; mode < 2; mode++)
  for (int a = 0; a < 1; a++) for (int gap = 1; gap <= 2; gap++) for (int w = 0; w < nws; w++) for (int ph = 0; ph < nph; ph++){
    Key K = {o, dir, a, useW ? wsl[w] : 0, ph, L, mode, gap, W};
    float s = decode(&K, start, n, abandon, 0, 0);
    if (s > *best) *best = s;
    if (s > thr && nh < cap){ float* h = hits + 8*nh; h[0]=s; h[1]=o; h[2]=dir; h[3]=a; h[4]=K.ws; h[5]=ph; h[6]=mode; h[7]=gap; nh++; }
  }
  return nh;
}
