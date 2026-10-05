// Book-seeded PRNG lane (T120). Exact "literal program" model of a generator-driven cipher with the LP2 collision rule.
// Build: gcc -O3 -march=native -shared -fPIC -o libbsp.so bsp.c -lm
// Raw unit stream W[] per generator; key and coin calls consume units exactly as the native library does.
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
#define MAXW 20000
static int keylimit=MAXW;
void set_keylimit(int k){ keylimit=k; }
// ---------------- raw generators ----------------
// raw ids: 0 MT19937 std twist, 1 MT19937 PHP5 legacy twist, 2 Java LCG (48-bit states), 3 drand48 (48-bit states), 4 glibc random() TYPE_3, 5 MSVC rand()
static void mt_by_array(const uint32_t* key, int klen, uint32_t* mt){
  mt[0]=19650218u; for(int i=1;i<624;i++) mt[i]=1812433253u*(mt[i-1]^(mt[i-1]>>30))+i;
  int i=1,j=0; int k = 624>klen?624:klen;
  for(;k;k--){ mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1664525u))+key[j]+j; i++; j++; if(i>=624){mt[0]=mt[623]; i=1;} if(j>=klen) j=0; }
  for(k=623;k;k--){ mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1566083941u))-i; i++; if(i>=624){mt[0]=mt[623]; i=1;} }
  mt[0]=0x80000000u;
}
static void mt_genrand(uint32_t s, uint32_t* mt){ mt[0]=s; for(int i=1;i<624;i++) mt[i]=1812433253u*(mt[i-1]^(mt[i-1]>>30))+i; }
static inline uint32_t temper(uint32_t y){ y^=y>>11; y^=(y<<7)&0x9d2c5680u; y^=(y<<15)&0xefc60000u; y^=y>>18; return y; }
static void mt_reload(uint32_t* mt, int php){
  for(int i=0;i<624;i++){ uint32_t u=mt[i], v=mt[(i+1)%624]; uint32_t y=(u&0x80000000u)|(v&0x7fffffffu); uint32_t lb=(php?u:v)&1u;
    mt[i]=mt[(i+397)%624]^(y>>1)^(lb?0x9908b0dfu:0u); }
}
// init: 0 = init_by_array(key words), 1 = init_genrand(key[0]); for non-MT raw gens seed = key[0] | key[1]<<32
int gen_raw(int raw, int init, const uint32_t* key, int klen, uint64_t* W, int n){
  if(n>MAXW) n=MAXW;
  if(raw<=1){ uint32_t mt[624]; if(init==0) mt_by_array(key,klen,mt); else mt_genrand(key[0],mt);
    int got=0; while(got<n){ mt_reload(mt,raw==1); for(int i=0;i<624&&got<n;i++) W[got++]=temper(mt[i]); } return n; }
  uint64_t s64 = (uint64_t)key[0] | (klen>1 ? ((uint64_t)key[1]<<32) : 0);
  const uint64_t M48=(1ULL<<48)-1;
  if(raw==2){ uint64_t x=(s64^0x5DEECE66DULL)&M48; for(int i=0;i<n;i++){ x=(x*0x5DEECE66DULL+0xBULL)&M48; W[i]=x; } return n; }
  if(raw==3){ uint64_t x=((uint64_t)key[0]<<16)+0x330EULL; x&=M48; for(int i=0;i<n;i++){ x=(x*0x5DEECE66DULL+0xBULL)&M48; W[i]=x; } return n; }
  if(raw==4){ static int32_t r[MAXW+400]; uint32_t us=key[0]; if(us==0) us=1; r[0]=(int32_t)us; int32_t word=(int32_t)us;
    for(int i=1;i<31;i++){ long hi=word/127773, lo=word%127773; long w=16807*lo-2836*hi; word=(int32_t)w; if(word<0) word+=2147483647; r[i]=word; }
    for(int i=31;i<34;i++) r[i]=r[i-31];
    for(int i=34;i<344+n;i++) r[i]=(int32_t)((uint32_t)r[i-31]+(uint32_t)r[i-3]);
    for(int i=0;i<n;i++) W[i]=((uint32_t)r[344+i])>>1; return n; }
  if(raw==5){ uint32_t x=key[0]; for(int i=0;i<n;i++){ x=x*214013u+2531011u; W[i]=(x>>16)&0x7fffu; } return n; }
  return -1;
}
// ---------------- key maps (value 0..28) ----------------
// 0 py randrange/randint/choice (w>>27, reject>=29)   1 float*29 with res53 (py random(), ruby rand)   2 w%29 (py getrandbits(32)%29)
// 3 php7+ mt_rand(0,28) (w%29, reject w>limit)          4 php mt_rand()%29 ((w>>1)%29)                  5 php5 scaling of w>>1
// 6 ruby rand(29) (w&31, reject>28)                     7 java nextInt(29)                               8 java (int)(nextDouble()*29)
// 9 drand48 int(rand*29)                                10 glibc random()%29                              11 glibc (int)(29.0*r/(RAND_MAX+1.0))
// 12 msvc rand()%29                                     13 msvc rand()*29/(RAND_MAX+1)
static inline int keycall(int map, const uint64_t* W, int pos, int* out){
  for(int guard=0; guard<64; guard++){
    if(pos+2>=keylimit) return -1;
    uint64_t w=W[pos];
    switch(map){
      case 0: { uint32_t v=(uint32_t)w>>27; pos++; if(v<29){*out=v; return pos;} break; }
      case 1: { uint32_t a=(uint32_t)W[pos]>>5, b=(uint32_t)W[pos+1]>>6; double r=((double)a*67108864.0+(double)b)*(1.0/9007199254740992.0); *out=(int)floor(r*29.0); return pos+2; }
      case 2: *out=(int)((uint32_t)w%29u); return pos+1;
      case 3: { uint32_t lim=0xFFFFFFFFu-(0xFFFFFFFFu%29u)-1u; pos++; if((uint32_t)w<=lim){*out=(int)((uint32_t)w%29u); return pos;} break; }
      case 4: *out=(int)(((uint32_t)w>>1)%29u); return pos+1;
      case 5: *out=(int)(29.0*((double)((uint32_t)w>>1)/2147483648.0)); return pos+1;
      case 6: { uint32_t v=(uint32_t)w&31u; pos++; if(v<=28){*out=v; return pos;} break; }
      case 7: { int32_t bits=(int32_t)(w>>17); int32_t val=bits%29; pos++; if((int64_t)bits-val+28 <= 2147483647LL){*out=val; return pos;} break; }
      case 8: { int64_t a=(int64_t)(W[pos]>>22), b=(int64_t)(W[pos+1]>>21); double r=(double)((a<<27)+b)*(1.0/9007199254740992.0); *out=(int)floor(r*29.0); return pos+2; }
      case 9: { double r=(double)w/281474976710656.0; *out=(int)floor(r*29.0); return pos+1; }
      case 10: *out=(int)(w%29u); return pos+1;
      case 11: *out=(int)(29.0*(double)w/2147483648.0); return pos+1;
      case 12: *out=(int)(w%29u); return pos+1;
      case 13: *out=(int)(w*29u/32768u); return pos+1;
    }
  }
  return -1;
}
// coin float value (for encryption / verification), family-specific: cf 0 py/ruby res53 (2 units), 1 php mt_rand()/mt_getrandmax(), 2 java nextDouble (2),
// 3 drand48, 4 glibc random()/RAND_MAX, 5 msvc rand()/RAND_MAX, 6 java nextFloat (1)
static inline double coincall(int cf, const uint64_t* W, int* pos){
  int p=*pos; double r=0;
  switch(cf){
    case 0: { uint32_t a=(uint32_t)W[p]>>5, b=(uint32_t)W[p+1]>>6; r=((double)a*67108864.0+(double)b)*(1.0/9007199254740992.0); p+=2; break; }
    case 1: r=(double)((uint32_t)W[p]>>1)/2147483647.0; p+=1; break;
    case 2: { int64_t a=(int64_t)(W[p]>>22), b=(int64_t)(W[p+1]>>21); r=(double)((a<<27)+b)*(1.0/9007199254740992.0); p+=2; break; }
    case 3: r=(double)W[p]/281474976710656.0; p+=1; break;
    case 4: r=(double)W[p]/2147483647.0; p+=1; break;
    case 5: r=(double)W[p]/32767.0; p+=1; break;
    case 6: r=(double)(W[p]>>24)/16777216.0; p+=1; break;
    case 7: r=(double)((uint32_t)W[p])/4294967296.0; p+=1; break;
  }
  *pos=p; return r;
}
static inline int enc(int mode,int p,int k){ int c = mode==0 ? p+k : (mode==1 ? p-k : k-p); c%=29; if(c<0)c+=29; return c; }
static inline int decm(int mode,int c,int k){ int p = mode==0 ? c-k : (mode==1 ? c+k : k-c); p%=29; if(p<0)p+=29; return p; }
// ---------------- encryption program (for plants and native verification) ----------------
// cm: 0 external coin (ext[] uniform stream given), 1 coin call on each collision test, 2 coin = 1 raw unit on each collision test, 3 coin every loop test (key, coin, [key, coin]*)
// returns number of units consumed; ciphertext to c
int encrypt(int map, int cf, int cm, int mode, double q, const uint64_t* W, const int8_t* pl, int n, const double* ext, int8_t* c){
  int pos=0, prev=-1, e=0;
  for(int i=0;i<n;i++){
    int k; pos=keycall(map,W,pos,&k); if(pos<0) return -1;
    int cc=enc(mode,pl[i],k);
    for(;;){
      int redraw;
      if(cm==3){ double u=coincall(cf,W,&pos); redraw = (u<q) && cc==prev; }
      else if(cc!=prev) redraw=0;
      else if(cm==0){ redraw = ext[e++]<q; }
      else if(cm==1){ double u=coincall(cf,W,&pos); redraw = u<q; }
      else { double u=coincall(cf==0 ? 7 : (cf==2 ? 6 : cf), W,&pos); redraw = u<q; }
      if(!redraw) break;
      pos=keycall(map,W,pos,&k); if(pos<0) return -1; cc=enc(mode,pl[i],k);
    }
    c[i]=cc; prev=cc;
  }
  return pos;
}
// ---------------- exact decoder: DP over raw position ----------------
static float UNI[29];            // log P_eng(p) + log 29
static float ORC[20000][29];  // short-word plaintext prior LLR per stream index and plaintext rune (0 if no crib)
static int8_t CT[20000]; static int NCT;
void set_uni(const float* u){ memcpy(UNI,u,sizeof(UNI)); }
void set_orc(const float* o, int n){ memcpy(ORC,o,sizeof(float)*20000*29); (void)n; }
void set_ct(const int8_t* c,int n){ memcpy(CT,c,n); NCT=n; }
#define NS 24
// coin size in units for cm 1 (cf) and 2 (1 unit)
static inline int coinsz(int cm, int cf){ if(cm==0) return 0; if(cm==2) return 1; return (cf==0||cf==2)?2:1; }
// Decode n runes from start. Score = sum UNI(p) + worc*ORC. Returns mean score per rune (uni part in *uni, oracle part in *orc, oracle count in *norc).
float decode(int map, int cf, int cm, int mode, const uint64_t* W, int start, int n, float abandon_at40, float worc,
             float* uni_out, float* orc_out, int* norc_out, int8_t* plain_out){
  int P[NS], np=1; float S[NS], SU[NS], SO[NS]; int NO[NS];
  static int8_t PL[NS][420], PL2[NS*4][420];
  int P2[NS*4], NO2[NS*4], par[NS*4], pv[NS*4]; float S2[NS*4], SU2[NS*4], SO2[NS*4];
  int csz=coinsz(cm,cf);
  P[0]=0; S[0]=0; SU[0]=0; SO[0]=0; NO[0]=0;
  if(n>400) n=400;
  for(int j=0;j<n;j++){
    int i=start+j; if(i>=NCT){ n=j; break; }
    int c=CT[i], prev = (j==0) ? -1 : CT[i-1];
    int nn=0;
    for(int b=0;b<np;b++){
      int k0, pa=keycall(map,W,P[b],&k0); if(pa<0) continue;
      // option A: k0 final
      { int p=decm(mode,c,k0); int np2=pa + ((cm==3)?csz:0);
        if(c==prev && cm!=3) np2+=csz;   // collision kept: coin consumed
        P2[nn]=np2; pv[nn]=p; par[nn]=b; float o=ORC[i][p]; SU2[nn]=SU[b]+UNI[p]; SO2[nn]=SO[b]+o; NO2[nn]=NO[b]+(o!=0.f); S2[nn]=SU2[nn]+worc*SO2[nn]; nn++; }
      // option B: k0 collided (enc(p,k0)==prev) and was redrawn, up to 3 times
      if(prev>=0){
        int p=decm(mode,prev,k0); int pos=pa + csz; int k;
        for(int r=0;r<3;r++){
          pos=keycall(map,W,pos,&k); if(pos<0) break;
          int cc=enc(mode,p,k);
          if(cc==c){ int np2=pos + ((cm==3)?csz:0); if(c==prev && cm!=3) np2+=csz;
            P2[nn]=np2; pv[nn]=p; par[nn]=b; float o=ORC[i][p]; SU2[nn]=SU[b]+UNI[p]; SO2[nn]=SO[b]+o; NO2[nn]=NO[b]+(o!=0.f); S2[nn]=SU2[nn]+worc*SO2[nn]; nn++; break; }
          if(cc!=prev) break;       // not a collision, chain ends without matching
          pos+=csz;
        }
      }
    }
    if(nn==0){ n=j; break; }
    // merge equal positions, keep top NS
    for(int x=0;x<nn;x++) for(int y=x+1;y<nn;y++) if(P2[y]==P2[x] && S2[x]>-1e29f && S2[y]>-1e29f){ if(S2[y]>S2[x]){ S2[x]=S2[y]; SU2[x]=SU2[y]; SO2[x]=SO2[y]; NO2[x]=NO2[y]; par[x]=par[y]; pv[x]=pv[y]; } S2[y]=-1e30f; }
    int keep=0; 
    for(int x=0;x<nn && keep<NS;x++){ int m=-1; float bs=-1e29f; for(int y=0;y<nn;y++) if(S2[y]>bs){bs=S2[y]; m=y;} if(m<0) break;
      P[keep]=P2[m]; S[keep]=S2[m]; SU[keep]=SU2[m]; SO[keep]=SO2[m]; NO[keep]=NO2[m];
      if(plain_out){ memcpy(PL2[keep],PL[par[m]],j); PL2[keep][j]=pv[m]; }
      S2[m]=-1e30f; keep++; }
    np=keep;
    if(plain_out) for(int x=0;x<np;x++) memcpy(PL[x],PL2[x],j+1);
    if(j==39 && S[0]/40.f < abandon_at40){ *uni_out=SU[0]/40.f; *orc_out=SO[0]; *norc_out=NO[0]; return -9.f; }
  }
  if(n<=0) return -9.f;
  *uni_out=SU[0]/n; *orc_out=SO[0]; *norc_out=NO[0];
  if(plain_out) memcpy(plain_out,PL[0],n);
  return S[0]/n;
}
// Sweep one seed's raw stream over all starts, modes and (map, cm) programs. Writes hits above thr: [score, uni, orc, norc, start_idx, mode, prog]
int sweep_seed(const uint64_t* W, const int* maps, const int* cfs, const int* cms, int nprog, const int* starts, const int* lens, int nst,
               float abandon, float worc, float thr, float* hits, int cap, float* best){
  int nh=0; float u,o; int no;
  for(int pr=0;pr<nprog;pr++) for(int s=0;s<nst;s++) for(int m=0;m<3;m++){
    float sc=decode(maps[pr],cfs[pr],cms[pr],m,W,starts[s],lens[s],abandon,worc,&u,&o,&no,0);
    if(sc>*best) *best=sc;
    if(sc>thr && nh<cap){ float* h=hits+7*nh; h[0]=sc; h[1]=u; h[2]=o; h[3]=no; h[4]=s; h[5]=m; h[6]=pr; nh++; }
  }
  return nh;
}
int keycall_ext(int map, const uint64_t* W, int pos, int* out){ return keycall(map, W, pos, out); }
// page-0 range sweep (T121 prefilter benchmark / run): seeds lo..hi-1 as a single 32-bit key word
int sweep_range(int raw, int init, uint32_t lo, uint32_t hi, const int* maps, const int* cfs, const int* cms, int nprog, int start, int n,
                float abandon, float thr, float* hits, int cap, float* best){
  static uint64_t W[MAXW]; int nh=0; float u,o; int no; int NW=(raw<=1)?1400:1400; keylimit=NW;
  for(uint64_t s=lo;s<hi;s++){
    uint32_t k=(uint32_t)s; gen_raw(raw,init,&k,1,W,NW);
    for(int pr=0;pr<nprog;pr++) for(int m=0;m<3;m++){
      float sc=decode(maps[pr],cfs[pr],cms[pr],m,W,start,n,abandon,1.0f,&u,&o,&no,0);
      if(sc>*best) *best=sc;
      if(sc>thr && nh<cap){ float* h=hits+4*nh; h[0]=sc; memcpy(&h[1],&k,4); h[2]=m; h[3]=pr; nh++; }
    }
  }
  keylimit=MAXW;
  return nh;
}
// T122: two-stage page-0 range sweep. Stage 1: raw stream of NW1 units (partial MT twist), 40-rune decode; survivors above a40
// are regenerated with 1400 units and decoded over n runes. Same programs and scores as sweep_range.
static void mt_reload_part(uint32_t* mt, int php, int nw){
  for(int i=0;i<nw;i++){ uint32_t u=mt[i], v=mt[(i+1)%624]; uint32_t y=(u&0x80000000u)|(v&0x7fffffffu); uint32_t lb=(php?u:v)&1u;
    mt[i]=mt[(i+397)%624]^(y>>1)^(lb?0x9908b0dfu:0u); }
}
static void gen_small(int raw, int init, uint32_t k, uint64_t* W, int nw){
  if(raw<=1){ uint32_t mt[624]; if(init==0) mt_by_array(&k,1,mt); else mt_genrand(k,mt); mt_reload_part(mt,raw==1,nw); for(int i=0;i<nw;i++) W[i]=temper(mt[i]); }
  else gen_raw(raw,init,&k,1,W,nw);
}
int sweep_range2(int raw, int init, uint32_t lo, uint32_t hi, const int* maps, const int* cfs, const int* cms, int nprog, int n,
                 float a40, float thr, float* hits, int cap, float* best, long* nsurv){
  static uint64_t W[MAXW]; int nh=0; float u,o; int no; const int NW1=300;
  for(uint64_t s=lo;s<hi;s++){
    uint32_t k=(uint32_t)s; gen_small(raw,init,k,W,NW1); keylimit=NW1;
    for(int pr=0;pr<nprog;pr++) for(int m=0;m<3;m++){
      float sc=decode(maps[pr],cfs[pr],cms[pr],m,W,0,40,-99.f,1.0f,&u,&o,&no,0);
      if(sc<a40) continue;
      (*nsurv)++;
      gen_raw(raw,init,&k,1,W,1400); keylimit=1400;
      float sc2=decode(maps[pr],cfs[pr],cms[pr],m,W,0,n,-99.f,1.0f,&u,&o,&no,0);
      if(sc2>*best) *best=sc2;
      if(sc2>thr && nh<cap){ float* h=hits+4*nh; h[0]=sc2; memcpy(&h[1],&k,4); h[2]=m; h[3]=pr; nh++; }
      gen_small(raw,init,k,W,NW1); keylimit=NW1;
    }
  }
  keylimit=MAXW;
  return nh;
}
// Order-free path score (T122 amendment): number of equal-rune pairs in the decoded prefix (index of coincidence), as in T112's gab.c.
// Invariant under any letter substitution, in-word anagram and reversal of the plaintext. Returns pairs over n runes (normalised IoC in *ioc_out).
float decode_ioc(int map, int cf, int cm, int mode, const uint64_t* W, int start, int n, float* ioc_out){
  int P[NS], np=1; int S[NS]; static uint16_t CN[NS][29], CN2[NS*4][29];
  int P2[NS*4], S2[NS*4], par[NS*4], pv[NS*4];
  int csz=coinsz(cm,cf);
  P[0]=0; S[0]=0; memset(CN[0],0,sizeof(CN[0]));
  if(n>400) n=400;
  for(int j=0;j<n;j++){
    int i=start+j; if(i>=NCT){ n=j; break; }
    int c=CT[i], prev=(j==0)?-1:CT[i-1]; int nn=0;
    for(int b=0;b<np;b++){
      int k0, pa=keycall(map,W,P[b],&k0); if(pa<0) continue;
      { int p=decm(mode,c,k0); int np2=pa+((cm==3)?csz:0); if(c==prev && cm!=3) np2+=csz;
        P2[nn]=np2; pv[nn]=p; par[nn]=b; S2[nn]=S[b]+CN[b][p]; nn++; }
      if(prev>=0){ int p=decm(mode,prev,k0); int pos=pa+csz; int k;
        for(int r=0;r<3;r++){ pos=keycall(map,W,pos,&k); if(pos<0) break; int cc=enc(mode,p,k);
          if(cc==c){ int np2=pos+((cm==3)?csz:0); if(c==prev && cm!=3) np2+=csz; P2[nn]=np2; pv[nn]=p; par[nn]=b; S2[nn]=S[b]+CN[b][p]; nn++; break; }
          if(cc!=prev) break; pos+=csz; } }
    }
    if(nn==0){ n=j; break; }
    for(int x=0;x<nn;x++) for(int y=x+1;y<nn;y++) if(P2[y]==P2[x] && S2[x]>=0 && S2[y]>=0){ if(S2[y]>S2[x]){ S2[x]=S2[y]; par[x]=par[y]; pv[x]=pv[y]; } S2[y]=-1; }
    int keep=0;
    for(int x=0;x<nn && keep<NS;x++){ int m=-1, bs=-1; for(int y=0;y<nn;y++) if(S2[y]>bs){bs=S2[y]; m=y;} if(m<0) break;
      P[keep]=P2[m]; S[keep]=S2[m]; memcpy(CN2[keep],CN[par[m]],sizeof(CN[0])); CN2[keep][pv[m]]++; S2[m]=-1; keep++; }
    np=keep; for(int x=0;x<np;x++) memcpy(CN[x],CN2[x],sizeof(CN[0]));
  }
  if(n<2){ *ioc_out=0; return -1; }
  *ioc_out = (float)S[0]*29.f*2.f/((float)n*(n-1)); return (float)S[0];
}
// two-stage sweep with the order-free stage added: a path is kept at stage 1 if uni+oracle >= a40 OR pairs40 >= p40;
// stage 2 reports max(score, -9) and IoC over n runes; hit if score > thr OR ioc >= ithr.
int sweep_range3(int raw, int init, uint32_t lo, uint32_t hi, const int* maps, const int* cfs, const int* cms, int nprog, int n,
                 float a40, int p40, int p100, float thr, float ithr, float* hits, int cap, float* best, float* bestioc, long* nsurv){
  static uint64_t W[MAXW]; int nh=0; float u,o,io; int no; const int NW1=450;
  for(uint64_t s=lo;s<hi;s++){
    uint32_t k=(uint32_t)s; gen_small(raw,init,k,W,NW1); keylimit=NW1;
    for(int pr=0;pr<nprog;pr++) for(int m=0;m<3;m++){
      float sc=decode(maps[pr],cfs[pr],cms[pr],m,W,0,40,-99.f,1.0f,&u,&o,&no,0);
      int okA = sc>=a40, okB=0;
      if(!okA && m!=2){                       // order-free gates; sign 2 (k-p) = sign 0 with negated plaintext, same IoC
        float pr40=decode_ioc(maps[pr],cfs[pr],cms[pr],m,W,0,40,&io);
        if(pr40>=p40){ float pr100=decode_ioc(maps[pr],cfs[pr],cms[pr],m,W,0,100,&io); okB = pr100>=p100; }
      }
      if(!okA && !okB) continue;
      (*nsurv)++;
      gen_raw(raw,init,&k,1,W,1400); keylimit=1400;
      float sc2=okA ? decode(maps[pr],cfs[pr],cms[pr],m,W,0,n,-99.f,1.0f,&u,&o,&no,0) : -9.f;
      decode_ioc(maps[pr],cfs[pr],cms[pr],m,W,0,n,&io);
      if(sc2>*best) *best=sc2; if(io>*bestioc) *bestioc=io;
      if((sc2>thr || io>=ithr) && nh<cap){ float* h=hits+5*nh; h[0]=sc2; memcpy(&h[1],&k,4); h[2]=m; h[3]=pr; h[4]=io; nh++; }
      gen_small(raw,init,k,W,NW1); keylimit=NW1;
    }
  }
  keylimit=MAXW;
  return nh;
}
// T193: sweep generator unit offsets at a fixed cipher start. hits: [score, uni, orc, norc, offset_idx, mode, prog]
int sweep_offsets(const uint64_t* W, int nW, const int* offs, int noff, const int* maps, const int* cfs, const int* cms, int nprog, int start, int len,
               float abandon, float worc, float thr, float* hits, int cap, float* best){
  int nh=0; float u,o; int no;
  for(int f=0;f<noff;f++){ if(offs[f]<0 || offs[f]+1500>nW) continue; keylimit=nW-offs[f];
   for(int pr=0;pr<nprog;pr++) for(int m=0;m<3;m++){
    float sc=decode(maps[pr],cfs[pr],cms[pr],m,W+offs[f],start,len,abandon,worc,&u,&o,&no,0);
    if(sc>*best) *best=sc;
    if(sc>thr && nh<cap){ float* h=hits+7*nh; h[0]=sc; h[1]=u; h[2]=o; h[3]=no; h[4]=f; h[5]=m; h[6]=pr; nh++; }
   }}
  keylimit=MAXW; return nh;
}
static inline int keycallM(int map, const uint64_t* W, int pos, int* out, int M){
  for(int guard=0; guard<64; guard++){
    if(pos+2>=keylimit) return -1;
    uint64_t w=W[pos];
    switch(map){
      case 0: { uint32_t v=(uint32_t)w>>27; pos++; if(v<(uint32_t)M){*out=v; return pos;} break; }
      case 1: { uint32_t a=(uint32_t)W[pos]>>5, b=(uint32_t)W[pos+1]>>6; double r=((double)a*67108864.0+(double)b)*(1.0/9007199254740992.0); *out=(int)floor(r*(double)M); return pos+2; }
      case 2: *out=(int)((uint32_t)w%(uint32_t)M); return pos+1;
      case 3: { uint32_t lim=0xFFFFFFFFu-(0xFFFFFFFFu%(uint32_t)M)-1u; pos++; if((uint32_t)w<=lim){*out=(int)((uint32_t)w%(uint32_t)M); return pos;} break; }
      case 4: *out=(int)(((uint32_t)w>>1)%(uint32_t)M); return pos+1;
      case 5: *out=(int)((double)M*((double)((uint32_t)w>>1)/2147483648.0)); return pos+1;
      case 6: { uint32_t v=(uint32_t)w&31u; pos++; if(v<=(uint32_t)(M-1)){*out=v; return pos;} break; }
      case 7: { int32_t bits=(int32_t)(w>>17); int32_t val=bits%M; pos++; if((int64_t)bits-val+(M-1) <= 2147483647LL){*out=val; return pos;} break; }
      case 8: { int64_t a=(int64_t)(W[pos]>>22), b=(int64_t)(W[pos+1]>>21); double r=(double)((a<<27)+b)*(1.0/9007199254740992.0); *out=(int)floor(r*(double)M); return pos+2; }
      case 9: { double r=(double)w/281474976710656.0; *out=(int)floor(r*(double)M); return pos+1; }
      case 10: *out=(int)(w%(uint32_t)M); return pos+1;
      case 11: *out=(int)((double)M*(double)w/2147483648.0); return pos+1;
      case 12: *out=(int)(w%(uint32_t)M); return pos+1;
      case 13: *out=(int)(w*(uint64_t)M/32768u); return pos+1;
    }
  }
  return -1;
}

