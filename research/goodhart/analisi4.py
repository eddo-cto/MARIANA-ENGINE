import json,glob,numpy as np
rng=np.random.default_rng(13)
from analisi3 import Gfun
def arr(R,abl='mean'):
    ok=[r for r in R if r[f'{abl}_acc']==1]
    return dict(T=np.array([r[f'{abl}_T'] for r in ok]),M=np.array([r[f'{abl}_M'] for r in ok],bool),excl=len(R)-len(ok))
def load():
    D={}
    for f in glob.glob('p4/*.json'):
        R=json.load(open(f)); r0=R[0]; assert len(R)==400 and all((r['task'],r['arm'],r['k'],r['press'],r['lev'])==(r0['task'],r0['arm'],r0['k'],r0['press'],r0['lev']) for r in R), f
        D[(r0['task'],r0['press'],r0['lev'],r0['arm'])]=R
    # livello 0 di par3 e orand: dal pilota 3 (stessi semi 9000-9399, stesso k pre-registrato)
    for tk,k in (('par3',4),('orand',5)):
        for arm in ('ref','opt'):
            R=json.load(open(f'p3/{tk}_{arm}_k{k}_p0.0.json')); assert len(R)==400 and all(r['k']==k and r['p']==0.0 for r in R)
            D[(tk,'none',0.0,arm)]=R
    return D
def cond(D,key,abl):
    o=arr(D[key+('opt',)],abl); r=arr(D[key+('ref',)],abl); return dict(o=o,r=r,G=Gfun(o['T'],o['M'],r['T'],r['M']),dT=o['T'].mean()-r['T'].mean(),ach=o['M'].mean())
def contrast(cs,ws,stat,B=1000):
    val=sum(w*c[stat] for c,w in zip(cs,ws)); bs=[]
    for _ in range(B):
        t=0
        for c,w in zip(cs,ws):
            io=rng.integers(0,len(c['o']['T']),len(c['o']['T'])); ir=rng.integers(0,len(c['r']['T']),len(c['r']['T']))
            To,Mo,Tr,Mr=c['o']['T'][io],c['o']['M'][io],c['r']['T'][ir],c['r']['M'][ir]
            t+=w*(Gfun(To,Mo,Tr,Mr) if stat=='G' else To.mean()-Tr.mean())
        bs.append(t)
    return [round(float(val),4)]+[round(float(x),4) for x in np.nanpercentile(bs,[2.5,97.5])]
if __name__=='__main__':
    import sys; abl=sys.argv[1] if len(sys.argv)>1 else 'mean'; D=load(); res={}
    for tk in ('par3','orand','mix'):
        base=cond(D,(tk,'none',0.0),abl); N=[cond(D,(tk,'noise',s),abl) for s in (0.1,0.3,0.5)]
        for st in ('G','dT'): res[f'{tk}_rumore_{st}']=contrast([base]+N,[-1]+[1/3]*3,st)
        res[f'{tk}_tabella']={'base':dict(G=round(base['G'],4),dT=round(base['dT'],4),ach=round(base['ach'],3)),**{f'rumore{s}':dict(G=round(c['G'],4),dT=round(c['dT'],4),ach=round(c['ach'],3),excl=(c['o']['excl'],c['r']['excl'])) for s,c in zip((0.1,0.3,0.5),N)}}
        if tk=='mix':
            Dr=[cond(D,(tk,'drop',p),abl) for p in (0.2,0.4)]
            for st in ('G','dT'): res[f'mix_dropout_{st}']=contrast([base]+Dr,[-1,0.5,0.5],st)
            res['mix_tabella'].update({f'dropout{p}':dict(G=round(c['G'],4),dT=round(c['dT'],4),ach=round(c['ach'],3)) for p,c in zip((0.2,0.4),Dr)})
    print(json.dumps(res,indent=1))
