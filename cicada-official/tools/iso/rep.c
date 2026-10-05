#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef struct { uint64_t v; uint32_t pos; uint8_t f; } E;
static int cmp(const void*a,const void*b){const E*x=a,*y=b; if(x->v!=y->v) return x->v<y->v?-1:1; if(x->f!=y->f) return x->f-y->f; return x->pos<y->pos?-1:x->pos>y->pos;}
int main(int argc,char**argv){
  int nf=argc-1; unsigned char*buf[16]; size_t len[16]; size_t tot=0;
  for(int i=0;i<nf;i++){FILE*f=fopen(argv[i+1],"rb"); fseek(f,0,2); len[i]=ftell(f); rewind(f); buf[i]=malloc(len[i]); fread(buf[i],1,len[i],f); fclose(f); tot+=len[i]-7;}
  E*e=malloc(tot*sizeof(E)); size_t k=0;
  for(int i=0;i<nf;i++) for(size_t p=0;p+8<=len[i];p++){uint64_t v; memcpy(&v,buf[i]+p,8); e[k].v=v; e[k].pos=p; e[k].f=i; k++;}
  qsort(e,k,sizeof(E),cmp);
  for(size_t i=0;i+1<k;){ size_t j=i+1; while(j<k&&e[j].v==e[i].v) j++;
    if(j-i>1 && j-i<50){ for(size_t a=i;a<j;a++) for(size_t b=a+1;b<j;b++){
        int fa=e[a].f,fb=e[b].f; uint32_t pa=e[a].pos,pb=e[b].pos;
        // only report run starts
        if(pa>0&&pb>0&&buf[fa][pa-1]==buf[fb][pb-1]) continue;
        size_t L=8; while(pa+L<len[fa]&&pb+L<len[fb]&&buf[fa][pa+L]==buf[fb][pb+L]) L++;
        printf("%d %u %d %u %zu\n",fa,pa,fb,pb,L);} }
    else if(j-i>=50) printf("MANY %zu %d %u %016llx\n",j-i,e[i].f,e[i].pos,(unsigned long long)e[i].v);
    i=j;}
  return 0;}
