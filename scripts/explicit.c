/* explicit (heap, banned move) game, independent of recurrence (3) */
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){ for(int i=1;i<argc;i++){int Y=atoi(argv[i]); long N=12L*(Y+2);
  char *lose=calloc((N+1)*(Y+1),1);
  for(long n=0;n<=N;n++) for(int b=0;b<=Y;b++){int win=0; for(int a=1;a<=Y&&a<=n;a++) if(a!=b&&lose[(n-a)*(Y+1)+a]){win=1;break;} lose[n*(Y+1)+b]=!win;}
  printf("Y=%d pearls:",Y); for(long n=0;n<=N;n++) if(lose[n*(Y+1)]) printf(" %ld",n); printf("\n"); free(lose);} }
