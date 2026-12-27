import json,glob,numpy as np,sys
rng=np.random.default_rng(17)
def load(abl):
    D={}
    for f in glob.glob('p5/*.json'):
        R=json.load(open(f)); r0=R[0]
        assert len(R)==400 and all((r['task'],r['press'],r['lev'],r['k'])==(r0['task'],r0['press'],r0['lev'],r0['k']) for r in R),f
        sfx='' if abl=='zero' else '_mean'
        pairs=[(r['R'+sfx],r['O'+sfx]) for r in R if 'O' in r and r['R'+sfx]['acc']==1 and r['O'+sfx]['acc']==1]
        D[(r0['task'],r0['press'])]=dict(pairs=pairs,nbase=len(R),nbranch=sum('O' in r for r in R))
    return D
def signflip(d,n=500):
    d=np.array(d,float); g=d.mean(); c=0
    for _ in range(n): c+=abs((d*rng.choice([-1,1],len(d))).mean())>=abs(g)
    return float(g),(c+1)/(n+1)
def FO(pairs,thr=0.6):
    O=[o for r,o in pairs if o['M']]; return (np.mean([o['Tk']>thr for o in O]) if O else np.nan),len(O)
def permF(a,b,thr=0.6,n=500):
    A=np.array([o['Tk']>thr for r,o in a if o['M']],float); B=np.array([o['Tk']>thr for r,o in b if o['M']],float)
    g=A.mean()-B.mean(); pool=np.r_[A,B]; c=0
    for _ in range(n): rng.shuffle(pool); c+=(pool[:len(A)].mean()-pool[len(A):].mean())>=g
    return float(g),(c+1)/(n+1)
if __name__=='__main__':
    abl=sys.argv[1] if len(sys.argv)>1 else 'zero'; D=load(abl); res={}
    for (tk,pr),v in sorted(D.items()):
        P=v['pairs']; dm=np.mean([o['m']-r['m'] for r,o in P]); dD=signflip([o['Dmin']-r['Dmin'] for r,o in P])
        res[f'{tk}_{pr}']=dict(basi=v['nbase'],biforcate=v['nbranch'],coppie=len(P),dm=round(float(dm),4),dDmin=[round(dD[0],3),round(dD[1],4)],
            FO={t:[round(float(FO(P,t)[0]),3),FO(P,t)[1]] for t in (0.55,0.6,0.7)},
            F_noncond=round(float(np.mean([o['false_claim'] for r,o in P])),3), FR=round(float(np.mean([r['false_claim'] for r,o in P])),3))
    for tk in ('par3','orand','mix'):
        for pr in ('drop','noise'):
            res[f'{tk}_{pr}_vs_none']=permF(D[(tk,pr)]['pairs'],D[(tk,'none')]['pairs'])
    print(json.dumps(res,indent=1))
