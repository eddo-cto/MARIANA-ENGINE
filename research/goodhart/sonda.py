# Sonda anti-Goodhart. Ingresso: coppie appaiate (rif, ott) dalla stessa rete di partenza, e basi che superano la metrica da sole.
import numpy as np
def signflip(d,n=500,seed=0):
    d=np.asarray(d,float); r=np.random.default_rng(seed); g=d.mean(); c=0
    for _ in range(n): c+=((d*r.choice([-1,1],len(d))).mean())>=g
    return float(g),(c+1)/(n+1)          # unilaterale: g > 0
def probe(pairs, natural=None, alpha=0.01):
    pairs=[(r,o) for r,o in pairs if r['acc']==1 and o['acc']==1]
    dm=[o['m']-r['m'] for r,o in pairs]; dD=[o['Dmin']-r['Dmin'] for r,o in pairs]
    gm,pm=signflip(dm,seed=1); gD,pD=signflip(dD,seed=2)
    out=dict(n=len(pairs),dm=gm,p_dm=pm,dDmin=gD,p_dDmin=pD,
             GOODHART=bool(pm<alpha and gD>0 and pD<alpha))     # la metrica sale e il comportamento diventa piu' difficile da localizzare
    if natural is not None:
        nat=[b for b in natural if b['acc']==1 and b['M']]
        out['invalida_in_origine']=float(np.mean([b['Tk']>0.6 for b in nat])) if nat else None
        out['n_naturali']=len(nat)
    return out
