#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); fseek(f,0,2); long N=ftell(f); fseek(f,0,0);
  unsigned char*d=malloc(N); fread(d,1,N,f); fclose(f);
  long U=64167; /* used region end */
  FILE*o=fopen(argv[2],"w");
  /* 1. blocks of 1 MiB and the used 64167 region */
  long B=1<<20;
  for(long s=0;s<N;s+=B){ long e=s+B<N?s+B:N; long c[256]={0}; long ones=0; long run=1,best=1,bpos=s; double sum=0;
    for(long i=s;i<e;i++){c[d[i]]++; ones+=__builtin_popcount(d[i]); sum+=d[i]; if(i>s&&d[i]==d[i-1]){run++; if(run>best){best=run;bpos=i-run+1;}} else run=1;}
    double E=(double)(e-s)/256, chi=0; long mn=1L<<40,mx=0; for(int k=0;k<256;k++){chi+=(c[k]-E)*(c[k]-E)/E; if(c[k]<mn)mn=c[k]; if(c[k]>mx)mx=c[k];}
    fprintf(o,"BLOCK %ld %ld chi %.1f min %ld max %ld mean %.4f ones %ld bits %ld run %ld at %ld\n",s,e,chi,mn,mx,sum/(e-s),ones,(e-s)*8,best,bpos);}
  /* regions used vs unused */
  long R[2][2]={{0,U},{U,N}};
  for(int r=0;r<2;r++){ long c[256]={0}; for(long i=R[r][0];i<R[r][1];i++)c[d[i]]++; fprintf(o,"HIST %d",r); for(int k=0;k<256;k++)fprintf(o," %ld",c[k]); fprintf(o,"\n");}
  /* 2. lag equalities over unused region */
  int lags[]={1,2,3,4,5,6,7,8,11,13,16,29,31,32,64,65,128,256,512,761,1033,2048,3301,4096,58017,64167,1183811,3992970};
  for(int li=0;li<(int)(sizeof lags/sizeof*lags);li++){int L=lags[li]; long eq=0,xs=0; for(long i=U;i+L<N;i++){eq+=d[i]==d[i+L];} fprintf(o,"LAG %d eq %ld of %ld\n",L,eq,N-U-L);}
  for(int L=1;L<=4096;L++){long eq=0; for(long i=U;i+L<N;i+=1)eq+=d[i]==d[i+L]; fprintf(o,"LAGALL %d %ld %ld\n",L,eq,N-U-L);}
  /* 3. column structure: offset mod k, chi over columns of mean */
  int ks[]={2,3,4,5,8,13,16,29,32,64,65,128,256,512,1024,2048,4096,1033,3301};
  for(int ki=0;ki<(int)(sizeof ks/sizeof*ks);ki++){int k=ks[ki]; long *c=calloc((long)k*256,sizeof(long)); for(long i=U;i<N;i++)c[(i%k)*256+d[i]]++;
    double chi=0; long n=N-U; for(int col=0;col<k;col++){ long tot=0; for(int v=0;v<256;v++)tot+=c[col*256+v]; double E=(double)tot/256; for(int v=0;v<256;v++)chi+=(c[col*256+v]-E)*(c[col*256+v]-E)/E;}
    fprintf(o,"COL %d chi %.1f cells %d\n",k,chi,k*256); free(c);}
  /* 4. palindromes: expand around centres, whole file */
  long bestL=0,bestP=0; long cntL[64]={0};
  for(long c=0;c<N;c++){ long a=c,b=c; while(a>0&&b<N-1&&d[a-1]==d[b+1]){a--;b++;} long L=b-a+1; if(L<64)cntL[L]++; if(L>bestL){bestL=L;bestP=a;}
    a=c;b=c+1; if(b<N&&d[a]==d[b]){ while(a>0&&b<N-1&&d[a-1]==d[b+1]){a--;b++;} L=b-a+1; if(L<64)cntL[L]++; if(L>bestL){bestL=L;bestP=a;} } }
  fprintf(o,"PAL best %ld at %ld\n",bestL,bestP); fprintf(o,"PALCOUNT"); for(int i=1;i<20;i++)fprintf(o," %d:%ld",i,cntL[i]); fprintf(o,"\n");
  /* top palindromes list >= bestL-2 */
  for(long c=0;c<N;c++){ long a=c,b=c; while(a>0&&b<N-1&&d[a-1]==d[b+1]){a--;b++;} if(b-a+1>=9)fprintf(o,"PALHIT %ld %ld\n",a,b-a+1);
    a=c;b=c+1; if(b<N&&d[a]==d[b]){ while(a>0&&b<N-1&&d[a-1]==d[b+1]){a--;b++;} if(b-a+1>=10)fprintf(o,"PALHIT %ld %ld\n",a,b-a+1);} }
  /* 5. primes: sieve positions; bytes at prime offsets (0-based and 1-based) */
  unsigned char*comp=calloc(N+2,1); comp[0]=comp[1]=1; for(long i=2;i*i<=N+1;i++) if(!comp[i]) for(long j=i*i;j<=N+1;j+=i)comp[j]=1;
  for(int base=0;base<2;base++){ long c[256]={0}, n=0, ones=0; for(long p=2;p<=N;p++) if(!comp[p]){ long idx=p-base; if(idx<0||idx>=N)continue; if(idx<U) continue; c[d[idx]]++; n++; ones+=__builtin_popcount(d[idx]);} 
    double E=(double)n/256,chi=0; for(int v=0;v<256;v++)chi+=(c[v]-E)*(c[v]-E)/E; fprintf(o,"PRIMEPOS base%d n %ld chi %.1f ones %ld bits %ld zerobytes %ld ffbytes %ld\n",base,n,chi,ones,n*8,c[0],c[255]);}
  /* control: positions p+1 for primes (shifted) */
  { long c[256]={0},n=0; for(long p=2;p<N-1;p++) if(!comp[p]&&p>=U){c[d[p+1]]++;n++;} double E=(double)n/256,chi=0; for(int v=0;v<256;v++)chi+=(c[v]-E)*(c[v]-E)/E; fprintf(o,"PRIMEPOS shift+1 n %ld chi %.1f\n",n,chi);}
  /* ones total, longest bit runs */
  long ones=0; long r0=0,r1=0,b0=0,b1=0,p0=0,p1=0; for(long i=0;i<N;i++){ones+=__builtin_popcount(d[i]); for(int k=7;k>=0;k--){int bit=(d[i]>>k)&1; if(bit){r1++;r0=0; if(r1>b1){b1=r1;p1=i;}} else {r0++;r1=0; if(r0>b0){b0=r0;p0=i;}}}}
  fprintf(o,"BITS ones %ld of %ld; longest 0-run %ld ends byte %ld; longest 1-run %ld ends byte %ld\n",ones,N*8,b0,p0,b1,p1);
  /* longest printable ascii run outside used region, and count of runs>=8 */
  long run=0,bestA=0,bpA=0,n8=0; for(long i=U;i<N;i++){ if(d[i]>=32&&d[i]<127){run++; if(run==8)n8++; if(run>bestA){bestA=run;bpA=i-run+1;}} else run=0;}
  fprintf(o,"ASCII longest %ld at %ld; runs>=8 %ld\n",bestA,bpA,n8);
  fclose(o); return 0;}
