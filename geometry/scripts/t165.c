#include "/mnt/project-files/book-seeded-prng/scripts/bsp.c"
/* keys for one line: nkeys keys from W; if cm3, a coin float follows every key call */
int line_keys(int map, int cf, int cm3, const uint64_t* W, int nk, int* out){
  int pos=0;
  for(int j=0;j<nk;j++){ int k; pos=keycall(map,W,pos,&k); if(pos<0) return j; out[j]=k; if(cm3){ coincall(cf,W,&pos); } }
  return nk;
}
