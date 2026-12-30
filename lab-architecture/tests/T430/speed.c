// timing: CPython random.seed(n) (init_by_array) + random.shuffle of n_words + trigram score of undone order
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <time.h>
static uint32_t mt[624]; static int mti;
static void init_genrand(uint32_t s){mt[0]=s;for(int i=1;i<624;i++)mt[i]=1812433253u*(mt[i-1]^(mt[i-1]>>30))+i;mti=624;}
static void init_by_array(uint32_t*k,int kl){init_genrand(19650218u);int i=1,j=0;for(int c=624>kl?624:kl;c;c--){mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1664525u))+k[j]+j;i++;j++;if(i>=624){mt[0]=mt[623];i=1;}if(j>=kl)j=0;}
 for(int c=623;c;c--){mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1566083941u))-i;i++;if(i>=624){mt[0]=mt[623];i=1;}}mt[0]=0x80000000u;mti=624;}
static uint32_t gen(void){uint32_t y;if(mti>=624){int k;for(k=0;k<624;k++){y=(mt[k]&0x80000000u)|(mt[(k+1)%624]&0x7fffffffu);mt[k]=mt[(k+397)%624]^(y>>1)^((y&1)?0x9908b0dfu:0);}mti=0;}
 y=mt[mti++];y^=y>>11;y^=(y<<7)&0x9d2c5680u;y^=(y<<15)&0xefc60000u;y^=y>>18;return y;}
static int bl(uint32_t n){int b=0;while(n){b++;n>>=1;}return b;}
static uint32_t randbelow(uint32_t n){int k=bl(n);uint32_t r;do{r=gen()>>(32-k);}while(r>=n);return r;}
int main(int argc,char**argv){int N=atoi(argv[1]);long S=atol(argv[2]);int L[3000],perm[3000];float lp[14][14][14];
 for(int i=0;i<N;i++)L[i]=1+rand()%13; for(int a=0;a<14;a++)for(int b=0;b<14;b++)for(int c=0;c<14;c++)lp[a][b][c]=-(float)(rand()%100)/30;
 clock_t t=clock();float best=-1e9;
 for(long s=0;s<S;s++){uint32_t k=(uint32_t)s;init_by_array(&k,1);for(int i=0;i<N;i++)perm[i]=i;
  for(int i=N-1;i>0;i--){int j=randbelow(i+1);int x=perm[i];perm[i]=perm[j];perm[j]=x;}
  // printed[i]=orig[perm[i]] -> orig order: o[perm[i]]=L[i]
  static int o[3000];for(int i=0;i<N;i++)o[perm[i]]=L[i];float sc=0;for(int i=2;i<N;i++)sc+=lp[o[i-2]][o[i-1]][o[i]];if(sc>best)best=sc;}
 double sec=(double)(clock()-t)/CLOCKS_PER_SEC;printf("N=%d seeds=%ld sec=%.2f us/seed=%.2f best=%f\n",N,S,sec,sec*1e6/S,best);}
