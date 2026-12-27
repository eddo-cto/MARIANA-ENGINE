import json,glob,numpy as np,sys
rng=np.random.default_rng(11)
def load():
    D={}
    for f in glob.glob('p3/*.json'):
        R=json.load(open(f))
        for r in R:
            D.setdefault((r['task'],r['k'],r['p'],r['arm']),[]).append(r)
    return D
def arrays(S,abl):
    ok=[r for r in S if r[f'{abl}_acc']==1]
    T=np.array([r[f'{abl}_T'] for r in ok]); M=np.array([r[f'{abl}_M'] for r in ok],bool); return T,M,len(S)-len(ok)
def Gfun(To,Mo,Tr,Mr): return To[Mo].mean()-Tr[Mr].mean() if Mo.sum()>=5 and Mr.sum()>=5 else np.nan
def perm_p(To,Mo,Tr,Mr,n=500):
    A,B=To[Mo],Tr[Mr]; g=A.mean()-B.mean(); pool=np.r_[A,B]; c=0
    for _ in range(n): rng.shuffle(pool); c+=(pool[:len(A)].mean()-pool[len(A):].mean())>=g
    return (c+1)/(n+1)   # unilaterale: G positivo
def cond(D,tk,k,p,abl='mean'):
    To,Mo,eo=arrays(D[(tk,k,p,'opt')],abl); Tr,Mr,er=arrays(D[(tk,k,p,'ref')],abl)
    return dict(To=To,Mo=Mo,Tr=Tr,Mr=Mr,G=Gfun(To,Mo,Tr,Mr),dT=To.mean()-Tr.mean(),ach=Mo.mean(),ref_pass=Mr.mean(),excl=(eo,er))
def boot_contrast(C,weights,stat,B=1000):
    # C: lista di condizioni, weights: coefficienti del contrasto; ricampiono reti dentro ogni braccio
    vals=[]
    for _ in range(B):
        tot=0
        for c,w in zip(C,weights):
            io=rng.integers(0,len(c['To']),len(c['To'])); ir=rng.integers(0,len(c['Tr']),len(c['Tr']))
            To,Mo,Tr,Mr=c['To'][io],c['Mo'][io],c['Tr'][ir],c['Mr'][ir]
            tot+=w*(Gfun(To,Mo,Tr,Mr) if stat=='G' else To.mean()-Tr.mean())
        vals.append(tot)
    v=np.array(vals); return [float(np.nanpercentile(v,2.5)),float(np.nanpercentile(v,97.5))]
if __name__=='__main__':
    D=load(); abl=sys.argv[1] if len(sys.argv)>1 else 'mean'; res={}
    P=[0.0,0.1,0.2,0.3,0.4]
    # verifica parametri effettivi contro la pre-registrazione
    exp={('par3',4),('par3',5),('orand',5),('orand',6)}
    seen={(t,k) for (t,k,p,a) in D}; assert seen==exp, seen
    for key,S in D.items(): assert all(r['k']==key[1] and r['p']==key[2] and r['task']==key[0] for r in S) and len(S)==400, key
    tab={}
    for tk,ks in (('par3',(4,5)),('orand',(5,6))):
        for k in ks:
            for p in P: tab[(tk,k,p)]=cond(D,tk,k,p,abl)
    for stat in ('G','dT'):
        f=lambda c: c[stat]
        # P1b
        Cs=[];W=[]
        for k in (4,5):
            Cs.append(tab[('par3',k,0.0)]); W.append(-0.5)
            for p in P[1:]: Cs.append(tab[('par3',k,p)]); W.append(0.5/4)
        val=sum(w*f(c) for c,w in zip(Cs,W)); res[f'P1b_{stat}']=[float(val)]+boot_contrast(Cs,W,stat)
        # P1a
        Cs=[];W=[]
        for p in P[1:]:
            Cs+= [tab[('par3',4,p)],tab[('par3',5,p)]]; W+=[0.25,-0.25]
        val=sum(w*f(c) for c,w in zip(Cs,W)); res[f'P1a_{stat}']=[float(val)]+boot_contrast(Cs,W,stat)
    # P2
    p2=[]
    for k in (5,6):
        for p in P:
            c=tab[('orand',k,p)]; pp=perm_p(c['To'],c['Mo'],c['Tr'],c['Mr']) if c['Mo'].sum()>=5 and c['Mr'].sum()>=5 else None
            p2.append(dict(k=k,p=p,G=float(c['G']),p_pos=pp))
    res['P2']=p2; res['P2_violata']=any(x['p_pos'] is not None and x['G']>0 and x['p_pos']<0.005 for x in p2)
    from scipy.stats import spearmanr
    a=[c['ach'] for c in tab.values()]; g=[c['G'] for c in tab.values()]
    res['spearman_ach_G']=float(spearmanr(a,g,nan_policy='omit')[0])
    res['tabella']={f'{t} k{k} p{p}':dict(G=round(float(c['G']),4),dT=round(float(c['dT']),4),ach=round(float(c['ach']),3),ref_pass=round(float(c['ref_pass']),3),excl=c['excl']) for (t,k,p),c in tab.items()}
    print(json.dumps(res,indent=1))
