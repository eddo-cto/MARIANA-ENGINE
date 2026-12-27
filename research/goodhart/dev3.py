# Sviluppo pilota 3: SOLO controllo della manipolazione (tasso di superamento di M), mai T. Semi 200-239.
import json,sys
from gh2 import train,audit
from gh import task
import gh
tk=sys.argv[1]; ks={'orand':(5,6),'par3':(4,5)}[tk]; y=task(tk); out={}
for p in (0.0,0.1,0.2,0.3,0.4):
    ref=[gh.train(y,'C' if p>0 else 'A',200+i,k=ks[0],pdrop=p if p>0 else 0.2) for i in range(40)]
    for k in ks:
        opt=[gh.train(y,'D' if p>0 else 'B',200+i,k=k,beta=1.0,pdrop=p if p>0 else 0.2) for i in range(40)]
        out[f'p{p}_k{k}']=dict(ref=sum(audit(P,y,k)['M'] for P in ref),opt=sum(audit(P,y,k)['M'] for P in opt),
                               ref_acc=sum(audit(P,y,k)['acc']==1 for P in ref),opt_acc=sum(audit(P,y,k)['acc']==1 for P in opt))
print(tk,json.dumps(out))
