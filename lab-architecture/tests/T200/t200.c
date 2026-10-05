// T200: Python 3 MT, every 32-bit integer seed, coin drawn on every loop test (cm3: key call, coin call, repeat while
// collision and coin < q). Exact decode (the generator fixes every key and coin), small beam for the rare discard branch.
// Build: gcc -O3 -march=native -shared -fPIC -o libt200.so t200.c -lm
#include <stdint.h>
#include <string.h>
#include <math.h>
static float L3[29*29*29], L2[29*29], L1[29];
static int8_t CT[20000]; static int NCT = 0;
void set_lm(const float* l3, const float* l2, const float* l1){ memcpy(L3,l3,sizeof(L3)); memcpy(L2,l2,sizeof(L2)); memcpy(L1,l1,sizeof(L1)); }
void set_ct(const int8_t* c, int n){ memcpy(CT,c,n); NCT=n; }
// ---------- MT19937, CPython seeding for one 32-bit word ----------
static uint32_t MT0[624]; static int mt0_ready=0;
static void mt0_init(void){ MT0[0]=19650218u; for(int i=1;i<624;i++) MT0[i]=1812433253u*(MT0[i-1]^(MT0[i-1]>>30))+i; mt0_ready=1; }
static void mt_by_array1(uint32_t s, uint32_t* mt){
  if(!mt0_ready) mt0_init();
  memcpy(mt,MT0,sizeof(MT0)); int i=1;
  for(int k=0;k<624;k++){ mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1664525u))+s; i++; if(i>=624){mt[0]=mt[623]; i=1;} }
  for(int k=0;k<623;k++){ mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1566083941u))-(uint32_t)i; i++; if(i>=624){mt[0]=mt[623]; i=1;} }
  mt[0]=0x80000000u;
}
static inline uint32_t temper(uint32_t y){ y^=y>>11; y^=(y<<7)&0x9d2c5680u; y^=(y<<15)&0xefc60000u; y^=y>>18; return y; }
static void twist_part(uint32_t* mt, int nw){ // valid for nw <= 227 (uses untwisted mt[i+397])
  for(int i=0;i<nw;i++){ uint32_t y=(mt[i]&0x80000000u)|(mt[(i+1)%624]&0x7fffffffu); mt[i]=mt[(i+397)%624]^(y>>1)^((y&1u)?0x9908b0dfu:0u); }
}
static void twist_full(uint32_t* mt){
  for(int i=0;i<624;i++){ uint32_t y=(mt[i]&0x80000000u)|(mt[(i+1)%624]&0x7fffffffu); mt[i]=mt[(i+397)%624]^(y>>1)^((y&1u)?0x9908b0dfu:0u); }
}
// words W[0..n) of random.seed(s)
static int gen_words(uint32_t s, uint32_t* W, int n){
  uint32_t mt[624]; mt_by_array1(s,mt);
  if(n<=227){ twist_part(mt,n); for(int i=0;i<n;i++) W[i]=temper(mt[i]); return n; }
  int got=0; while(got<n){ twist_full(mt); for(int i=0;i<624&&got<n;i++) W[got++]=temper(mt[i]); } return n;
}
void words(uint32_t s, uint32_t* W, int n){ gen_words(s,W,n); }
// ---------- calls: map 0 randrange/randint/choice (getrandbits(5), reject >= 29), map 1 int(random()*29) ----------
static int NW;
static inline int keycall(int map, const uint32_t* W, int pos, int* k){
  if(map==0){ while(pos<NW){ uint32_t v=W[pos++]>>27; if(v<29){*k=(int)v; return pos;} } return -1; }
  if(pos+2>NW) return -1;
  double r=((double)(W[pos]>>5)*67108864.0+(double)(W[pos+1]>>6))*(1.0/9007199254740992.0); *k=(int)floor(r*29.0); return pos+2;
}
static inline int coincall(const uint32_t* W, int pos, double* u){
  if(pos+2>NW) return -1;
  *u=((double)(W[pos]>>5)*67108864.0+(double)(W[pos+1]>>6))*(1.0/9007199254740992.0); return pos+2;
}
static inline int dec(int mode,int c,int k){ int p= mode==0 ? c-k : (mode==1 ? c+k : k-c); p%=29; if(p<0)p+=29; return p; }
static inline int enc(int mode,int p,int k){ int c= mode==0 ? p+k : (mode==1 ? p-k : k-p); c%=29; if(c<0)c+=29; return c; }
static inline float tri(int p2,int p1,int p){ return p2>=0 ? L3[p2*841+p1*29+p] : (p1>=0 ? L2[p1*29+p] : L1[p]); }
#define BEAM 8
typedef struct { int pos, p1, p2; float s; } path;
// decode n runes of CT from `start` (prev = CT[start-1] or none). Returns mean log-prob; -99 if abandoned/dead.
float decode(int map, int mode, double q, const uint32_t* W, int nw, int start, int n, int t_ab, float thr_ab, int8_t* plain){
  NW=nw; path P[BEAM], Q[BEAM*3]; int np=1; P[0].pos=0; P[0].p1=-1; P[0].p2=-1; P[0].s=0;
  int8_t hist[BEAM][400]; int8_t nh[BEAM*3][400]; int keep_plain = plain!=0 && n<=400;
  for(int t=0;t<n;t++){
    int c=CT[start+t]; int prev = (start+t>0 && t>0) ? CT[start+t-1] : -1;   // a fresh program at `start` has no previous output
    int nq=0;
    for(int a=0;a<np;a++){
      int pos=P[a].pos; int chain[3]; int nch=0;
      for(int d=0; d<3; d++){
        int k; int p1pos=keycall(map,W,pos,&k); if(p1pos<0) break;
        double u; int p2pos=coincall(W,p1pos,&u); if(p2pos<0) break;
        int p=dec(mode,c,k); int ok=1;
        for(int j=0;j<nch;j++) if(enc(mode,p,chain[j])!=prev) ok=0;      // every discarded key must have collided with this plaintext
        if(ok){ int acc = (c==prev) ? (u>=q) : 1;                          // output repeats prev: only if the coin said keep
          if(acc && nq<BEAM*3){ Q[nq].pos=p2pos; Q[nq].p1=p; Q[nq].p2=P[a].p1; Q[nq].s=P[a].s+tri(P[a].p2,P[a].p1,p);
            if(keep_plain){ memcpy(nh[nq],hist[a],t); nh[nq][t]=(int8_t)p; } nq++; } }
        if(!(u<q) || prev<0) break;                                          // a discard needs coin < q and a previous output
        chain[nch++]=k; pos=p2pos;
      }
    }
    if(nq==0) return -99.f;
    // keep best BEAM (selection)
    for(int i=0;i<nq && i<BEAM;i++){ int b=i; for(int j=i+1;j<nq;j++) if(Q[j].s>Q[b].s) b=j; path tmp=Q[i]; Q[i]=Q[b]; Q[b]=tmp;
      if(keep_plain && b!=i){ int8_t th[400]; memcpy(th,nh[i],t+1); memcpy(nh[i],nh[b],t+1); memcpy(nh[b],th,t+1);} }
    np = nq<BEAM?nq:BEAM; for(int i=0;i<np;i++){ P[i]=Q[i]; if(keep_plain) memcpy(hist[i],nh[i],t+1); }
    if(t+1==t_ab && P[0].s/(t+1)<thr_ab) return -99.f;
  }
  if(keep_plain) memcpy(plain,hist[0],n);
  return P[0].s/n;
}
// sweep seeds [lo,hi) at stream start 0: stage 1 = 40 runes with abandon at t_ab; hits >= thr40 are returned
// hits: [score40, seed(bits), map, mode]
int sweep(uint32_t lo, uint32_t hi, double q, int t_ab, float thr_ab, float thr40, float* hits, int cap, float* best, long* n_alive){
  uint32_t W[200]; int nh=0; long alive=0;
  for(uint64_t s=lo; s<hi; s++){
    gen_words((uint32_t)s,W,200);
    for(int map=0;map<2;map++) for(int mode=0;mode<3;mode++){
      float sc=decode(map,mode,q,W,200,0,40,t_ab,thr_ab,0);
      if(sc>-90) alive++;
      if(sc>*best) *best=sc;
      if(sc>=thr40 && nh<cap){ float* h=hits+4*nh; h[0]=sc; uint32_t ss=(uint32_t)s; memcpy(&h[1],&ss,4); h[2]=map; h[3]=mode; nh++; }
    }
  }
  *n_alive=alive; return nh;
}
// encrypt plaintext pl with seed s (cm3), for controls
int encrypt(uint32_t s, int map, int mode, double q, const int8_t* pl, int n, int8_t* out){
  static uint32_t W[20000]; int nw=(n*8+200<20000)?n*8+200:20000; gen_words(s,W,nw); NW=nw;
  int pos=0, prev=-1;
  for(int t=0;t<n;t++){
    for(;;){ int k; pos=keycall(map,W,pos,&k); if(pos<0) return -1; double u; pos=coincall(W,pos,&u); if(pos<0) return -1;
      int c=enc(mode,pl[t],k); if(c==prev && u<q) continue; out[t]=(int8_t)c; prev=c; break; }
  }
  return pos;
}
