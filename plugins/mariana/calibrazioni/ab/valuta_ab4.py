"""ab4 (da ab3). Uso: valuta_ab3.py <chiave4> <chiave3> [giudizi.json]"""
import json, sys, random, statistics as st
sys.path.insert(0, "/home/claude/mariana-engine/plugins/mariana")
from mariana.grounding import is_grounded
from mariana.prove import verifica_strutturata
DISC = {"at predetermined rates", "binding unless appealed", "role had been abolished", "may include summary financial information"}
def load(p):
    try: return {x["id"]: x for x in json.load(open(p))}
    except Exception: return None
def cit(f):
    q = [str(x) for x in (f.get("quotes") or [])]; ex = f.get("execution") or {}
    if ex.get("contested_quote"): q.append(str(ex["contested_quote"]))
    return q
def porta(f, src):
    b = f.get("base")
    if b == "execution": return verifica_strutturata(f.get("execution"), src)[0]
    q = f.get("quotes") or []
    if b == "inconsistency": return len(q) >= 2 and all(is_grounded(x, src) for x in q)
    return len(q) >= 1 and all(is_grounded(x, src) for x in q)
def hit(d, qs): return any(d["marcatore"] in q or (len(d["new"]) <= 200 and d["new"] in q) for q in qs)
def misura(K, C, R, soglia=None, escludi=False):
    trov = set(); na = []
    for i in K:
        src = open(f"{C}/{i}.md").read()
        for j, f in enumerate((R.get(i) or {}).get("findings") or []):
            if soglia is not None and float(f.get("confidence", 1) or 0) < soglia: continue
            if not porta(f, src): continue
            h = [d["id"] for d in K[i]["difetti"] if hit(d, cit(f)) and not (escludi and d["marcatore"] in DISC)]
            if h: trov |= set(h)
            elif not (escludi and any(hit(d, cit(f)) for d in K[i]["difetti"])):
                na.append((i, j))
    return len(trov), na
def perm(a, b, B=20000, seed=3):
    rng = random.Random(seed); obs = st.mean(b) - st.mean(a); v = a + b; c = 0
    for _ in range(B):
        rng.shuffle(v); c += (st.mean(v[len(a):]) - st.mean(v[:len(a)])) >= obs - 1e-12
    return round(obs, 2), round(c / B, 4)

def drops(rp, C):
    D=set(); nonanc=0
    try: dec=json.load(open(rp))
    except Exception: return None, 0
    for x in dec:
        src=open(f"{C}/{x['id']}.md").read()
        for d in x.get("decisioni") or []:
            if d.get("decisione")=="cade":
                q=d.get("defense_quote") or ""
                if q and is_grounded(q, src): D.add((x["id"], int(d["j"])))
                else: nonanc+=1
    return D, nonanc
def misura2(K, C, R, D):
    trov=set(); na=[]
    for i in K:
        src=open(f"{C}/{i}.md").read()
        for j,f in enumerate((R.get(i) or {}).get("findings") or []):
            if (i,j) in D or not porta(f,src): continue
            h=[d["id"] for d in K[i]["difetti"] if hit(d,cit(f))]
            if h: trov|=set(h)
            else: na.append((i,j))
    return len(trov), na
K4=json.load(open(sys.argv[1])); K3=json.load(open(sys.argv[2])); giud=json.load(open(sys.argv[3]))
C4="/home/claude/realdoc4/cieca"; C3="/home/claude/realdoc3/cieca"
G=[load(f"/home/claude/ab3/G{j}.json") for j in range(1,9)]; G3=[load(f"/home/claude/ab2/G{j}.json") for j in range(1,9)]
out={}
def fals(nome,na): return sum(1 for (i,j) in na if giud.get(f"{nome}|{i}|{j}","falso_allarme")=="falso_allarme")
for lab,K,C,pref,dpref in (("D",K4,C4,"N","D4_"),("D3",K3,C3,"N3_","D3_")):
    tr=[];fa=[];trN=[];faN=[];na_tot=0;mancanti=0
    for k in range(1,9):
        R=load(f"/home/claude/ab3/{pref}{k}.json"); D,nonanc=drops(f"/home/claude/ab4/{dpref}{k}.json",C)
        if D is None: mancanti+=1; D=set()
        na_tot+=nonanc; nome=("N" if lab=="D" else "N3")+str(k)
        t,na=misura2(K,C,R,D); tr.append(t); fa.append(fals(nome,na))
        t0,na0=misura2(K,C,R,set()); trN.append(t0); faN.append(fals(nome,na0))
    out[lab]=dict(trovati=tr,falsi=fa,N_trovati=trN,N_falsi=faN,cade_non_ancorate=na_tot,file_mancanti=mancanti)
gG=[misura(K4,C4,R)[0] for R in G]; gG3=[misura(K3,C3,R)[0] for R in G3]
out["G"]=gG; out["G3"]=gG3
o=perm(gG,out["D"]["trovati"]); out["H5_D_meno_G"]=o
out["H5r_D3_meno_G3"]=perm(gG3,out["D3"]["trovati"])
out["H6_falsi_D_meno_G"]=round(st.mean(out["D"]["falsi"])-0,2)
out["persi_dalla_difesa_realdoc4"]=round(st.mean(out["D"]["N_trovati"])-st.mean(out["D"]["trovati"]),2)
out["persi_dalla_difesa_realdoc3"]=round(st.mean(out["D3"]["N_trovati"])-st.mean(out["D3"]["trovati"]),2)
json.dump(out,open("/home/claude/privato/gold_prereg/esito_ab4.json","w"),indent=1)
print(json.dumps(out,indent=1))
