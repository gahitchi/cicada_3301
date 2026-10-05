// T185: 32-bit-seeded generators (MT19937 Python/Ruby init_by_array, PHP7/Ruby init_genrand, PHP5 legacy twist, glibc random, MSVC rand)
// reseeded at each LP2 red-heading start; the first 11-13 key draws must reproduce a heading crib (T183 crib set) under the exact
// collision rule (0-2 redraw events, coin models cm0-cm3, 3 signs). Trie walk over cribs per (heading, sign).
// Build: gcc -O3 -march=native -shared -fPIC -o libt185.so t185.c -lm
#include "/mnt/project-files/book-seeded-prng/scripts/bsp.c"
#define NWU 96
static int NN; static int32_t *BYK, *BYV, *KV, *VS, *TERM; static int ROOT[64]; static int NROOT; static int RL[29][64], RLN[29];
void t185_set(int nn, int32_t* byk, int32_t* byv, int32_t* kv, int32_t* vs, int32_t* term, int32_t* roots, int nroot){
  NN=nn; BYK=byk; BYV=byv; KV=kv; VS=vs; TERM=term; NROOT=nroot; for(int i=0;i<nroot;i++) ROOT[i]=roots[i];
  for(int d=0;d<29;d++){ RLN[d]=0; for(int r=0;r<nroot;r++){ int node=ROOT[r]; if(BYK[node*29+d]>=0 || BYV[node*29+d]>=0) RL[d][RLN[d]++]=r; } } }
static int G_map, G_nh, G_cap; static int32_t* G_hits; static uint32_t G_seed; static int G_root;
static const uint64_t* G_W;
static int MV[NWU+8], MN[NWU+8], MS[NWU+8], G_stamp=1;
static inline int kc(int pos, int* d){ if(pos>=NWU) return -1; if(MS[pos]!=G_stamp){ int x; MN[pos]=keycall(G_map,G_W,pos,&x); MV[pos]=x; MS[pos]=G_stamp; } *d=MV[pos]; return MN[pos]; }
// group: up to 4 programs sharing the map; gp[] program ids, gc[] coin sizes, cm3 flag shared by the whole group
typedef struct { int n; int p[4]; int c[4]; int cm3; } grp;
static void hitg(int node, int ev, const grp* g){ for(int i=0;i<g->n;i++){ if(G_nh<G_cap){ int32_t* h=G_hits+6*G_nh; h[0]=(int32_t)G_seed; h[1]=g->p[i]; h[2]=G_root; h[3]=TERM[node]; h[4]=ev; h[5]=0; } G_nh++; } }
static void walk(int node, int pos, int ev, const grp* g);
// apply a coin consumption to every member; members with different coin sizes split into subgroups
static void advance(int c, int pos, int ev, const grp* g, int consume, int isredo);
static void redo(int c, int pos, int ev, const grp* g){
  int d; int p2=kc(pos,&d); if(p2<0) return;
  if(d==KV[c]) advance(c,p2,ev,g,(d==VS[c]||g->cm3),0);
  if(d==VS[c] && ev<2) advance(c,p2,ev+1,g,1,1);
}
static void advance(int c, int pos, int ev, const grp* g, int consume, int isredo){
  if(consume && g->n==1){ pos+=g->c[0]; consume=0; }
  if(!consume){ if(isredo) redo(c,pos,ev,g); else walk(c,pos,ev,g); return; }
  for(int i=0;i<g->n;i++){ int dup=0; for(int j=0;j<i;j++) if(g->c[j]==g->c[i]) dup=1; if(dup) continue;
    grp s; s.n=0; s.cm3=g->cm3; for(int j=0;j<g->n;j++) if(g->c[j]==g->c[i]){ s.p[s.n]=g->p[j]; s.c[s.n]=g->c[j]; s.n++; }
    if(isredo) redo(c,pos+g->c[i],ev,&s); else walk(c,pos+g->c[i],ev,&s); }
}
static void walk(int node, int pos, int ev, const grp* g){
  if(TERM[node]>=0){ hitg(node,ev,g); return; }
  int d; int p2=kc(pos,&d); if(p2<0) return;
  int c=BYK[node*29+d];
  if(c>=0) advance(c,p2,ev,g,(d==VS[c]||g->cm3),0);
  c=BYV[node*29+d];
  if(c>=0 && ev<2) advance(c,p2,ev+1,g,1,1);
}
// stream kinds: 0 MT by_array std, 1 MT genrand std, 2 MT genrand php5 twist, 3 glibc random, 4 msvc
static void gen_kind(int kind, uint32_t s, uint64_t* W){
  if(kind==0){ uint32_t mt[624]; mt_by_array(&s,1,mt); mt_reload_part(mt,0,NWU); for(int i=0;i<NWU;i++) W[i]=temper(mt[i]); }
  else if(kind<=2){ uint32_t mt[624]; mt_genrand(s,mt); mt_reload_part(mt,kind==2,NWU); for(int i=0;i<NWU;i++) W[i]=temper(mt[i]); }
  else if(kind==3){ uint32_t k=s; gen_raw(4,1,&k,1,W,NWU); }
  else { uint32_t k=s; gen_raw(5,1,&k,1,W,NWU); }
}

