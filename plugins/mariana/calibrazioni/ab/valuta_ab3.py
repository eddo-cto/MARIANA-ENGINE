"""ab3. Uso: valuta_ab3.py <chiave4> <chiave3> [giudizi.json]"""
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
K4 = json.load(open(sys.argv[1])); K3 = json.load(open(sys.argv[2])); C4 = "/home/claude/realdoc4/cieca"; C3 = "/home/claude/realdoc3/cieca"
G = [load(f"/home/claude/ab3/G{j}.json") for j in range(1, 9)]; N = [load(f"/home/claude/ab3/N{j}.json") for j in range(1, 9)]
N3 = [load(f"/home/claude/ab3/N3_{j}.json") for j in range(1, 9)]; Z = [load(f"/home/claude/ab3/Z{j}.json") for j in range(1, 9)]; G3 = [load(f"/home/claude/ab2/G{j}.json") for j in range(1, 9)]
giud = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
def falsi(nome, na): return sum(1 for (i, j) in na if giud.get(f"{nome}|{i}|{j}", "falso_allarme") == "falso_allarme")
out = {}; nonab = {}
for nome, arm, K, C in (("G", G, K4, C4), ("N", N, K4, C4), ("Z", Z, K4, C4), ("N3", N3, K3, C3), ("G3", G3, K3, C3)):
    rec = []; fa = []
    for k, R in enumerate(arm, 1):
        if R is None: continue
        t, na = misura(K, C, R); rec.append(t); fa.append(falsi(f"{nome}{k}", na))
        for (i, j) in na: nonab[f"{nome}{k}|{i}|{j}"] = dict(braccio=nome, testo=i, rilievo=(R[i]["findings"][j]))
    out[nome] = dict(trovati=rec, falsi=fa)
out["H1_realdoc4"] = perm(out["G"]["trovati"], out["N"]["trovati"])
out["H2_falsi_diff"] = round(st.mean(out["N"]["falsi"]) - st.mean(out["G"]["falsi"]), 2)
out["H3_G_vs_Z"] = perm(out["Z"]["trovati"], out["G"]["trovati"])
out["N_vs_Z"] = perm(out["Z"]["trovati"], out["N"]["trovati"])
out["replica_realdoc3"] = perm(out["G3"]["trovati"], out["N3"]["trovati"])
out["sensibilita_senza_discutibili"] = perm([misura(K4, C4, R, escludi=True)[0] for R in G if R], [misura(K4, C4, R, escludi=True)[0] for R in N if R])
out["N_soglie"] = {s: [misura(K4, C4, R, soglia=s)[0] for R in N if R] for s in (0.5, 0.7)}
json.dump(dict(sintesi=out, non_abbinati=nonab), open("/home/claude/ab3/esito_ab3.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1)); print("non abbinati:", len(nonab))
