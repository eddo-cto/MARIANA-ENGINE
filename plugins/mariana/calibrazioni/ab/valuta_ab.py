"""Valutazione pre-registrata ab1. Uso: valuta_ab.py <chiave.json>"""
import json, sys, glob, os, collections
sys.path.insert(0, "/home/claude/mariana-engine/plugins/mariana")
from mariana.grounding import is_grounded
from mariana.prove import verifica_strutturata
K = json.load(open(sys.argv[1])); C = "/home/claude/realdoc2/cieca"; AB = "/home/claude/ab"
SRC = {i: open(f"{C}/{i}.md").read() for i in K}
ROLES = ["verificatore", "propagatore", "ragionatore", "specialista_normativo", "campionamento"]
def carica(p):
    try: return {x["id"]: x for x in json.load(open(p))}
    except Exception as e: return {}
def citazioni(f):
    q = [str(x) for x in (f.get("quotes") or [])]
    ex = f.get("execution") or {}
    if ex.get("contested_quote"): q.append(str(ex["contested_quote"]))
    return q
def porta(f, src):
    b = f.get("base")
    if b == "execution": return verifica_strutturata(f.get("execution"), src)[0]
    q = f.get("quotes") or []
    if b == "inconsistency": return len(q) >= 2 and all(is_grounded(x, src) for x in q)
    return len(q) >= 1 and all(is_grounded(x, src) for x in q)
def braccio(fonti):
    """fonti: lista di dict id->oggetto; ritorna per documento la lista dei rilievi uniti."""
    out = collections.defaultdict(list)
    for R in fonti:
        for i in K: out[i] += (R.get(i) or {}).get("findings") or []
    return out
def misura(rilievi, con_porta):
    trov = set(); falsi = []; tot_ril = 0
    for i, fs in rilievi.items():
        for f in fs:
            if con_porta and not porta(f, SRC[i]): continue
            tot_ril += 1
            hit = [d["id"] for d in K[i]["difetti"] if any(d["marcatore"] in q for q in citazioni(f))]
            if hit: trov |= set(hit)
            else: falsi.append(dict(testo=i, base=f.get("base"), quotes=citazioni(f)[:3], why=f.get("why")))
    return dict(trovati=len(trov), su=sum(len(k["difetti"]) for k in K.values()), rilievi=tot_ril, non_abbinati=len(falsi), _falsi=falsi, _id=sorted(trov))
res = {}
A = {r: carica(f"{AB}/{r}/out.json") for r in ["hA1", "hA2", "hA3", "hA4", "hA5"]}
for r, R in A.items(): res[f"haiku_A_{r}"] = misura(braccio([R]), True) | {"senza_porta": misura(braccio([R]), False)["trovati"]}
res["haiku_A5_unione"] = misura(braccio(list(A.values())), True) | {"senza_porta": misura(braccio(list(A.values())), False)["trovati"]}
for r in ["hB1", "hB2", "oB1"]:
    fonti = [carica(f"{AB}/{r}/{x}.json") for x in ROLES]
    res[f"B_{r}"] = misura(braccio(fonti), True) | {"senza_porta": misura(braccio(fonti), False)["trovati"],
                     "per_ruolo": {x: misura(braccio([carica(f'{AB}/{r}/{x}.json')]), True)["trovati"] for x in ROLES}}
O = [carica(f"/home/claude/realdoc2_corse/corsa{i}.json") for i in (1, 2, 3)]
for n, R in enumerate(O, 1): res[f"predefinito_A_{n}"] = misura(braccio([R]), True) | {"senza_porta": misura(braccio([R]), False)["trovati"]}
res["predefinito_A3_unione"] = misura(braccio(O), True)
json.dump(res, open(f"{AB}/esito_ab1.json", "w"), indent=1, ensure_ascii=False)
for k, v in res.items():
    print(k, {a: b for a, b in v.items() if not a.startswith("_")})