static uint32_t BASE19[624]; static int base_done=0;
static void gen8(int kind, uint32_t s0, uint64_t W8[8][NWU+8]){
  static uint32_t mt[624][8];
  if(kind==0){
    if(!base_done){ BASE19[0]=19650218u; for(int i=1;i<624;i++) BASE19[i]=1812433253u*(BASE19[i-1]^(BASE19[i-1]>>30))+i; base_done=1; }
    for(int i=0;i<624;i++) for(int l=0;l<8;l++) mt[i][l]=BASE19[i];
    uint32_t key[8]; for(int l=0;l<8;l++) key[l]=s0+l;
    int i=1;
    for(int k=624;k;k--){ for(int l=0;l<8;l++){ uint32_t pv=mt[i-1][l]; mt[i][l]=(mt[i][l]^((pv^(pv>>30))*1664525u))+key[l]; } i++; if(i>=624){ for(int l=0;l<8;l++) mt[0][l]=mt[623][l]; i=1; } }
    for(int k=623;k;k--){ for(int l=0;l<8;l++){ uint32_t pv=mt[i-1][l]; mt[i][l]=(mt[i][l]^((pv^(pv>>30))*1566083941u))-(uint32_t)i; } i++; if(i>=624){ for(int l=0;l<8;l++) mt[0][l]=mt[623][l]; i=1; } }
    for(int l=0;l<8;l++) mt[0][l]=0x80000000u;
  } else {
    for(int l=0;l<8;l++) mt[0][l]=s0+l;
    for(int i=1;i<624;i++) for(int l=0;l<8;l++){ uint32_t pv=mt[i-1][l]; mt[i][l]=1812433253u*(pv^(pv>>30))+(uint32_t)i; }
  }
  int php=(kind==2);
  for(int i=0;i<NWU;i++) for(int l=0;l<8;l++){ uint32_t u=mt[i][l], v=mt[i+1][l]; uint32_t y=(u&0x80000000u)|(v&0x7fffffffu); uint32_t lb=(php?u:v)&1u;
    uint32_t x=mt[i+397][l]^(y>>1)^(lb?0x9908b0dfu:0u); W8[l][i]=temper(x); }
}
// progs: arrays map[], cf[], cm[] for this stream kind; programs sharing a map run as one walk (cm3 separately). hits: [seed, prog, root, crib, events, 0]
long t185_range(int kind, uint32_t lo, uint32_t hi, const int* maps, const int* cfs, const int* cms, int nprog, int32_t* hits, int cap){
  static uint64_t W[NWU+8]; G_hits=hits; G_cap=cap; G_nh=0; keylimit=NWU+2; G_W=W;
  grp G[32]; int gm[32]; int ng=0;
  for(int pr=0;pr<nprog;pr++){ int c3=(cms[pr]==3); int f=-1;
    if(!c3) for(int x=0;x<ng;x++) if(gm[x]==maps[pr] && !G[x].cm3) f=x;
    if(f<0){ f=ng++; G[f].n=0; G[f].cm3=c3; gm[f]=maps[pr]; }
    G[f].p[G[f].n]=pr; G[f].c[G[f].n]=coinsz(cms[pr],cfs[pr]); G[f].n++; }
  static uint64_t W8[8][NWU+8];
  for(uint64_t s=lo;s<hi;s++){
    G_seed=(uint32_t)s;
    if(kind<=2){ int l=(int)((s-lo)&7); if(l==0) gen8(kind,(uint32_t)s,W8); G_W=W8[l]; } else { gen_kind(kind,(uint32_t)s,W); G_W=W; }
    for(int x=0;x<ng;x++){
      G_map=gm[x]; G_stamp++;
      int d; int p2=kc(0,&d); if(p2<0) continue;
      for(int q=0;q<RLN[d];q++){ int r=RL[d][q]; G_root=r; walk(ROOT[r],0,0,&G[x]); }
    }
  }
  keylimit=MAXW; return G_nh;
}
