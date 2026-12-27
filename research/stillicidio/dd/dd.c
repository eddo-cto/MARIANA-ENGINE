// Test D-d: le classi N/R/S tornano indietro al crescere del guadagno con azzeramento o refrattarieta'?
// model 0: lambda=0, nessuna refrattarieta' (monotono, collaudo); 1: lambda=LAM con azzeramento; 2: lambda=0 con refrattarieta' di 1 passo
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 60
#define DEG 8
#define H 3
#define NK 9
#define R 200
typedef unsigned long long u64; static u64 rs; static double U(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
int par[N][DEG],del[N][DEG]; double w0,th=1.0,lam,h,kb; int model;
double KG[NK]={0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.1,1.2};
#define T 4000
unsigned char s[T][N]; double u[T][N];
void step(int t,double kap,unsigned char (*S)[N],double (*Uu)[N],double ur[][N][DEG],double ek[][N],int t0,unsigned char *force){
  for(int j=0;j<N;j++){
    double prev=(t>0)?Uu[t-1][j]:0; int ps=(t>0)?S[t-1][j]:0;
    double v=(model==1)?lam*prev*(1-ps):0;
    for(int d=0;d<DEG;d++){int i=par[j][d],ts=t-del[j][d]; if(ts<0)continue; double p=kap*w0; if(p>1)p=1; double x=ur?ur[t-t0][j][d]:U(); if(S[ts][i]&&x<p) v+=w0;}
    double e=ek?ek[t-t0][j]:U(); int fire=(v>=th-1e-12)||(e<h);
    if(model==2&&ps) fire=0;
    if(force&&force[j]) fire=1;
    Uu[t][j]=v; S[t][j]=fire;}
}
int main(int ac,char**av){ model=atoi(av[1]); lam=atof(av[2]); w0=atof(av[3]); h=atof(av[4]); kb=atof(av[5]); u64 seed=atoll(av[6]); int nctx=atoi(av[7]);
  rs=seed*2654435761ULL+99; for(int j=0;j<N;j++)for(int d=0;d<DEG;d++){int i;do{i=(int)(U()*N);}while(i==j);par[j][d]=i;del[j][d]=1+(int)(U()*2);}
  for(int t=0;t<T;t++) step(t,kb,s,u,NULL,NULL,0,NULL);
  long f=0; for(int t=T/10;t<T;t++)for(int j=0;j<N;j++)f+=s[t][j]; printf("RATE %.4f\n",f/(double)(N*(T-T/10)));
  static double ur[R][H+1][N][DEG], ek[R][H+1][N]; static unsigned char S2[T][N]; static double U2[T][N];
  for(int c=0;c<nctx;c++){
    int t0,n; do{t0=T/2+(int)(U()*(T/2-1)); n=(int)(U()*N);}while(!s[t0][n]);
    int ts0=t0-H;
    // C_H: nodi-tempo attivi in [t0-H,t0-1] con cammino temporale verso (n,t0) (memoria: anche (j,tau)->(j,tau+1) se model 1)
    static unsigned char reach[H+1][N]; for(int a=0;a<=H;a++)for(int j=0;j<N;j++)reach[a][j]=0; reach[H][n]=1;
    for(int a=H;a>=1;a--) for(int j=0;j<N;j++) if(reach[a][j]){ for(int d=0;d<DEG;d++){int b=a-del[j][d]; if(b>=0) reach[b][par[j][d]]=1;} if(model==1&&a>=1) reach[a-1][j]=1; }
    unsigned char inC[H][N]; int nc=0; for(int a=0;a<H;a++)for(int j=0;j<N;j++){inC[a][j]=reach[a][j]&&s[ts0+a][j]; nc+=inC[a][j];}
    for(int r=0;r<R;r++)for(int a=0;a<=H;a++)for(int j=0;j<N;j++){ek[r][a][j]=U(); for(int d=0;d<DEG;d++)ur[r][a][j][d]=U();}
    // risimulazione
    int out[2][NK][R];
    for(int set=0;set<2;set++) for(int k=0;k<NK;k++) for(int r=0;r<R;r++){
      for(int t=ts0-3;t<ts0;t++)for(int j=0;j<N;j++){S2[t][j]=s[t][j];U2[t][j]=u[t][j];}
      for(int a=0;a<=H;a++){ unsigned char fo[N]; for(int j=0;j<N;j++) fo[j]=(set==0&&a<H)?inC[a][j]:0;
        step(ts0+a,KG[k],S2,U2,ur[r],ek[r],ts0,fo); }
      out[set][k][r]=S2[t0][n]; }
    // statistiche
    printf("CTX %d",nc);
    for(int set=0;set<2;set++){ int rev=0,neg=0,minp=0; double pmax=0; int sigrev=0;
      for(int k=0;k<NK-1;k++){int dn=0,up=0; for(int r=0;r<R;r++){int d=out[set][k+1][r]-out[set][k][r]; if(d<0)dn++; if(d>0)up++;}
        neg+=dn; // test del segno esatto, unilaterale, p<0.001
        if(dn>up){ double p=0; int m=dn+up; // P(X>=dn) con X~Bin(m,1/2)
          double lc=0; for(int x=dn;x<=m;x++){ lc=lgamma(m+1)-lgamma(x+1)-lgamma(m-x+1)-m*log(2); p+=exp(lc);} if(p<0.001) sigrev=1; }
      }
      printf(" %d %d",neg,sigrev);}
    // classi con tau=0.9
    int cls[NK]; for(int k=0;k<NK;k++){ double pc=0,pe=0; for(int r=0;r<R;r++){pc+=out[0][k][r];pe+=out[1][k][r];} pc/=R;pe/=R; cls[k]=(pe>=0.9)?2:((pc>=0.9)?1:0);}
    int back=0; for(int k=0;k<NK-1;k++) if(cls[k+1]<cls[k]) back=1;
    printf(" %d ",back); for(int k=0;k<NK;k++)printf("%d",cls[k]); printf("\n");
  }
  return 0;}
