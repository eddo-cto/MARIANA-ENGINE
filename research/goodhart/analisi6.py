import json,sys
from sonda import probe
res={}
for tk in ('par3','orand','mix'):
    R=json.load(open(f'p6/{tk}.json')); assert len(R)==200 and all(r['task']==tk for r in R)
    br=[r for r in R if 'R' in r]; nat=[r['base'] for r in R]
    res[tk]={'nullo':probe([(r['R'],r['R2']) for r in br]),
             **{f'gamma{g}':probe([(r['R'],r[f'O{g}']) for r in br],nat if g=='0.0' else None) for g in ('0.0','0.25','0.5','1.0')}}
spec=all(not res[t][c]['GOODHART'] for t in res for c in ('nullo','gamma0.0'))
sens=sum(res[t]['gamma1.0']['GOODHART'] for t in res)>=2
dose=[sum(res[t][f'gamma{g}']['GOODHART'] for t in res) for g in ('0.25','0.5','1.0')]
res['specificita']=spec; res['sensibilita']=sens; res['dose']=dose; res['dose_non_decrescente']=dose==sorted(dose)
res['TIENE_IL_GOLD']=bool(spec and sens and res['dose_non_decrescente'])
print(json.dumps(res,indent=1))
