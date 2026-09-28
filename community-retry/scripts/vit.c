// Fast stage-1 kernel: validated keystream generators + rune-level Viterbi skip-tolerant trigram score.
// Build: gcc -O3 -march=native -shared -fPIC -o libvit.so vit.c -lm
#include <stdint.h>
#include <string.h>
#include <math.h>
static float LT[29*29*29];
void set_lm(const float* lt){ memcpy(LT, lt, sizeof(LT)); }
#define NT 56
#define DMIN (-4)
#define DMAX 8
#define ND (DMAX-DMIN+1)
#define KLEN (NT+DMAX)
static const float PEN_REJ=-2.5f, PEN_F=-2.0f, PEN_REJ2=-3.0f;   // +1 keyskip, -1 literal F, +2 skip_by_two


static float ABANDON=-1e9f;          // mean-per-trigram threshold at t=HALF; -1e9 disables
#define HALF 26
void set_abandon(float a){ ABANDON=a; }
static inline float viterbi(float TR[ND][NT], const int8_t* ct){
  float V[ND], NV[ND];
  for(int j=0;j<ND;j++) V[j]=(j==-DMIN)?0.f:-1e9f;
  for(int t=0;t<NT-2;t++){
    int fF=(ct[t+1]==0);
    for(int j=0;j<ND;j++){
      float best=V[j];
      if(j>0 && V[j-1]+PEN_REJ>best) best=V[j-1]+PEN_REJ;
      if(j>1 && V[j-2]+PEN_REJ2>best) best=V[j-2]+PEN_REJ2;
      if(fF && j<ND-1 && V[j+1]+PEN_F>best) best=V[j+1]+PEN_F;
      NV[j]=best+TR[j][t];
    }
    memcpy(V,NV,sizeof(V));
    if(t==HALF-1){ float mx=-1e30f; for(int j=0;j<ND;j++) if(V[j]>mx) mx=V[j]; if(mx/HALF<ABANDON) return -9.f; }
  }
  float mx=-1e30f; for(int j=0;j<ND;j++) if(V[j]>mx) mx=V[j];
  return mx/(NT-2);
}
static inline int pmode(int m,int c,int kv){ int p=(m==0)?(c-kv):((m==1)?(c+kv):(kv-c)); if(p<0)p+=29; else if(p>=29)p-=29; return p; }
static inline void vit1(const int8_t* k, const int8_t* ct, float* o3){
  float TR[ND][NT];
  for(int m=0;m<3;m++){
    for(int j=0;j<ND;j++){ int d=j+DMIN; int P[NT];
      for(int t=0;t<NT;t++){ int ki=t+d; P[t]=(ki<0)?-1:pmode(m,ct[t],k[ki]); }
      for(int t=0;t<NT-2;t++) TR[j][t]=(P[t]<0||P[t+1]<0||P[t+2]<0)?-9.f:LT[P[t]*841+P[t+1]*29+P[t+2]];
    }
    o3[m]=viterbi(TR,ct);
  }
}

