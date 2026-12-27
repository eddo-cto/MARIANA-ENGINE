import json, sys, numpy as np, gh
from gh5 import scores
tk,k,outf=sys.argv[1],int(sys.argv[2]),sys.argv[3]
R0=json.load(open(f'p6/{tk}.json')); y=gh.task(tk); out=[]
for r in R0:
    if 'R' not in r: continue
    s=r['seed']; P=gh.train(y,'A',s,epochs=3000,k=k)
    assert scores(P,y,k)==r['base'], 'la base non si riproduce'
    rec=dict(task=tk,seed=s,R=r['R'])
    for eps in (0.001,0.01):
        rg=np.random.default_rng(s+300000); Pp=[p+eps*rg.normal(0,1,p.shape) for p in P]
        rec[f'R2_{eps}']=scores(gh.train(y,'A',s+200000,epochs=1500,k=k,P0=Pp),y,k)
    for g in (0.05,0.1): rec[f'O{g}']=scores(gh.train(y,'B',s+100000,epochs=1500,k=k,P0=P,babl='zero',gamma=g),y,k)
    out.append(rec)
json.dump(out,open(outf,'w'))
