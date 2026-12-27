import subprocess,json,numpy as np,os,sys
from multiprocessing import Pool
STR=[(1,1),(2,2),(3,3),(4,4),(5,6),(7,64)]
def run(eta,h,g,d,T,nev,mode,ld='-',sv='-'):
    out=subprocess.run(['nice','-n','10','./o4',str(eta),str(h),str(g),str(d),str(T),str(nev),str(mode),'0.55','0.6',ld,sv],capture_output=True,text=True).stdout.split('\n')
    r=out[0].split(); ev=[tuple(map(int,l.split()[1:])) for l in out[1:] if l.startswith('EV')]
    return dict(rate=float(r[1]),w=float(r[3]),ev=ev)
def calib(eta,g,tgt,seed,ld='-'):
    f=lambda h: run(eta,h,g,seed,10000,0,0,ld)['rate']-tgt
    a,b=0.04,0.03; fa,fb=f(a),f(b)
    for _ in range(3):
        if fb==fa: break
        c=b-fb*(b-a)/(fb-fa); c=min(max(c,0.0005),0.2); a,fa=b,fb; b,fb=c,f(c)
    return b,abs(fb)/tgt
def one(g):
    b=17*g; wf=f'w_{g}.txt'; xf=f'x_{g}.txt'
    tgt=run(0,0.04,g,b+1,10000,0,0)['rate']
    A=run(0,0.04,g,b+2,40000,800,1)
    hC,eC=calib(0.1,g,tgt,b+3); C=run(0.1,hC,g,b+4,40000,800,1,'-',wf)
    w=np.loadtxt(wf); rng=np.random.default_rng(g); np.savetxt(xf,rng.permutation(w),fmt='%.6f')
    hF,eF=calib(0,g,tgt,b+5,wf); F=run(0,hF,g,b+6,40000,800,1,wf)
    hX,eX=calib(0,g,tgt,b+7,xf); X=run(0,hX,g,b+8,40000,800,1,xf)
    return dict(A=A,C=C,F=F,X=X,err=max(eC,eF,eX),wsd=float(w.std()))
def od(ev,sel=None):
    e=np.array(ev); e=e[e[:,2]>=0]
    if sel is not None: e=e[sel(e)]
    return e
def strat_diff(EB,EA,val):
    tot=0;W=0
    for lo,hi in STR:
        ma=(EA[:,0]>=lo)&(EA[:,0]<=hi); mb=(EB[:,0]>=lo)&(EB[:,0]<=hi)
        if ma.sum()==0 or mb.sum()==0: continue
        tot+=ma.sum()*(val(EB[mb])-val(EA[ma])); W+=ma.sum()
    return tot/W
if __name__=='__main__':
    G=list(range(11001,11021))
    with Pool(2) as P: R=P.map(one,G)
    json.dump(R,open('esplora.json','w'))
