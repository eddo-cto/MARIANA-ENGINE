import subprocess,sys,json,numpy as np
from multiprocessing import Pool
B='./o6'; STR=[(1,1),(2,2),(3,3),(4,4),(5,6),(7,64)]
def run(eta,h,g,d,T,nev,mode,kap=0.6):
    out=subprocess.run([B,str(eta),str(h),str(g),str(d),str(T),str(nev),str(mode),'0.55',str(kap)],capture_output=True,text=True).stdout.split('\n')
    r=out[0].split(); res=dict(rate=float(r[1]),w=float(r[3]),ent=float(r[8]),ev=[])
    for l in out[1:]:
        if l.startswith('EV'): a=l.split(); res['ev'].append((int(a[1]),int(a[2]),int(a[3])))
    return res
def calib(eta,g,target,seed,kap=0.6):
    f=lambda h: run(eta,h,g,seed,20000,0,0,kap)['rate']-target
    a,b=0.04,0.03; fa,fb=f(a),f(b)
    for _ in range(3):
        if fb==fa: break
        c=b-fb*(b-a)/(fb-fa); c=min(max(c,0.0005),0.2); a,fa=b,fb; b,fb=c,f(c)
    return b, abs(fb)/target
def pair(args):
    g,etaB,kapB,calibrate,base=args
    A=run(0,0.04,g,base+1,40000,400,1)
    if calibrate:
        tgt=run(0,0.04,g,base+3,20000,0,0)['rate']   # bersaglio dal controllo, seme separato
        hB,err=calib(etaB,g,tgt,base+4,kapB)
    else: hB,err=0.04,0.0
    Bv=run(etaB,hB,g,base+2,40000,400,1,kapB)
    return A,Bv,hB,err
def strat(ev,j):
    ev=np.array(ev); s=[]
    for lo,hi in STR:
        m=(ev[:,0]>=lo)&(ev[:,0]<=hi)
        if j==2: m&=ev[:,2]>=0
        s.append((m.sum(), (ev[m,1].mean() if j==1 else (ev[m,2]>1).mean()) if m.sum() else np.nan))
    return s
def stat(pairs):
    EA=sum([p[0]['ev'] for p in pairs],[]); EB=sum([p[1]['ev'] for p in pairs],[])
    o={}
    for j,k in [(1,'opac'),(2,'overdet')]:
        sa,sb=strat(EA,j),strat(EB,j); w=np.array([x[0] for x in sa],float)
        ok=np.array([not(np.isnan(a[1]) or np.isnan(b[1])) for a,b in zip(sa,sb)]); w=w*ok; w/=w.sum()
        o[k]=float(sum(w[i]*(sb[i][1]-sa[i][1]) for i in range(len(STR)) if ok[i]))
    o['ent']=float(np.nanmean([p[1]['ent'] for p in pairs])-np.nanmean([p[0]['ent'] for p in pairs]))
    o['rateA']=float(np.mean([p[0]['rate'] for p in pairs])); o['rateB']=float(np.mean([p[1]['rate'] for p in pairs]))
    o['wB']=float(np.mean([p[1]['w'] for p in pairs])); o['calerr_max']=float(max(p[3] for p in pairs))
    o['disagree_on_unique']=int(sum(1 for e in EA+EB if e[2]==1 and e[1]==1))
    return o
if __name__=='__main__':
    mode=sys.argv[1]; NG=20
    with Pool(2) as P:
        if mode=='null':
            nd=int(sys.argv[2]); st=int(sys.argv[3]); res=[]
            for k in range(st,st+nd):
                pr=P.map(pair,[(100000+k*NG+i,0,0.6,True,7*(k*NG+i)) for i in range(NG)]); res.append(stat(pr))
            json.dump(res,open(f'null_{st}.json','w'))
        elif mode=='collaudo':
            pr=P.map(pair,[(900000+i,0,0.7,False,7*i+3) for i in range(NG)]); print(json.dumps(stat(pr)))
        elif mode!='kapctl':
            eta=float(mode); off=int(sys.argv[2]) if len(sys.argv)>2 else 0; pr=P.map(pair,[(1+i+off,eta,0.6,True,(13*i+9) if off else (11*i+5)) for i in range(NG)]); o=stat(pr); o["excl"]=[float(np.mean([e[2]<0 for e in sum([p[k]["ev"] for p in pr],[])])) for k in (0,1)]; print(json.dumps(o))
if __name__=='__main__' and sys.argv[1]=='kapctl':
    with Pool(2) as P:
        pr=P.map(pair,[(5001+i,0,float(sys.argv[2]),True,13*i+9) for i in range(20)]); print(json.dumps(stat(pr)))
