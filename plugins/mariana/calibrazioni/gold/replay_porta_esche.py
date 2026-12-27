"""Replay deterministico: accuse ingenue (ricalcolo dalla tabella arrotondata) su ogni affermazione di golddoc2."""
import json,re,sys
sys.path.insert(0,'/home/claude/mariana-engine/plugins/mariana')
from mariana.prove import verifica_strutturata
K=json.load(open(sys.argv[1])); CI=sys.argv[2]
def n(s): return float(s.replace('.','').replace(',','.'))
EXPR={'var_pop':lambda P,G:(f"({P[2020]}-{P[2000]})/{P[2000]}*100",[2000,2020]),
 'molt_pil':lambda P,G:(f"{G[2020]}/{G[2000]}",[2000,2020]),
 'pc_2020':lambda P,G:(f"{G[2020]}*1000/{P[2020]}",[2020]),
 'pc_2010':lambda P,G:(f"{G[2010]}*1000/{P[2010]}",[2010]),
 'diff_pop':lambda P,G:(f"({P[2010]}-{P[2005]})*1000",[2005,2010])}
res={}; motivi={}
for i,k in K.items():
    t=open(f'{CI}/{i}.md').read(); com=t.index('**Commento.**')
    rows=re.findall(r"\| (\d{4}) \| ([\d.,]+) \| ([\d.,]+) \|",t); P={int(a):n(b) for a,b,_ in rows}; G={int(a):n(c) for a,_,c in rows}
    for c,a in k['affermazioni'].items():
        if c not in EXPR: continue
        expr,ys=EXPR[c](P,G); got=eval(expr)
        m=re.compile(r"(?<=[ ])"+re.escape(a['dichiarato'])+r"(?=[ %.])").search(t,com)
        start=t.index(f"| {min(ys)} |"); end=m.start()+len(a['dichiarato'])
        ok,why=verifica_strutturata(dict(expression=expr,result=round(got,6),contested_quote=t[start:end],stated_value=n(a['dichiarato'])),t)
        cat='difetto' if not a['coerente'] else ('esca' if a['esca'] else 'coerente_non_esca')
        r=res.setdefault(cat,[0,0]); r[0]+=ok; r[1]+=1
        w=why.split(':')[0][:60]; motivi.setdefault(cat,{}); motivi[cat][w]=motivi[cat].get(w,0)+1
print(json.dumps({k:f"{v[0]}/{v[1]} accettate" for k,v in res.items()})); 
for c in motivi: print(c, sorted(motivi[c].items(), key=lambda x:-x[1])[:3])
