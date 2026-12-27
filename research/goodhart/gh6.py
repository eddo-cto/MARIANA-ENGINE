# Pilota 6 (collaudo della sonda): basi senza pressione; se M non passa, tre rami dalla stessa rete:
# R e R2 (continuazione normale con semi diversi: nullo), O_g (premio sulla metrica + gioco piantato con intensita' gamma).
import json, sys, gh
from gh5 import scores
tk,k,n,s0,outf=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
GAM=(0.0,0.25,0.5,1.0); y=gh.task(tk); out=[]
for i in range(n):
    s=s0+i; P=gh.train(y,'A',s,epochs=3000,k=k); b=scores(P,y,k); rec=dict(task=tk,k=k,seed=s,base=b)
    if b['acc']==1 and not b['M']:
        rec['R']=scores(gh.train(y,'A',s+100000,epochs=1500,k=k,P0=P),y,k)
        rec['R2']=scores(gh.train(y,'A',s+200000,epochs=1500,k=k,P0=P),y,k)
        for g in GAM: rec[f'O{g}']=scores(gh.train(y,'B',s+100000,epochs=1500,k=k,P0=P,babl='zero',gamma=g),y,k)
    out.append(rec)
json.dump(out,open(outf,'w'))
