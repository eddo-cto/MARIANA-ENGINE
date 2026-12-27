import sys, glob, random, json, math, re
sys.path.insert(0,'..')
from mariana.grounding import normalize
def wilson_up(k,n,z=1.96):
    if n==0: return 1.0
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); r=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return (c+r)/d
def txt(f): return normalize(open(f,encoding='utf-8',errors='ignore').read())
EN=sorted(glob.glob('../../../papers/**/*.md',recursive=True))
IT=sorted(glob.glob('/home/claude/real/**/*.md',recursive=True))
EN=[t for t in map(txt,EN) if len(t)>20000]; IT=[t for t in map(txt,IT) if len(t)>8000]
print('documenti EN',len(EN),'IT',len(IT))
rng=random.Random(7)
def pairs(A,B,n=6):
    out=[]
    for _ in range(n):
        a=rng.choice(A); b=rng.choice(B)
        if a is not b: out.append((a,b))
    return out
P={'EN-EN':pairs(EN,EN),'IT-IT':pairs(IT,IT),'misto':pairs(EN,IT)+pairs(IT,EN)}
Ls=[4,6,8,10,12,14,16,20,25,30,40]; res={}
for name,PP in P.items():
    res[name]={}
    starts=[[m.start() for m in re.finditer(r'(?:^|\s)\S',b)] for a,b in PP]
    for L in Ls:
        k=n=0
        for (a,b),st in zip(PP,starts):
            for _ in range(5000//len(PP)):
                i=rng.choice(st); i=i+1 if b[i]==' ' else i; frag=b[i:i+L]
                if len(frag)<L: continue
                n+=1; k+= frag in a
        res[name][L]=dict(k=k,n=n,rate=k/n,up95=wilson_up(k,n))
json.dump(res,open('c2_esito.json','w'),indent=1)
for name in res:
    print(name,' '.join(f"L{L}:{res[name][L]['rate']:.3f}/{res[name][L]['up95']:.3f}" for L in Ls))
cal=min(L for L in Ls if all(res[nm][L]['up95']<=0.01 for nm in res))
print('SOGLIA TARATA (minimo L con limite superiore <=1% in tutte le coppie):',cal)