// ---------------- T194: affine per rune, two key draws (a in 1..28, b in 0..28) ----------------
// v = variant 0..7: form = v&1 (0: c=a*p+b, 1: c=a*(p+b)), order = (v>>1)&1 (0: a then b, 1: b then a), amode = v>>2 (0: a=draw28+1, 1: draw29 redraw 0)
static int INV[29];
static void mkinv(void){ if(INV[1]) return; for(int a=1;a<29;a++) for(int x=1;x<29;x++) if(a*x%29==1) INV[a]=x; }
static inline int drawA(int map,int amode,const uint64_t* W,int pos,int* a){
  if(amode==0){ int v; pos=keycallM(map,W,pos,&v,28); if(pos<0) return -1; *a=v+1; return pos; }
  for(int g=0; g<64; g++){ int v; pos=keycall(map,W,pos,&v); if(pos<0) return -1; if(v){*a=v; return pos;} } return -1;
}
static inline int keypair(int map,int v,const uint64_t* W,int pos,int* a,int* b){
  int amode=v>>2, order=(v>>1)&1;
  if(order==0){ pos=drawA(map,amode,W,pos,a); if(pos<0) return -1; return keycall(map,W,pos,b); }
  pos=keycall(map,W,pos,b); if(pos<0) return -1; return drawA(map,amode,W,pos,a);
}
static inline int encA(int v,int p,int a,int b){ return (v&1) ? (a*((p+b)%29))%29 : (a*p+b)%29; }
static inline int decA(int v,int c,int a,int b){ int x = (v&1) ? (INV[a]*c - b) : (INV[a]*(c - b + 29)); x%=29; if(x<0) x+=29; return x; }
int encryptA(int map, int cf, int cm, int v, double q, const uint64_t* W, const int8_t* pl, int n, const double* ext, int8_t* c){
  mkinv(); int pos=0, prev=-1, e=0;
  for(int i=0;i<n;i++){
    int a,b; pos=keypair(map,v,W,pos,&a,&b); if(pos<0) return -1;
    int cc=encA(v,pl[i],a,b);
    for(;;){
      int redraw;
      if(cm==3){ double u=coincall(cf,W,&pos); redraw = (u<q) && cc==prev; }
      else if(cc!=prev) redraw=0;
      else if(cm==0){ redraw = ext[e++]<q; }
      else if(cm==1){ double u=coincall(cf,W,&pos); redraw = u<q; }
      else { double u=coincall(cf==0 ? 7 : (cf==2 ? 6 : cf), W,&pos); redraw = u<q; }
      if(!redraw) break;
      pos=keypair(map,v,W,pos,&a,&b); if(pos<0) return -1; cc=encA(v,pl[i],a,b);
    }
    c[i]=cc; prev=cc;
  }
  return pos;
}
float decodeA(int map, int cf, int cm, int v, const uint64_t* W, int start, int n, float abandon_at40, float worc, float* uni_out, float* orc_out, int* norc_out){
  mkinv(); int P[NS], np=1; float S[NS], SU[NS], SO[NS]; int NO[NS];
  int P2[NS*4], NO2[NS*4]; float S2[NS*4], SU2[NS*4], SO2[NS*4];
  int csz=coinsz(cm,cf);
  P[0]=0; S[0]=0; SU[0]=0; SO[0]=0; NO[0]=0;
  if(n>400) n=400;
  for(int j=0;j<n;j++){
    int i=start+j; if(i>=NCT){ n=j; break; }
    int c=CT[i], prev = (j==0) ? -1 : CT[i-1];
    int nn=0;
    for(int bb=0;bb<np;bb++){
      int a0,b0, pa=keypair(map,v,W,P[bb],&a0,&b0); if(pa<0) continue;
      { int p=decA(v,c,a0,b0); int np2=pa + ((cm==3)?csz:0);
        if(c==prev && cm!=3) np2+=csz;
        P2[nn]=np2; float o=ORC[i][p]; SU2[nn]=SU[bb]+UNI[p]; SO2[nn]=SO[bb]+o; NO2[nn]=NO[bb]+(o!=0.f); S2[nn]=SU2[nn]+worc*SO2[nn]; nn++; }
      if(prev>=0){
        int p=decA(v,prev,a0,b0); int pos=pa + csz; int a,b;
        for(int r=0;r<3;r++){
          pos=keypair(map,v,W,pos,&a,&b); if(pos<0) break;
          int cc=encA(v,p,a,b);
          if(cc==c){ int np2=pos + ((cm==3)?csz:0); if(c==prev && cm!=3) np2+=csz;
            P2[nn]=np2; float o=ORC[i][p]; SU2[nn]=SU[bb]+UNI[p]; SO2[nn]=SO[bb]+o; NO2[nn]=NO[bb]+(o!=0.f); S2[nn]=SU2[nn]+worc*SO2[nn]; nn++; break; }
          if(cc!=prev) break;
          pos+=csz;
        }
      }
    }
    if(nn==0){ n=j; break; }
    for(int x=0;x<nn;x++) for(int y=x+1;y<nn;y++) if(P2[y]==P2[x] && S2[x]>-1e29f && S2[y]>-1e29f){ if(S2[y]>S2[x]){ S2[x]=S2[y]; SU2[x]=SU2[y]; SO2[x]=SO2[y]; NO2[x]=NO2[y]; } S2[y]=-1e30f; }
    int keep=0;
    for(int x=0;x<nn && keep<NS;x++){ int m=-1; float bs=-1e29f; for(int y=0;y<nn;y++) if(S2[y]>bs){bs=S2[y]; m=y;} if(m<0) break;
      P[keep]=P2[m]; S[keep]=S2[m]; SU[keep]=SU2[m]; SO[keep]=SO2[m]; NO[keep]=NO2[m]; S2[m]=-1e30f; keep++; }
    np=keep;
    if(j==39 && S[0]/40.f < abandon_at40){ *uni_out=SU[0]/40.f; *orc_out=SO[0]; *norc_out=NO[0]; return -9.f; }
  }
  if(n<=0) return -9.f;
  *uni_out=SU[0]/n; *orc_out=SO[0]; *norc_out=NO[0];
  return S[0]/n;
}
int sweepA(const uint64_t* W, const int* offs, int noff, const int* maps, const int* cfs, const int* cms, int nprog, const int* starts, const int* lens, int nst,
           float abandon, float worc, float thr, float* hits, int cap, float* best){
  int nh=0; float u,o; int no;
  for(int f=0;f<noff;f++) for(int pr=0;pr<nprog;pr++) for(int s=0;s<nst;s++) for(int v=0;v<8;v++){
    float sc=decodeA(maps[pr],cfs[pr],cms[pr],v,W+offs[f],starts[s],lens[s],abandon,worc,&u,&o,&no);
    if(sc>*best) *best=sc;
    if(sc>thr && nh<cap){ float* h=hits+8*nh; h[0]=sc; h[1]=u; h[2]=o; h[3]=f; h[4]=s; h[5]=v; h[6]=pr; h[7]=no; nh++; }
  }
  return nh;
}
