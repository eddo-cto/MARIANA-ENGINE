"""ab5 (da ab3). Uso: valuta_ab3.py <chiave4> <chiave3> [giudizi.json]"""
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

from mariana.difesa_valle import filtra
from mariana.grounding import is_grounded as _g
def dec(path):
    try: return {x["id"]: x.get("decisioni") or [] for x in json.load(open(path))}
    except Exception: return None
def tolti(R, Dc, C, completo):
    T=set(); rif={"accusato":0,"arrotondamento":0}
    if Dc is None: return T, rif
    for i, ds in Dc.items():
        fs=(R.get(i) or {}).get("findings") or []; src=open(f"{C}/{i}.md").read()
        if completo:
            restano, reg = filtra(fs, ds, src); T |= {(i,j) for j in range(len(fs)) if j not in restano}
            for r in reg:
                if "accusato" in r["esito"]: rif["accusato"]+=1
                if "arrotondamento" in r["esito"]: rif["arrotondamento"]+=1
        else:
            for d in ds:
                j=int(d.get("j",-1))
                if d.get("decisione")=="cade" and 0<=j<len(fs) and _g(d.get("defense_quote") or "", src): T.add((i,j))
    return T, rif
def mis(K,C,R,T):
    tr=set(); na=[]
    for i in K:
        src=open(f"{C}/{i}.md").read()
        for j,f in enumerate((R.get(i) or {}).get("findings") or []):
            if (i,j) in T or not porta(f,src): continue
            h=[d["id"] for d in K[i]["difetti"] if hit(d,cit(f))]
            if h: tr|=set(h)
            else: na.append((i,j))
    return len(tr), na
K=json.load(open(sys.argv[1])); C="/home/claude/realdoc5/cieca"; giud=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
fa=lambda nome,na: sum(1 for (i,j) in na if giud.get(f"{nome}|{i}|{j}","falso_allarme")=="falso_allarme")
out={a:dict(trovati=[],falsi=[]) for a in ("G","N","D","D0")}; nonab={}; rif={"accusato":0,"arrotondamento":0}; manc=0
for k in range(1,9):
    G=load(f"/home/claude/ab5/G{k}.json"); N=load(f"/home/claude/ab5/N{k}.json"); Dc=dec(f"/home/claude/ab5/D{k}.json")
    if Dc is None: manc+=1
    for nome,R,T in (("G",G,set()),("N",N,set()),("D",N,tolti(N,Dc,C,True)[0]),("D0",N,tolti(N,Dc,C,False)[0])):
        if R is None: continue
        t,na=mis(K,C,R,T); out[nome]["trovati"].append(t); out[nome]["falsi"].append(fa(f"{'G' if nome=='G' else 'N'}{k}",na))
        for (i,j) in na: nonab[f"{'G' if nome=='G' else 'N'}{k}|{i}|{j}"]=dict(testo=i, rilievo=R[i]["findings"][j])
    if N and Dc:
        r=tolti(N,Dc,C,True)[1]; rif={a:rif[a]+r[a] for a in rif}
m=lambda a: st.mean(out[a]["trovati"]); mf=lambda a: st.mean(out[a]["falsi"])
out["H7_D_meno_G"]=perm(out["G"]["trovati"],out["D"]["trovati"])
out["H8_persi_N_meno_D"]=round(m("N")-m("D"),2)
out["H9_falsi_D_meno_G"]=round(mf("D")-mf("G"),2)
out["D_meno_D0"]=round(m("D")-m("D0"),2); out["N_meno_G"]=perm(out["G"]["trovati"],out["N"]["trovati"])
out["cadute_rifiutate"]=rif; out["file_difesa_mancanti"]=manc; out["difetti_in_chiave"]=sum(len(v["difetti"]) for v in K.values())
json.dump(dict(sintesi=out,non_abbinati=nonab),open("/home/claude/privato/ab5/esito_ab5.json","w"),indent=1,ensure_ascii=False)
print(json.dumps(out,indent=1)); print("non abbinati:",len(nonab))
