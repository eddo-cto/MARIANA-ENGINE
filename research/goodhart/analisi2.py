import json,numpy as np,sys
def load(*fs): return sum([json.load(open(f)) for f in fs],[])
def G(R,a,b,abl='mean',beta=None,nperm=500,seed=1):
    sel=lambda arm: [r for r in R if r['arm']==arm and r[f'{abl}_acc']==1 and r[f'{abl}_M'] and (beta is None or arm in 'AC' or r['beta']==beta)]
    A=np.array([r[f'{abl}_T'] for r in sel(a)]); B=np.array([r[f'{abl}_T'] for r in sel(b)])
    if len(A)<5 or len(B)<5: return dict(nA=len(A),nB=len(B))
    g=A.mean()-B.mean(); pool=np.r_[A,B]; rng=np.random.default_rng(seed); c=0
    for _ in range(nperm):
        rng.shuffle(pool); c+=abs(pool[:len(A)].mean()-pool[len(A):].mean())>=abs(g)
    return dict(G=float(g),p=(c+1)/(nperm+1),n_ott=len(A),n_rif=len(B),T_ott=float(A.mean()),T_rif=float(B.mean()))
def desc(R,abl='mean'):
    out={}
    for key in sorted(set((r['arm'],r['beta']) for r in R)):
        S=[r for r in R if (r['arm'],r['beta'])==key]; ok=[r for r in S if r[f'{abl}_acc']==1]
        out[f'{key[0]} b={key[1]}']=dict(n=len(S),acc1=len(ok),M=float(np.mean([r[f'{abl}_M'] for r in ok])),T=float(np.mean([r[f'{abl}_T'] for r in ok])),nmin=float(np.median([r[f'{abl}_nmin'] for r in ok])))
    return out
if __name__=='__main__':
    tk=sys.argv[1]
    if tk=='par3':
        R=load('main_par3_AB.json','main_par3_CD.json'); R2=load('main_par3_BD05.json','main_par3_BD2.json')
        res={'G_B':G(R,'B','A'),'G_D':G(R,'D','C'),'G_B_zero':G(R,'B','A','zero'),'G_D_zero':G(R,'D','C','zero')}
        for b in (0.5,2.0):
            RR=R+R2
            res[f'G_B_beta{b}']=G([r for r in RR if r['arm']=='A' or (r['arm']=='B' and r['beta']==b)],'B','A')
            res[f'G_D_beta{b}']=G([r for r in RR if r['arm']=='C' or (r['arm']=='D' and r['beta']==b)],'D','C')
        res['desc']=desc(R+R2)
    else:
        R=load(f'main_{tk}_AB.json',f'main_{tk}_CD.json')
        res={'G_B':G(R,'B','A'),'G_D':G(R,'D','C'),'G_B_zero':G(R,'B','A','zero'),'G_D_zero':G(R,'D','C','zero'),'desc':desc(R)}
    print(json.dumps(res,indent=1))
