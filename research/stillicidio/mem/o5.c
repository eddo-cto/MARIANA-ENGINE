// Congettura O con memoria: lambda>0 e azzeramento (modello non monotono).
// Sufficienza con bit di trasmissione osservati; risimulazione dell'intera finestra sui nodi raggiungibili.
// Reti minimali per enumerazione esatta (minimalita' contro tutti i sottoinsiemi propri).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define N 60
#define DEG 8
#define H 3
#define MAXE 14
typedef unsigned long long u64; static u64 rs; static double U(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
int par[N][DEG],del[N][DEG]; double wmin=0.1; double w[N][DEG],w0=0.56,wmax=0.95,th=1.0,kap=0.5,lam=0.8,dl=0.001;
int T; unsigned char *s,*ext,*suc; float *wt,*uu;
#define S(t,i) s[(size_t)(t)*N+(i)]
#define E(t,i) ext[(size_t)(t)*N+(i)]
#define UU(t,i) uu[(size_t)(t)*N+(i)]
#define SU(t,j,d) suc[((size_t)(t)*N+(j))*DEG+(d)]
#define WT(t,j,d) wt[((size_t)(t)*N+(j))*DEG+(d)]
int t0g,ng; unsigned char reach[H+1][N]; int cn[64],ct[64],nc; int cidx[H][N];
int rep(u64 mask){ // risimula [t0-H, t0]
  static unsigned char ss[H+3][N]; static double u[H+3][N]; // indice a = tau-(t0-H)+2
  int b=t0g-H;
  for(int a=0;a<2;a++)for(int j=0;j<N;j++){ss[a][j]=S(b-2+a,j);u[a][j]=UU(b-2+a,j);}
  for(int a=2;a<H+3;a++){int tau=b+a-2;
    for(int j=0;j<N;j++){
      if(!reach[a-2][j]){ss[a][j]=S(tau,j);u[a][j]=UU(tau,j);continue;}
      double v=lam*u[a-1][j]*(1-ss[a-1][j]);
      for(int d=0;d<DEG;d++){int i=par[j][d],ts=tau-del[j][d]; int st; int aa=ts-b+2; st=(aa>=0)?ss[aa][i]:S(ts,i); if(st&&SU(tau,j,d)) v+=WT(tau,j,d);}
      int f=v>=th-1e-12;
      if(a-2<H){int k=cidx[a-2][j]; if(k>=0) f=(mask>>k)&1 ? 1 : f; else f=f||E(tau,j);} // C: esterno solo se forzato; altri: esterno osservato
      u[a][j]=v; ss[a][j]=f;}
  }
  return ss[H+2][ng];
}
int main(int ac,char**av){
  double eta=atof(av[1]),h=atof(av[2]); u64 gseed=atoll(av[3]),dseed=atoll(av[4]); T=atoi(av[5]); int nev=atoi(av[6]),mode=atoi(av[7]);
  if(ac>8) kap=atof(av[8]); if(ac>9) dl=atof(av[9]); const char*ldf=(ac>10)?av[10]:"-"; const char*svf=(ac>11)?av[11]:"-";
  rs=gseed*2654435761ULL+12345; for(int j=0;j<N;j++)for(int d=0;d<DEG;d++){int i;do{i=(int)(U()*N);}while(i==j);par[j][d]=i;del[j][d]=1+(int)(U()*2);w[j][d]=w0;}
  if(ldf[0]!='-'){FILE*F=fopen(ldf,"r"); for(int j=0;j<N;j++)for(int d=0;d<DEG;d++){double x; if(fscanf(F,"%lf",&x)!=1)return 3; w[j][d]=x;} fclose(F); dl=0;}
  rs=dseed*0x9E3779B97F4A7C15ULL+7;
  s=calloc((size_t)T*N,1);ext=calloc((size_t)T*N,1);suc=calloc((size_t)T*N*DEG,1);wt=malloc((size_t)T*N*DEG*4);uu=calloc((size_t)T*N,4);
  long fires=0; static double use[2][N][DEG];
  for(int t=0;t<T;t++){
    for(int j=0;j<N;j++){double v=(t>0)?lam*UU(t-1,j)*(1-S(t-1,j)):0;
      for(int d=0;d<DEG;d++){int i=par[j][d],ts=t-del[j][d]; WT(t,j,d)=w[j][d]; double p=kap*w[j][d]; if(p>1)p=1; int su=U()<p; SU(t,j,d)=su; if(ts>=0&&S(ts,i)&&su) v+=w[j][d];}
      int e=U()<h; E(t,j)=e; UU(t,j)=v; S(t,j)=(v>=th-1e-12)||e;}
    for(int j=0;j<N;j++){ if(S(t,j)&&t>=T/10)fires++;
      for(int d=0;d<DEG;d++){int i=par[j][d],ts=t-del[j][d]; int eff=(ts>=0&&S(ts,i)&&SU(t,j,d)&&S(t,j)&&!E(t,j));
        if(eff){ if(t<T/4)use[0][j][d]++; else if(t>=3*T/4)use[1][j][d]++; }
        if(eff&&eta>0){ double D=eta*(wmax-w[j][d]); double room=0; for(int d2=0;d2<DEG;d2++) if(d2!=d) room+=w[j][d2]-wmin;
          if(D>room) D=room; // trasferimento: gli altri canali cedono in proporzione al margine sopra wmin
          if(room>0){ for(int d2=0;d2<DEG;d2++) if(d2!=d) w[j][d2]-=D*(w[j][d2]-wmin)/room; w[j][d]+=D; } } }
      for(int d=0;d<DEG;d++) w[j][d]-=dl*(w[j][d]-w0); }
  }
  double ent[2]={0,0}; int ne[2]={0,0};
  for(int q=0;q<2;q++)for(int j=0;j<N;j++){double tot=0;for(int d=0;d<DEG;d++)tot+=use[q][j][d]; if(tot<20)continue; double H0=0;for(int d=0;d<DEG;d++){double p=use[q][j][d]/tot;if(p>0)H0-=p*log(p);} ent[q]+=H0;ne[q]++;}
  if(svf[0]!='-'){FILE*F=fopen(svf,"w"); for(int j=0;j<N;j++)for(int d=0;d<DEG;d++)fprintf(F,"%.6f\n",w[j][d]); fclose(F);}
  double wm=0,ws=0;for(int j=0;j<N;j++)for(int d=0;d<DEG;d++)wm+=w[j][d]; wm/=N*DEG; for(int j=0;j<N;j++)for(int d=0;d<DEG;d++)ws+=(w[j][d]-wm)*(w[j][d]-wm); ws=sqrt(ws/(N*DEG));
  printf("RATE %.5f WMEAN %.4f WSD %.4f ENT %.4f %.4f NE %d %d\n",fires/(double)((T-T/10)*N),wm,ws,ne[0]?ent[0]/ne[0]:NAN,ne[1]?ent[1]/ne[1]:NAN,ne[0],ne[1]);
  if(!mode) return 0;
  int got=0,tries=0; static unsigned char suf[1<<MAXE];
  while(got<nev&&tries<nev*200){tries++; int t0=3*T/4+(int)(U()*(T/4-1)); int n=(int)(U()*N); if(!S(t0,n)||E(t0,n))continue;
    t0g=t0;ng=n; memset(reach,0,sizeof reach); reach[H][n]=1;
    for(int a=H;a>=1;a--) for(int j=0;j<N;j++) if(reach[a][j]){ for(int d=0;d<DEG;d++){int b2=a-del[j][d]; if(b2>=0) reach[b2][par[j][d]]=1;} reach[a-1][j]=1; }
    nc=0; for(int a=0;a<H;a++)for(int j=0;j<N;j++){cidx[a][j]=-1; if(reach[a][j]&&S(t0-H+a,j)){ if(nc<64){cidx[a][j]=nc;cn[nc]=j;ct[nc]=a;} nc++; }}
    if(nc==0||nc>MAXE){ printf("EV %d -1 -1 -1\n",nc); got++; continue; }
    u64 full=1ULL<<nc; if(!rep(full-1)){ printf("EV %d -2 -1 -1\n",nc); got++; continue; } // N: C_H non sufficiente
    for(u64 m=0;m<full;m++) suf[m]=rep(m);
    int cnt=0; int sat=suf[0];
    for(u64 m=0;m<full;m++) if(suf[m]){int mn=1; for(u64 sub=(m-1)&m;;sub=(sub-1)&m){ if(sub!=m&&suf[sub]){mn=0;break;} if(sub==0)break;} cnt+=mn;}
    // non monotonia osservata: coppie S sufficiente, S unione {x} non sufficiente
    int nonmono=0; for(u64 m=0;m<full&&!nonmono;m++) if(suf[m]) for(int k=0;k<nc;k++) if(!(m>>k&1)&&!suf[m|(1ULL<<k)]){nonmono=1;break;}
    int md=0; for(int d=0;d<DEG;d++){int i=par[n][d],ts=t0-del[n][d]; if(ts>=0&&S(ts,i)&&SU(t0,n,d)) md++;}
    printf("EV %d %d %d %d %d\n",nc,cnt,sat,nonmono,md); got++;}
  return 0;}
