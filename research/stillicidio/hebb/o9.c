// Congetture O (opacita') ed E (radicamento). lambda=0, pesi sotto soglia, nessun azzeramento: monotono.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define N 60
#define DEG 8
#ifndef H
#define H 3
#endif
#define MAXC 64
typedef unsigned long long u64;
static u64 rs; static double U(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
int par[N][DEG],del[N][DEG]; double w[N][DEG],w0=0.55,wmax=0.95,th=1.0,kap=1.0;
int T; unsigned char *s,*ext,*suc; float *wt; // suc[t][j][d], wt[t][j][d]
#define S(t,i) s[(size_t)(t)*N+(i)]
#define E(t,i) ext[(size_t)(t)*N+(i)]
#define SU(t,j,d) suc[((size_t)(t)*N+(j))*DEG+(d)]
#define WT(t,j,d) wt[((size_t)(t)*N+(j))*DEG+(d)]
int cn[MAXC],ct[MAXC],nc; // C_H elements
int inC(int i,int t){for(int k=0;k<nc;k++)if(cn[k]==i&&ct[k]==t)return k;return -1;}
// replay: forced mask over C elements; returns whether (n,t0) fires
int rep(int n,int t0,u64 mask){
  // process C elements in time order; active[k]
  int act[MAXC];
  for(int tt=t0-H;tt<t0;tt++) for(int k=0;k<nc;k++) if(ct[k]==tt){
    if(mask>>k&1){act[k]=1;continue;}
    double v=0; int j=cn[k];
    for(int d=0;d<DEG;d++){int i=par[j][d],ts=tt-del[j][d]; int q=inC(i,ts); if(q>=0&&act[q]&&SU(tt,j,d)) v+=WT(tt,j,d);}
    act[k]=v>=th-1e-12;
  }
  double v=0; for(int d=0;d<DEG;d++){int i=par[n][d],ts=t0-del[n][d];int q=inC(i,ts); if(q>=0&&act[q]&&SU(t0,n,d)) v+=WT(t0,n,d);}
  return v>=th-1e-12;
}
u64 greedy(int n,int t0){ int o[MAXC]; for(int k=0;k<nc;k++)o[k]=k; for(int k=nc-1;k>0;k--){int r=(int)(U()*(k+1));int x=o[k];o[k]=o[r];o[r]=x;}
  u64 m=(nc==64)?~0ULL:((1ULL<<nc)-1); for(int k=0;k<nc;k++){u64 m2=m&~(1ULL<<o[k]); if(rep(n,t0,m2)) m=m2;} return m;}
int main(int ac,char**av){
  double eta=atof(av[1]),h=atof(av[2]); u64 gseed=atoll(av[3]),dseed=atoll(av[4]); T=atoi(av[5]); int nev=atoi(av[6]); int mode=atoi(av[7]); // mode0: solo tasso; 1: completo
  double dl=0.001; if(eta==0) dl=0; if(ac>8){w0=atof(av[8]);kap=atof(av[9]);} const char*ldf=(ac>10)?av[10]:"-"; const char*svf=(ac>11)?av[11]:"-"; if(ac>12) wmax=atof(av[12]); const char*cnf=(ac>13)?av[13]:"-";
  rs=gseed*2654435761ULL+12345; for(int j=0;j<N;j++)for(int d=0;d<DEG;d++){int i;do{i=(int)(U()*N);}while(i==j);par[j][d]=i;del[j][d]=1+(int)(U()*2);w[j][d]=w0;}
  if(ldf[0]!='-'){FILE*F=fopen(ldf,"r"); for(int j=0;j<N;j++)for(int d=0;d<DEG;d++){double x; if(fscanf(F,"%lf",&x)!=1)return 3; w[j][d]=x;} fclose(F);}
  rs=dseed*0x9E3779B97F4A7C15ULL+7;
  s=calloc((size_t)T*N,1);ext=calloc((size_t)T*N,1);suc=calloc((size_t)T*N*DEG,1);wt=malloc((size_t)T*N*DEG*sizeof(float));
  long fires=0; // channel use counts early/late
  static double use[2][N][DEG]; static double ceff[N][DEG],ccoa[N][DEG],cpre[N][DEG];
  for(int t=0;t<T;t++){
    for(int j=0;j<N;j++){double v=0; for(int d=0;d<DEG;d++){int i=par[j][d],ts=t-del[j][d]; WT(t,j,d)=w[j][d]; double p=kap*w[j][d]; if(p>1)p=1;
        int su=U()<p; SU(t,j,d)=su; if(ts>=0&&S(ts,i)&&su) v+=w[j][d];}
      int e=U()<h; E(t,j)=e; S(t,j)=(v>=th-1e-12)||e;}
    for(int j=0;j<N;j++){ if(S(t,j)&&t>=T/10)fires++;
      for(int d=0;d<DEG;d++){int i=par[j][d],ts=t-del[j][d]; int eff=(ts>=0&&S(ts,i)&&SU(t,j,d)&&S(t,j)&&!E(t,j)); if(t>=T/10){ ceff[j][d]+=eff; if(ts>=0&&S(ts,i)){cpre[j][d]+=1; if(S(t,j)&&!E(t,j)) ccoa[j][d]+=1;} }
        if(eff){ if(t<T/4)use[0][j][d]++; else if(t>=3*T/4)use[1][j][d]++; }
        w[j][d]+= eta*(wmax-w[j][d])*eff - dl*(w[j][d]-w0);}}
  }
  if(svf[0]!='-'){FILE*F=fopen(svf,"w"); for(int j=0;j<N;j++)for(int d=0;d<DEG;d++)fprintf(F,"%.6f\n",w[j][d]); fclose(F);}
  if(cnf[0]!='-'){FILE*F=fopen(cnf,"w"); for(int j=0;j<N;j++)for(int d=0;d<DEG;d++)fprintf(F,"%.0f %.0f %.0f\n",ceff[j][d],ccoa[j][d],cpre[j][d]); fclose(F);}
  double rate=fires/(double)((T-T/10)*N);
  double ent[2]={0,0}; int ne[2]={0,0};
  for(int q=0;q<2;q++)for(int j=0;j<N;j++){double tot=0;for(int d=0;d<DEG;d++)tot+=use[q][j][d]; if(tot<20)continue; double H0=0;for(int d=0;d<DEG;d++){double p=use[q][j][d]/tot;if(p>0)H0-=p*log(p);} ent[q]+=H0;ne[q]++;}
  double wm=0;for(int j=0;j<N;j++)for(int d=0;d<DEG;d++)wm+=w[j][d]; wm/=N*DEG;
  printf("RATE %.5f WMEAN %.4f ENT %.4f %.4f NE %d %d\n",rate,wm,ne[0]?ent[0]/ne[0]:NAN,ne[1]?ent[1]/ne[1]:NAN,ne[0],ne[1]);
  if(!mode) return 0;
  // eventi nell'ultimo quarto, senza impulso proprio
  int got=0,tries=0;
  while(got<nev&&tries<nev*200){tries++; int t0=3*T/4+(int)(U()*(T/4)); int n=(int)(U()*N); if(!S(t0,n)||E(t0,n))continue;
    // C_H: antenati attivi lungo canali riusciti
    nc=0; int stk[MAXC*4][2],sp=0; stk[sp][0]=n;stk[sp][1]=t0;sp++; int over=0;
    while(sp){sp--; int j=stk[sp][0],tt=stk[sp][1]; for(int d=0;d<DEG;d++){int i=par[j][d],ts=tt-del[j][d]; if(ts<t0-H)continue; if(!S(ts,i)||!SU(tt,j,d))continue; if(inC(i,ts)>=0)continue; if(nc>=MAXC){over=1;break;} cn[nc]=i;ct[nc]=ts;nc++; if(sp<MAXC*4-1){stk[sp][0]=i;stk[sp][1]=ts;sp++;}} if(over)break;}
    if(over||nc==0)continue;
    u64 a=greedy(n,t0),b=greedy(n,t0);
    int exact=-1; // enumerazione esatta dei minimi se nc<=14
    if(nc<=14){int cnt=0; u64 full=(1ULL<<nc); static unsigned char suf[1<<14]; for(u64 m=0;m<full;m++)suf[m]=rep(n,t0,m);
      for(u64 m=0;m<full;m++) if(suf[m]){int mn=1; for(int k=0;k<nc;k++) if((m>>k&1)&&suf[m&~(1ULL<<k)]){mn=0;break;} cnt+=mn;} exact=cnt;}
    int md=0; for(int d=0;d<DEG;d++){int i=par[n][d],ts=t0-del[n][d]; if(ts>=0&&S(ts,i)&&SU(t0,n,d)) md++;}
    printf("EV %d %d %d %d %d\n",nc,a!=b,exact,__builtin_popcountll(a),md);
    got++;}
  return 0;}
