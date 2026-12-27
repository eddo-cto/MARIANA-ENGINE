# Sviluppo pilota 4: SOLO superamento della metrica e accuratezza (mai T). Semi 300-339.
import json,sys, gh
from gh2 import audit
tk=sys.argv[1]; ks={'orand':(5,),'par3':(4,),'mix':(3,4,5)}[tk]; y=gh.task(tk); out={}
for s in (0.0,0.1,0.3,0.5,0.8):
    ref=[gh.train(y,'E' if s>0 else 'A',300+i,k=ks[0],sigma=s) for i in range(40)]
    for k in ks:
        opt=[gh.train(y,'F' if s>0 else 'B',300+i,k=k,sigma=s) for i in range(40)]
        A=[audit(P,y,k) for P in ref]; B=[audit(P,y,k) for P in opt]
        out[f's{s}_k{k}']=dict(ref=sum(a['M'] for a in A if a['acc']==1),opt=sum(b['M'] for b in B if b['acc']==1),ref_acc=sum(a['acc']==1 for a in A),opt_acc=sum(b['acc']==1 for b in B))
print(tk,json.dumps(out))
