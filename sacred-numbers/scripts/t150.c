// T150 simulator: collision-count escape rules vs a coin. Build: gcc -O3 -o t150 t150.c -lm
// Usage: t150 NSIM seed pagestarts.txt out.bin   (writes NH*NSIM*4 doubles: S1 count, S2 gap CV, S3 first-half share, S4 page dispersion)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t nx(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=((a<<55)|(a>>9))^b^(b<<14);s[1]=(b<<36)|(b>>28);return r;}
static inline double un(void){return (nx()>>11)*(1.0/9007199254740992.0);}
#define N 12956
int isprime(int n){if(n<2)return 0;for(int d=2;d*d<=n;d++)if(n%d==0)return 0;return 1;}
int NP, pstart[200], pageof[N];
// hypothesis list: type 0 coin q; 1 Ck r global; 2 Ck r per page; 3 prime global; 4 prime per page; 5 prime(n+1) global; 6 prime(n+1) page
typedef struct{int type,k,r;} H;
H hs[400]; int NH=0;
int esc(H*h,int n,double u){
  switch(h->type){case 0:return u<0.19; case 1: case 2: return n%h->k==h->r; case 3: case 4: return isprime(n); default: return isprime(n+1);} /* amendment: n+1 prime, n from 1 (first version duplicated PRIME) */
}
int main(int argc,char**argv){
  int NSIM=atoi(argv[1]); s[0]=atoll(argv[2])*0x9E3779B97F4A7C15ULL+1; s[1]=0x1234567ULL^s[0];
  FILE*f=fopen(argv[3],"r"); NP=0; while(fscanf(f,"%d",&pstart[NP])==1)NP++; fclose(f); pstart[NP]=N;
  for(int p=0;p<NP;p++)for(int i=pstart[p];i<pstart[p+1];i++)pageof[i]=p;
  hs[NH++]=(H){0,0,0};
  for(int k=2;k<=13;k++)for(int r=0;r<k;r++){hs[NH++]=(H){1,k,r};}
  for(int k=2;k<=13;k++)for(int r=0;r<k;r++){hs[NH++]=(H){2,k,r};}
  hs[NH++]=(H){3,0,0};hs[NH++]=(H){4,0,0};hs[NH++]=(H){5,0,0};hs[NH++]=(H){6,0,0};
  fprintf(stderr,"NH %d\n",NH);
  FILE*o=fopen(argv[4],"wb"); double*buf=malloc(sizeof(double)*NH*4);
  static int G[N]; static int d[N]; static int pc[200];
  for(int it=0;it<NSIM;it++){
    for(int i=1;i<N;i++){int g=0; while(un()<1.0/29)g++; G[i]=g;}   // i=0 has no previous rune
    for(int h=0;h<NH;h++){
      int n=0,nd=0,lastp=-1;
      for(int p=0;p<NP;p++)pc[p]=0;
      for(int i=1;i<N;i++){ if(!G[i])continue;
        if(hs[h].type==2||hs[h].type==4||hs[h].type==6){ if(pageof[i]!=lastp){n=0;lastp=pageof[i];} }
        for(int g=0;g<G[i];g++){ n++; double u=un(); int nn=n;
          if(esc(&hs[h],nn,u)){d[nd++]=i;pc[pageof[i]]++;break;} } }
      double m=0,v=0; for(int a=1;a<nd;a++){double g=d[a]-d[a-1];m+=g;v+=g*g;} 
      double cv=0; if(nd>2){m/=(nd-1);v=v/(nd-1)-m*m;cv=sqrt(v>0?v:0)/m;}
      int fh=0; for(int a=0;a<nd;a++) if(d[a]<N/2)fh++;
      double pm=0,pv=0; for(int p=0;p<NP;p++){double x=pc[p]/(double)(pstart[p+1]-pstart[p]);} // placeholder
      // page dispersion: chi2-like var/mean of counts relative to expected by page length
      double chi=0; for(int p=0;p<NP;p++){double e=nd*(pstart[p+1]-pstart[p])/(double)N; if(e>0)chi+=(pc[p]-e)*(pc[p]-e)/e;}
      buf[h*4]=nd; buf[h*4+1]=cv; buf[h*4+2]=nd?fh/(double)nd:0; buf[h*4+3]=chi/(NP-1);
    }
    fwrite(buf,sizeof(double),NH*4,o);
  }
  fclose(o); return 0;}
