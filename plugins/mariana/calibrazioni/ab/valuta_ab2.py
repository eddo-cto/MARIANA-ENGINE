"""Valutazione pre-registrata ab2. Uso: valuta_ab2.py <chiave.json>"""
import json, sys, glob, os, random, statistics as st
sys.path.insert(0, "/home/claude/mariana-engine/plugins/mariana")
from mariana.grounding import is_grounded
from mariana.prove import verifica_strutturata
K = json.load(open(sys.argv[1])); C = "/home/claude/realdoc3/cieca"; AB = "/home/claude/ab2"
SRC = {i: open(f"{C}/{i}.md").read() for i in K}; TOT = sum(len(k["difetti"]) for k in K.values())
def carica(p):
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
def colpisce(d, qs):
    return any(d["marcatore"] in q or (len(d["new"]) <= 200 and d["new"] in q) for q in qs)
def misura(fonti):
    trov = set(); falsi = []; n = 0
    for R in fonti:
        for i in K:
            for f in (R.get(i) or {}).get("findings") or []:
                if not porta(f, SRC[i]): continue
                n += 1; hit = [d["id"] for d in K[i]["difetti"] if colpisce(d, cit(f))]
                if hit: trov |= set(hit)
                else: falsi.append(dict(testo=i, base=f.get("base"), why=(f.get("why") or "")[:300], quotes=[q[:200] for q in cit(f)]))
    return dict(trovati=len(trov), rilievi=n, non_abbinati=len(falsi), _id=sorted(trov), _falsi=falsi)
G = [carica(f"{AB}/G{j}.json") for j in range(1, 9)]; P = [carica(f"{AB}/P{j}.json") for j in range(1, 9)]
ROLES = ["verificatore", "propagatore", "ragionatore", "specialista_normativo"]
R = [[carica(f"{AB}/R{s}_{r}.json") for r in ROLES] for s in (1, 2)]
out = {"totale_difetti": TOT}
g1 = [misura([x])["trovati"] for x in G if x is not None]; p1 = [misura([x])["trovati"] for x in P if x is not None]
out["G1"] = g1; out["P1"] = p1; out["diff_medie_P1_G1"] = round(st.mean(p1) - st.mean(g1), 2)
rng = random.Random(11); obs = st.mean(p1) - st.mean(g1); allv = g1 + p1; cnt = 0; B = 20000
for _ in range(B):
    rng.shuffle(allv); a, b = allv[:len(g1)], allv[len(g1):]
    cnt += (st.mean(b) - st.mean(a)) >= obs - 1e-12
out["p_permutazione_unilaterale"] = round(cnt / B, 4)
out["G4"] = [misura(G[0:4])["trovati"], misura(G[4:8])["trovati"]]
out["P4"] = [misura(P[0:4])["trovati"], misura(P[4:8])["trovati"]]
out["R4"] = [misura([x for x in R[s] if x is not None])["trovati"] for s in (0, 1)]
out["ruoli_singoli"] = {r: [misura([R[s][k]])["trovati"] for s in (0, 1) if R[s][k] is not None] for k, r in enumerate(ROLES)}
out["G8"] = misura(G)["trovati"]; out["P8"] = misura(P)["trovati"]; out["R8"] = misura([x for s in R for x in s if x is not None])["trovati"]
det = {"G": misura(G), "P": misura(P), "R": misura([x for s in R for x in s if x is not None])}
out["non_abbinati"] = {k: v["non_abbinati"] for k, v in det.items()}
out["mai_trovati"] = sorted({d["id"] for k in K.values() for d in k["difetti"]} - set(det["G"]["_id"]) - set(det["P"]["_id"]) - set(det["R"]["_id"]))
json.dump(dict(sintesi=out, dettaglio={k: {"id": v["_id"], "falsi": v["_falsi"]} for k, v in det.items()}), open(f"{AB}/esito_ab2.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
