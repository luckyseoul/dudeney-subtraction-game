/* Note III sweep: s[n]=0 if W(n) empty, a if W(n)={a}, -1 if |W(n)|>=2 */
#include <stdio.h>
#include <stdlib.h>
static int v2(long n){int c=0;while(n%2==0){n/=2;c++;}return c;}
static long *pe; static int np;
static void run(int Y,long N,int *s){
  np=0;
  for(long n=0;n<=N;n++){
    int cnt=0,w=0; int lim = Y< n? Y:(int)n;
    for(int a=1;a<=lim;a++){int t=s[n-a]; if(t==0||t==a){cnt++;w=a; if(cnt>=2)break;}}
    s[n]= cnt==0?0:(cnt==1?w:-1);
    if(cnt==0) pe[np++]=n;
  }
}
int main(int argc,char**argv){
  setvbuf(stdout,NULL,_IONBF,0); int Ymax=atoi(argv[1]), blocks=atoi(argv[2]);
  int *s=malloc(sizeof(int)*(long)(blocks+3)*(Ymax+3)*2); pe=malloc(sizeof(long)*(long)(blocks+3)*(Ymax+3)*2);
  int mism=0;
  for(int Y=1;Y<=Ymax;Y++){
    long E=Y+1, N=blocks*E;
    run(Y,N,s);
    int allE = (np==blocks+1);
    for(int i=0;i<np;i++) if(pe[i]!=i*E) allE=0;
    int pred = (v2(E)%2==0);
    if(allE!=pred){mism++; printf("mismatch Y=%d np=%d first gaps %ld %ld\n",Y,np,np>1?pe[1]:-1,np>2?pe[2]-pe[1]:-1);}
  }
  printf("Ymax=%d blocks=%d mismatches=%d\n",Ymax,blocks,mism);
  /* long-period family */
  int kmax=argc>3?atoi(argv[3]):6; for(int k=2;k<=kmax;k++){
    long E=1L<<(2*k+1), D=E+1; int Y=E-1; int reps=3;
    long N=reps*(k*E+D)+2*D;
    int *s2=malloc(sizeof(int)*(N+1)); long *keep=pe; pe=malloc(sizeof(long)*(N+1));
    run(Y,N,s2);
    int ok=1; long pos=0; int idx=0;
    for(int r=0;r<reps && ok;r++){ long seq[64]; int L=0; seq[L++]=D; for(int j=0;j<k;j++) seq[L++]=E;
      for(int j=0;j<L;j++){ if(idx+1>=np||pe[idx+1]-pe[idx]!=seq[j]){ok=0;break;} idx++; } }
    printf("k=%d Y=%d pattern (D E^k)^%d %s; first pearls:",k,Y,reps,ok?"OK":"FAIL");
    for(int i=0;i<6&&i<np;i++)printf(" %ld",pe[i]); printf("\n");
    free(s2); free(pe); pe=keep;
  }
  return 0;
}
