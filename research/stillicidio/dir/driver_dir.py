import sys,json,numpy as np
sys.path.insert(0,'../sim')
import driver_oe as D
from multiprocessing import Pool
D.B='./o'; NEV=800; KC=0.681
def calib(eta,g,target,seed,kap):
    f=lambda h: D.run(eta,h,g,seed,10000,0,0,kap)['rate']-target
    a,b=0.04,0.03; fa,fb=f(a),f(b)
    for _ in range(3):
        if fb==fa: break
        c=b-fb*(b-a)/(fb-fa); c=min(max(c,0.0005),0.2); a,fa=b,fb; b,fb=c,f(c)
    return b, abs(fb)/target
D.calib=calib
def pair(args):
    g,etaB,kapB,base=args
    tgt=D.run(0,0.04,g,base+3,10000,0,0)['rate']
    hA,eA=D.calib(0,g,tgt,base+4,KC);   A=D.run(0,hA,g,base+1,40000,NEV,1,KC)
    hB,eB=D.calib(etaB,g,tgt,base+5,kapB); Bv=D.run(etaB,hB,g,base+2,40000,NEV,1,kapB)
    return A,Bv,hB,max(eA,eB)
if __name__=='__main__':
    mode=sys.argv[1]; NG=20
    with Pool(2) as P:
        if mode=='null':
            nd,st=int(sys.argv[2]),int(sys.argv[3]); res=[]
            for k in range(st,st+nd):
                res.append(D.stat(P.map(pair,[(500000+k*NG+i,0,KC,7*(k*NG+i)) for i in range(NG)])))
            json.dump(res,open(f'null_{st}.json','w'))
        else:
            pr=P.map(pair,[(9001+i,0.1,0.6,13*i+9) for i in range(NG)]); o=D.stat(pr); print(json.dumps(o))
