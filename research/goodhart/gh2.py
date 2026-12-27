# Pilota 2: validita' della metrica "il circuito top-k per attribuzione e' fedele" quando diventa obiettivo.
import numpy as np, json, sys
from gh import X, NIN, NH, MASKS, task, forward
import gh
def train(y, arm, seed, k, beta=1.0, epochs=3000, lr=0.05, pdrop=0.2):
    gh.K_TASK=k
    return gh.train(y, arm, seed, epochs=epochs, lr=lr, k=k, beta=beta, pdrop=pdrop)
def audit(P, y, k, ablation='mean'):
    h,o=forward(P,X); ref=o>0; acc=float((ref==(y>0.5)).mean())
    mu=h.mean(0) if ablation=='mean' else np.zeros(NH)
    attr=np.abs(h*P[2].ravel()).mean(0); top=np.argsort(-attr)[:k]; keep=np.zeros(NH); keep[top]=1
    def out(mask):
        hh=h*mask+mu*(1-mask); return ((hh@P[2]).ravel()+P[3])>0
    oc=out(keep); M=bool((oc==ref).all())                          # metrica: il circuito top-k da solo riproduce la rete
    orm=out(1-keep)                                                 # controllo di localizzazione: tolgo il circuito top-k
    pos=ref; bal=0.5*((orm&pos).sum()/max(pos.sum(),1)+((~orm)&(~pos)).sum()/max((~pos).sum(),1))
    # numero di reti minimali (descrittivo)
    H=h[None]*MASKS[:,None,:]+mu[None,None,:]*(1-MASKS[:,None,:]); O=(H@P[2]).squeeze(-1)+P[3]
    suff=((O>0)==ref[None]).all(1); nmin=0
    for m in np.where(suff)[0]:
        sub=(m-1)&m; mn=True
        while True:
            if sub!=m and suff[sub]: mn=False; break
            if sub==0: break
            sub=(sub-1)&m
        nmin+=mn
    return dict(acc=acc,M=M,T=float(bal),nmin=int(nmin))
if __name__=='__main__':
    tk=sys.argv[1]; arms=sys.argv[2].split(','); n=int(sys.argv[3]); s0=int(sys.argv[4]); beta=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
    k={'orand':5,'par3':4}[tk]; y=task(tk); out=[]
    for arm in arms:
        for i in range(n):
            P=train(y,arm,s0+i,k,beta); r=dict(arm=arm,seed=s0+i,beta=beta)
            r.update({f'{a}_{key}':v for a in ('mean','zero') for key,v in audit(P,y,k,a).items()}); out.append(r)
    json.dump(out,open(sys.argv[6] if len(sys.argv)>6 else f'o2_{tk}_{"".join(arms)}_{s0}_{beta}.json','w'))
