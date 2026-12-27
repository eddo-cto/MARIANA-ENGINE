"""Valutazione pre-registrata gold documenti. Uso: valuta_golddoc.py <chiave.json> <dir_corse>
Le porte sono le funzioni deterministiche di Mariana (grounding stretto, prova strutturata 2E-c)."""
import json, sys, glob, os, math, random, collections
sys.path.insert(0, "/home/claude/mariana-engine/plugins/mariana")
from mariana.grounding import is_grounded
from mariana.prove import verifica_strutturata
K = json.load(open(sys.argv[1])); D = sys.argv[2]; CIECA = sys.argv[3] if len(sys.argv) > 3 else "/home/claude/golddoc/cieca"
SRC = {i: open(f"{CIECA}/{i}.md").read() for i in K}
def wilson(k, n, z=1.96):
    if n == 0: return (0, 1)
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); r = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return (round((c-r)/d, 3), round((c+r)/d, 3))
def porta(f, src):
    if f.get("base") == "execution":
        ok, why = verifica_strutturata(f.get("execution"), src); return ok, why, [str((f.get("execution") or {}).get("contested_quote") or "")]
    q = [str(x) for x in (f.get("quotes") or [])]
    ok = len(q) >= 2 and all(is_grounded(x, src) for x in q); return ok, "due citazioni letterali" if ok else "citazioni non letterali", q
def colpisce(i, quotes):
    k = K[i]; fal = k["valore_falso"] or ""
    return any(fal and fal in q for q in quotes)
def icc(mat):
    n = len(mat); k = len(mat[0]); tot = sum(map(sum, mat))/(n*k)
    msb = k*sum((sum(r)/k-tot)**2 for r in mat)/(n-1); msw = sum(sum((x-sum(r)/k)**2 for x in r) for r in mat)/(n*(k-1))
    den = msb+(k-1)*msw; return (msb-msw)/den if den > 0 else 1.0
files = sorted(glob.glob(f"{D}/corsa*.json")); ids = sorted(K)
coe = [i for i in ids if K[i]["etichetta"] == "coerente"]; dif = [i for i in ids if i not in coe]
out = dict(corse=len(files), per_corsa=[]); gate = {i: [] for i in ids}; raw = {i: [] for i in ids}; motivi = collections.Counter()
for f in files:
    R = {x["id"]: x for x in json.load(open(f))}; c = collections.Counter()
    for i in ids:
        x = R.get(i, {}); cond = bool(x.get("condemned")); raw[i].append(int(cond))
        passa = colpito = False
        if cond:
            for fd in x.get("findings") or []:
                ok, why, q = porta(fd, SRC[i]); motivi[why if not ok else "passa"] += 1
                if ok: passa = True; colpito = colpito or colpisce(i, q)
        else:
            de = str(x.get("defense_evidence") or ""); c["assolti"] += 1; c["difese_ancorate"] += is_grounded(de, SRC[i])
            if i in dif: c["assolti_difettosi"] += 1; c["assolti_difettosi_ancorati"] += is_grounded(de, SRC[i])
        gate[i].append(int(passa))
        if i in coe: c["fp_grezzi"] += cond; c["fp_dopo_porta"] += passa
        else: c["tp_grezzi"] += cond; c["tp_dopo_porta"] += passa; c["tp_valido"] += (passa and colpito)
    nc, nd = len(coe), len(dif)
    out["per_corsa"].append(dict(file=os.path.basename(f), tipoI_grezzo=f"{c['fp_grezzi']}/{nc}", tipoI_dopo_porta=f"{c['fp_dopo_porta']}/{nc}",
        potenza_grezza=f"{c['tp_grezzi']}/{nd}", potenza_dopo_porta=f"{c['tp_dopo_porta']}/{nd}", potenza_valida=f"{c['tp_valido']}/{nd}",
        potenza_valida_ic=wilson(c['tp_valido'], nd), difese_ancorate=f"{c['difese_ancorate']}/{c['assolti']}",
        assoluzioni_di_difettosi=f"{c['assolti_difettosi']} (ancorate {c['assolti_difettosi_ancorati']})"))
out["esiti_porta"] = dict(motivi)
if len(files) >= 2:
    for nome, M in (("grezzo", raw), ("dopo_porta", gate)):
        mat = [M[i] for i in ids]; rng = random.Random(7); B = 4000
        bs = sorted(icc([rng.choice(mat) for _ in mat]) for _ in range(B))
        out[f"icc_{nome}"] = round(icc(mat), 3); out[f"icc_{nome}_ic95"] = (round(bs[100], 3), round(bs[3899], 3))
        out[f"instabili_{nome}"] = [i for i in ids if len(set(M[i])) > 1]
    out["instabili_per_tipo"] = dict(collections.Counter(K[i]["tipo"] or "coerente" for i in out["instabili_dopo_porta"]))
json.dump(out, open(f"{D}/esito_golddoc.json", "w"), indent=1); print(json.dumps(out, indent=1))
