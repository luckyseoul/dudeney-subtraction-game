/* print first gaps (as D/E/other letters) for given caps */
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
  for(int i=1;i<argc;i++){ int Y=atoi(argv[i]); long E=Y+1,D=Y+2,N=60*E; int *s=malloc(sizeof(int)*(N+1)); long last=0;
    printf("Y=%d: ",Y);
    for(long n=0;n<=N;n++){int cnt=0,w=0,lim=Y<n?Y:(int)n; for(int a=1;a<=lim;a++){int t=s[n-a]; if(t==0||t==a){cnt++;w=a;if(cnt>=2)break;}}
      s[n]=cnt==0?0:(cnt==1?w:-1);
      if(cnt==0&&n>0){long g=n-last; putchar(g==E?'E':g==D?'D':'?'); if(g!=E&&g!=D)printf("(%ld)",g); last=n;}}
    printf("\n"); free(s);}
}
