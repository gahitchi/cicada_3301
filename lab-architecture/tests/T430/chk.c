#include "mt.h"
int main(){uint32_t ss[2]={5,1033};for(int q=0;q<2;q++){uint32_t k=ss[q];init_by_array(&k,1);int p[12];for(int i=0;i<12;i++)p[i]=i;
 for(int i=11;i>0;i--){int j=randbelow(i+1);int x=p[i];p[i]=p[j];p[j]=x;}printf("%u",k);for(int i=0;i<12;i++)printf(" %d",p[i]);printf("\n");}return 0;}