// ---------------- generators ----------------
static uint32_t MT0[624];
static int mt0_ready=0;
static void mt0_init(void){ MT0[0]=19650218u; for(int i=1;i<624;i++) MT0[i]=1812433253u*(MT0[i-1]^(MT0[i-1]>>30))+i; mt0_ready=1; }
static void mt_by_array(uint32_t s, uint32_t* mt){
  if(!mt0_ready) mt0_init();
  memcpy(mt,MT0,sizeof(MT0)); int i=1;
  for(int k=0;k<624;k++){ mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1664525u))+s; i++; if(i>=624){mt[0]=mt[623]; i=1;} }
  for(int k=0;k<623;k++){ mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1566083941u))-(uint32_t)i; i++; if(i>=624){mt[0]=mt[623]; i=1;} }
  mt[0]=0x80000000u;
}
static void mt_genrand(uint32_t s, uint32_t* mt){ mt[0]=s; for(int i=1;i<624;i++) mt[i]=1812433253u*(mt[i-1]^(mt[i-1]>>30))+i; }
static inline uint32_t temper(uint32_t y){ y^=y>>11; y^=(y<<7)&0x9d2c5680u; y^=(y<<15)&0xefc60000u; y^=y>>18; return y; }
// full in-place reload (standard or PHP-legacy twist), then emit tempered words
static void mt_reload_n(uint32_t* mt, int php, int nw){   // twist only the first nw (<=227) words: they depend on untwisted state only
  for(int i=0;i<nw;i++){ uint32_t u=mt[i], v=mt[i+1]; uint32_t y=(u&0x80000000u)|(v&0x7fffffffu); uint32_t lb=(php?u:v)&1u;
    mt[i]=mt[i+397]^(y>>1)^(lb?0x9908b0dfu:0u); }
}
static void mt_reload(uint32_t* mt, int php){
  for(int i=0;i<624;i++){ uint32_t u=mt[i], v=mt[(i+1)%624]; uint32_t y=(u&0x80000000u)|(v&0x7fffffffu); uint32_t lb=(php?u:v)&1u;
    mt[i]=mt[(i+397)%624]^(y>>1)^(lb?0x9908b0dfu:0u); }
}
// gen ids: 0 py3,1 py2,2 mt32,3 ruby,4 php5mt,5 glibc,6 glibcscale,7 perl,8 java,9 msvc
int genkeys(int gen, int64_t seed, int n, int8_t* out){
  uint32_t mt[624]; int got=0;
  if(gen<=4){
    if(gen<=2) mt_by_array((uint32_t)seed,mt); else mt_genrand((uint32_t)seed,mt);
    int need=(gen==1)?2*n:((gen==2||gen==4)?n:n+n/4+24);
    if(need<=227){                                   // fast path: single partial twist
      mt_reload_n(mt, gen==4, need);
      if(gen==1){ for(int i=0;i+1<need && got<n;i+=2){ uint32_t a=temper(mt[i])>>5, b=temper(mt[i+1])>>6;
            double r=((double)a*67108864.0+(double)b)*(1.0/9007199254740992.0); out[got++]=(int8_t)floor(r*29); } }
      else for(int i=0;i<need && got<n;i++){ uint32_t w=temper(mt[i]);
        if(gen==0){ uint32_t v=w>>27; if(v<29) out[got++]=(int8_t)v; }
        else if(gen==2){ out[got++]=(int8_t)(w%29u); }
        else if(gen==3){ uint32_t v=w&31u; if(v<29) out[got++]=(int8_t)v; }
        else { double x=(double)(w>>1); out[got++]=(int8_t)floor(29.0*(x/2147483648.0)); } }
      if(got==n) return got;
      if(gen==0) mt_by_array((uint32_t)seed,mt); else if(gen==3) mt_genrand((uint32_t)seed,mt);   // rare: fall back to full path
      got=0;
    }
    while(got<n){
      mt_reload(mt, gen==4);
      if(gen==1){ for(int i=0;i+1<624 && got<n;i+=2){ uint32_t a=temper(mt[i])>>5, b=temper(mt[i+1])>>6;
            double r=((double)a*67108864.0+(double)b)*(1.0/9007199254740992.0); out[got++]=(int8_t)floor(r*29); } }
      else for(int i=0;i<624 && got<n;i++){ uint32_t w=temper(mt[i]);
        if(gen==0){ uint32_t v=w>>27; if(v<29) out[got++]=(int8_t)v; }
        else if(gen==2){ out[got++]=(int8_t)(w%29u); }
        else if(gen==3){ uint32_t v=w&31u; if(v<29) out[got++]=(int8_t)v; }
        else { double x=(double)(w>>1); out[got++]=(int8_t)floor(29.0*(x/2147483648.0)); } }
    }
    return got;
  }
  if(gen==5||gen==6){
    int32_t r[344+1100]; uint32_t us=(uint32_t)seed; if(us==0) us=1; r[0]=(int32_t)us; int32_t word=(int32_t)us;
    for(int i=1;i<31;i++){ long hi=word/127773, lo=word%127773; long w=16807*lo-2836*hi; word=(int32_t)w; if(word<0) word+=2147483647; r[i]=word; }
    for(int i=31;i<34;i++) r[i]=r[i-31];
    int tot=344+n; if(n>1100) return -1;
    for(int i=34;i<tot;i++) r[i]=(int32_t)((uint32_t)r[i-31]+(uint32_t)r[i-3]);
    for(int i=0;i<n;i++){ uint32_t v=((uint32_t)r[344+i])>>1; out[i]=(gen==5)?(int8_t)(v%29u):(int8_t)floor(29.0*(double)v/2147483648.0); }
    return n;
  }
  if(gen==7){ uint64_t M48=(1ULL<<48)-1, x=(((uint64_t)(uint32_t)seed)<<16)|0x330EULL;
    for(int i=0;i<n;i++){ x=(x*0x5DEECE66DULL+0xBULL)&M48; out[i]=(int8_t)floor(((double)x/281474976710656.0)*29.0); } return n; }
  if(gen==8){ uint64_t M48=(1ULL<<48)-1, x=(((uint64_t)seed)^0x5DEECE66DULL)&M48;
    for(int i=0;i<n;i++){ int32_t bits,val; do{ x=(x*0x5DEECE66DULL+0xBULL)&M48; bits=(int32_t)(x>>17); val=bits%29; }while((int64_t)bits-val+28>=2147483648LL); out[i]=(int8_t)val; } return n; }
  if(gen==9){ uint32_t x=(uint32_t)seed; for(int i=0;i<n;i++){ x=x*214013u+2531011u; out[i]=(int8_t)(((x>>16)&0x7fffu)%29u); } return n; }
  return -1;
}
// score every seed in [lo,hi): out[3*(s-lo)+mode]
void sweep(int gen, int64_t lo, int64_t hi, const int8_t* ct, float* out){
  int8_t k[KLEN];
  for(int64_t s=lo;s<hi;s++){ genkeys(gen,s,KLEN,k); vit1(k,ct,out+3*(s-lo)); }
}
// score every offset of a reduced pad: out[3*o+mode], o in [0, n-KLEN]; TR rows reused across offsets (T_{o,d} = G_{o+d})
#include <stdlib.h>
void padscan(const int8_t* key, int64_t n, const int8_t* ct, float* out){
  int64_t nof=n-KLEN+1; if(nof<=0) return;
  const int64_t B=65536;
  float (*G)[NT-2]=malloc(sizeof(float)*(NT-2)*(B+ND));
  float TR[ND][NT];
  for(int m=0;m<3;m++){
    for(int64_t o0=0;o0<nof;o0+=B){
      int64_t o1=o0+B; if(o1>nof)o1=nof;
      int64_t x0=o0+DMIN, x1=o1+DMAX;           // rows needed
      for(int64_t x=x0;x<x1;x++){ float* g=G[x-x0];
        int P[NT]; for(int t=0;t<NT;t++) P[t]=(x+t<0)?-1:pmode(m,ct[t],key[x+t]);
        for(int t=0;t<NT-2;t++) g[t]=(P[t]<0)?-9.f:LT[P[t]*841+P[t+1]*29+P[t+2]]; }
      for(int64_t o=o0;o<o1;o++){
        for(int j=0;j<ND;j++){ int d=j+DMIN; float* g=G[o+d-x0];
          for(int t=0;t<NT-2;t++) TR[j][t]=((t+d)<0)?-9.f:g[t]; }
        out[3*o+m]=viterbi(TR,ct);
      }
    }
  }
  free(G);
}
int klen(void){ return KLEN; }
