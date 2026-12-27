import subprocess,json,numpy as np,sys,os
from multiprocessing import Pool
STR=[(1,1),(2,2),(3,3),(4,4),(5,6),(7,14)]
COND={'k2H2':('o8_h2',0.55,0.6,0.95,0.04),'k2H3':('o8_h3',0.55,0.6,0.95,0.04),'k2H5':('o8_h5',0.55,0.6,0.95,0.04),
      'k3H2':('o8_h2',0.36,1.6,0.49,0.08),'k3H3':('o8_h3',0.36,1.6,0.49,0.08),'k3H5':('o8_h5',0.36,1.6,0.49,0.08)}
NEV=600; ETA=0.1
def run(c,eta,h,g,d,T,nev,mode,ld='-',sv='-'):
    b,w0,k,wm,_=COND[c]
    out=subprocess.run(['./'+b,str(eta),str(h),str(g),str(d),str(T),str(nev),str(mode),str(w0),str(k),ld,sv,str(wm)],capture_output=True,text=True).stdout.split('\n')
    r=out[0].split(); ev=[tuple(map(int,l.split()[1:])) for l in out[1:] if l.startswith('EV')]
    return dict(rate=float(r[1]),w=float(r[3]),ev=ev)
def calib(c,eta,g,tgt,seed,ld='-'):
    h0=COND[c][4]; f=lambda h: run(c,eta,h,g,seed,10000,0,0,ld)['rate']-tgt
    a,b=h0,0.8*h0; fa,fb=f(a),f(b)
    for _ in range(3):
        if fb==fa: break
        x=b-fb*(b-a)/(fb-fa); x=min(max(x,0.0005),0.3); a,fa=b,fb; b,fb=x,f(x)
    return b,abs(fb)/tgt
def unit(args):
    c,g=args; s=31*g; h0=COND[c][4]; wf=f'tmp/w_{c}_{g}.txt'
    tgt=run(c,0,h0,g,s+1,10000,0,0)['rate']
    hC,eC=calib(c,ETA,g,tgt,s+2); run(c,ETA,hC,g,s+3,40000,0,0,'-',wf)
    w=np.loadtxt(wf); R={}; errs=[eC]
    for nm,seed in [('X',1),('X2',2)]:
        xf=f'tmp/{nm}_{c}_{g}.txt'; np.savetxt(xf,np.random.default_rng(1000*g+seed).permutation(w),fmt='%.6f')
        hh,e=calib(c,0,g,tgt,s+4+seed,xf); R[nm]=run(c,0,hh,g,s+7+seed,40000,NEV,1,xf); errs.append(e)
    hF,eF=calib(c,0,g,tgt,s+10,wf); R['F']=run(c,0,hF,g,s+11,40000,NEV,1,wf); errs.append(eF)
    R['err']=max(errs); R['wsd']=float(w.std()); return R
def strat(EB,EA):
    EA=np.array([e for e in EA if e[2]>=0]); EB=np.array([e for e in EB if e[2]>=0]); tot=0;W=0
    for lo,hi in STR:
        ma=(EA[:,0]>=lo)&(EA[:,0]<=hi); mb=(EB[:,0]>=lo)&(EB[:,0]<=hi)
        if ma.sum()==0 or mb.sum()==0: continue
        tot+=ma.sum()*((EB[mb,2]>1).mean()-(EA[ma,2]>1).mean()); W+=ma.sum()
    return tot/W
def boot(R,b,a,n=2000):
    rng=np.random.default_rng(7); v=[]
    for _ in range(n):
        ix=rng.integers(0,len(R),len(R)); S=[R[i] for i in ix]
        v.append(strat(sum([s[b]['ev'] for s in S],[]),sum([s[a]['ev'] for s in S],[])))
    return [float(x) for x in np.percentile(v,[2.5,97.5])]
if __name__=='__main__':
    c=sys.argv[1]; NG=40; G=[21000+100*list(COND).index(c)+i for i in range(NG)]
    with Pool(2) as P: R=P.map(unit,[(c,g) for g in G])
    json.dump(R,open(f'raw_{c}.json','w'))
    cat=lambda k: sum([r[k]['ev'] for r in R],[])
    allev=cat('F')+cat('X'); excl=float(np.mean([e[2]<0 for e in allev]))
    out=dict(cond=c,FX=strat(cat('F'),cat('X')),FX_ic=boot(R,'F','X'),placebo=strat(cat('X2'),cat('X')),placebo_ic=boot(R,'X2','X'),
             rates=[float(np.mean([r[k]['rate'] for r in R])) for k in ('F','X','X2')],errmax=max(r['err'] for r in R),n_err5=sum(r['err']>0.05 for r in R),wsd=float(np.mean([r['wsd'] for r in R])),excl=excl)
    print(json.dumps(out))
