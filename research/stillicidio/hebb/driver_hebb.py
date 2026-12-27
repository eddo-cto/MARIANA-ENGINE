import subprocess,json,numpy as np,sys
from multiprocessing import Pool
sys.path.insert(0,'../rob'); from driver_rob import strat,boot
B='./o9'; W0,K,WM,H0,ETA,NEV=0.55,0.6,0.95,0.04,0.1,600
def run(eta,h,g,d,T,nev,mode,ld='-',sv='-',cn='-'):
    out=subprocess.run([B,str(eta),str(h),str(g),str(d),str(T),str(nev),str(mode),str(W0),str(K),ld,sv,str(WM),cn],capture_output=True,text=True).stdout.split('\n')
    r=out[0].split(); ev=[tuple(map(int,l.split()[1:])) for l in out[1:] if l.startswith('EV')]
    return dict(rate=float(r[1]),ev=ev)
def calib(eta,g,tgt,seed,ld='-'):
    f=lambda h: run(eta,h,g,seed,10000,0,0,ld)['rate']-tgt
    a,b=H0,0.8*H0; fa,fb=f(a),f(b)
    for _ in range(3):
        if fb==fa: break
        x=b-fb*(b-a)/(fb-fa); x=min(max(x,0.0005),0.3); a,fa=b,fb; b,fb=x,f(x)
    return b,abs(fb)/tgt
def rankassign(vals,score,rng):
    order=np.lexsort((rng.random(len(score)),score))  # crescente, pareggi casuali
    out=np.empty_like(vals); out[order]=np.sort(vals); return out
def unit(g):
    s=37*g; wf=f'tmp/w_{g}.txt'; cf=f'tmp/c_{g}.txt'
    tgt=run(0,H0,g,s+1,10000,0,0)['rate']
    hC,eC=calib(ETA,g,tgt,s+2); run(ETA,hC,g,s+3,40000,0,0,'-',wf,cf)
    w=np.loadtxt(wf); c=np.loadtxt(cf); rng=np.random.default_rng(g)
    arms={'F':w,'Cr':rankassign(w,c[:,0],rng),'Hb':rankassign(w,c[:,1],rng),'Pr':rankassign(w,c[:,2],rng),'X':rng.permutation(w),'X2':rng.permutation(w)}
    R={}; errs=[eC]
    for i,(nm,ww) in enumerate(arms.items()):
        f=f'tmp/{nm}_{g}.txt'; np.savetxt(f,ww,fmt='%.6f')
        hh,e=calib(0,g,tgt,s+10+i,f); R[nm]=run(0,hh,g,s+20+i,40000,NEV,1,f); errs.append(e)
    R['err']=max(errs); return R
if __name__=='__main__':
    G=[31001+i for i in range(40)]
    with Pool(2) as P: R=P.map(unit,G)
    json.dump(R,open('raw_hebb.json','w'))
    ok=[r for r in R if r['err']<=0.05]
    cat=lambda S,k: sum([s[k]['ev'] for s in S],[])
    out={'n_ok':len(ok),'errmax':max(r['err'] for r in R)}
    for a,b in [('Cr','Hb'),('F','X'),('Cr','X'),('Hb','X'),('Pr','X'),('F','Cr'),('X2','X')]:
        out[f'{a}-{b}']=[strat(cat(R,a),cat(R,b))]+boot(R,a,b)
    out['rates']={k:float(np.mean([r[k]['rate'] for r in R])) for k in ['F','Cr','Hb','Pr','X','X2']}
    print(json.dumps(out,indent=0))
