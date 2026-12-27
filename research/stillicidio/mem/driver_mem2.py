import subprocess,sys,json,numpy as np,os
from multiprocessing import Pool
STR=[(1,1),(2,2),(3,3),(4,4),(5,6),(7,14)]; NEV=400; H0=0.03; ETA=0.3
def run(eta,h,g,d,T,nev,mode,ld='-',sv='-'):
    out=subprocess.run(['./o5',str(eta),str(h),str(g),str(d),str(T),str(nev),str(mode),'0.5','0.001',ld,sv],capture_output=True,text=True).stdout.split('\n')
    r=out[0].split(); ev=[tuple(map(int,l.split()[1:])) for l in out[1:] if l.startswith('EV')]
    return dict(rate=float(r[1]),wsd=float(r[5]),ev=ev)
def calib(eta,g,tgt,seed,ld='-'):
    f=lambda h: run(eta,h,g,seed,10000,0,0,ld)['rate']-tgt
    a,b=0.03,0.035; fa,fb=f(a),f(b)
    for _ in range(3):
        if fb==fa: break
        c=b-fb*(b-a)/(fb-fa); c=min(max(c,0.0005),0.2); a,fa=b,fb; b,fb=c,f(c)
    return b,abs(fb)/tgt
def od_strat(EB,EA):
    EA=np.array([e for e in EA if e[1]>=1]); EB=np.array([e for e in EB if e[1]>=1]); tot=0;W=0
    for lo,hi in STR:
        ma=(EA[:,0]>=lo)&(EA[:,0]<=hi); mb=(EB[:,0]>=lo)&(EB[:,0]<=hi)
        if ma.sum()==0 or mb.sum()==0: continue
        tot+=ma.sum()*((EB[mb,1]>1).mean()-(EA[ma,1]>1).mean()); W+=ma.sum()
    return tot/W
def unit(args):
    g,kind,b=args
    tgt=run(0,H0,g,b+1,10000,0,0)['rate']; A=run(0,H0,g,b+2,40000,NEV,1)
    if kind=='null':
        hB,e=calib(0,g,tgt,b+3); B=run(0,hB,g,b+4,40000,NEV,1); return dict(A=A,B=B,err=e)
    wf=f'tmp/w2_{g}.txt'; xf=f'tmp/x2_{g}.txt'
    hC,eC=calib(ETA,g,tgt,b+3); C=run(ETA,hC,g,b+4,40000,NEV,1,'-',wf)
    w=np.loadtxt(wf); np.savetxt(xf,np.random.default_rng(g).permutation(w),fmt='%.6f')
    hX,eX=calib(0,g,tgt,b+5,xf); X=run(0,hX,g,b+6,40000,NEV,1,xf)
    return dict(A=A,C=C,X=X,err=max(eC,eX))
cat=lambda R,k: sum([r[k]['ev'] for r in R],[])
if __name__=='__main__':
    os.makedirs('tmp',exist_ok=True); mode=sys.argv[1]; NG=20
    with Pool(2) as P:
        if mode=='null':
            nd,st=int(sys.argv[2]),int(sys.argv[3]); res=[]
            for k in range(st,st+nd):
                R=P.map(unit,[(700000+k*NG+i,'null',7*(k*NG+i)) for i in range(NG)])
                res.append(dict(od=od_strat(cat(R,'B'),cat(R,'A')),err=max(r['err'] for r in R)))
            json.dump(res,open(f'null_{st}.json','w'))
        else:
            R=P.map(unit,[(17001+i,'main',13*i+9) for i in range(NG)]); json.dump(R,open('main_mem2.json','w'))
            rng=np.random.default_rng(1); bt=[]
            for _ in range(2000):
                ix=rng.integers(0,NG,NG); S=[R[i] for i in ix]; bt.append(od_strat(cat(S,'C'),cat(S,'X')))
            print(json.dumps(dict(CA=od_strat(cat(R,'C'),cat(R,'A')),XA=od_strat(cat(R,'X'),cat(R,'A')),CX=od_strat(cat(R,'C'),cat(R,'X')),CX_ic=list(np.percentile(bt,[2.5,97.5])),
              rates=[float(np.mean([r[k]['rate'] for r in R])) for k in 'ACX'],err=max(r['err'] for r in R),wsd=float(np.mean([r['C']['wsd'] for r in R])))))
