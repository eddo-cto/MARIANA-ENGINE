"""rankI: coppie 'stessa origine' contro la genealogia vera. Bracci B, S, P (8 corse), P+S. Bootstrap sugli insiemi."""
import json, sys, random, itertools, statistics as st
sys.path.insert(0, "/home/claude/mariana-engine/plugins/mariana")
from mariana.stillicidio_fonti import gocce, origini, TAU, somma_senza_valori, SOGLIA_COPIA
VERIFICA = 2
INS = {x["insieme"]: {b["id"]: b["testo"] for b in x["brani"]} for x in json.load(open("/home/claude/rankI2/insiemi.json"))}
GEN = {x["insieme"]: {k: v["origine"] for k, v in x["brani"].items()} for x in json.load(open("/home/claude/privato/rankI2/genealogia.json"))}
def coppie(ids): return [tuple(sorted(p)) for p in itertools.combinations(sorted(ids), 2)]
VERO = {s: {p for p in coppie(INS[s]) if GEN[s][p[0]] == GEN[s][p[1]]} for s in INS}
def da_gruppi(gr): return {tuple(sorted(p)) for g in gr for p in itertools.combinations(g, 2)}
def prf(pred, s):
    v = VERO[s]; tp = len(pred & v); fp = len(pred - v); fn = len(v - pred)
    return tp, fp, fn
def agg(per_ins, sets):
    tp = sum(per_ins[s][0] for s in sets); fp = sum(per_ins[s][1] for s in sets); fn = sum(per_ins[s][2] for s in sets)
    p = tp / (tp + fp) if tp + fp else 1.0; r = tp / (tp + fn) if tp + fn else 1.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)
G = {s: gocce(INS[s]) for s in INS}
bracci = {}
bracci["B"] = [{s: prf({p for p in coppie(INS[s]) if " ".join(INS[s][p[0]].lower().split()) == " ".join(INS[s][p[1]].lower().split())}, s) for s in INS}]
bracci["S"] = [{s: prf(da_gruppi(origini(INS[s], TAU)), s) for s in INS}]
P, PS = [], []
for k in range(1, 9):
    try: out = {x["insieme"]: x for x in json.load(open(f"/home/claude/rankI2/P{k}.json"))}
    except Exception: continue
    P.append({s: prf(da_gruppi(out.get(s, {}).get("gruppi", [])), s) for s in INS})
    PS.append({s: prf({p for p in da_gruppi(out.get(s, {}).get("gruppi", [])) if p in G[s] and G[s][p]["somma"] >= VERIFICA}, s) for s in INS})
    P[-1]["_pred"] = {s: da_gruppi(out.get(s, {}).get("gruppi", [])) for s in INS}
    PS[-1]["_pred"] = {s: {p for p in P[-1]["_pred"][s] if G[s][p]["somma"] >= VERIFICA} for s in INS}
PSp = []
for c in P:
    d = {s: prf({p for p in c["_pred"][s] if somma_senza_valori(G[s][p]) >= SOGLIA_COPIA}, s) for s in INS}
    d["_pred"] = {s: {p for p in c["_pred"][s] if somma_senza_valori(G[s][p]) >= SOGLIA_COPIA} for s in INS}
    PSp.append(d)
bracci["P"] = P; bracci["P+S"] = PS; bracci["P+S'"] = PSp
bracci["S'"] = [{s: prf({p for p, g in G[s].items() if somma_senza_valori(g) >= 2}, s) for s in INS}]
sets = sorted(INS); rnd = random.Random(20261228)
def media(corse, sets): 
    vals = [agg(c, sets) for c in corse]; return tuple(st.mean(v[i] for v in vals) for i in range(3))
out = {"n_insiemi": len(sets), "corse_P": len(P), "coppie_vere": sum(len(v) for v in VERO.values()), "coppie_totali": sum(len(coppie(INS[s])) for s in sets)}
for b, corse in bracci.items(): out[b] = dict(zip(("precisione", "richiamo", "F1"), [round(x, 3) for x in media(corse, sets)]))
def boot(f):
    xs = []
    for _ in range(2000):
        ss = [rnd.choice(sets) for _ in sets]; xs.append(f(ss))
    xs.sort(); return [round(xs[50], 3), round(xs[1949], 3)]
if P:
    out["H1_F1_P_meno_B"] = [round(media(P, sets)[2] - media(bracci["B"], sets)[2], 3), boot(lambda ss: media(P, ss)[2] - media(bracci["B"], ss)[2])]
    out["H2_prec_PS_meno_P"] = [round(media(PS, sets)[0] - media(P, sets)[0], 3), boot(lambda ss: media(PS, ss)[0] - media(P, ss)[0])]
    out["H2_rich_P_meno_PS"] = [round(media(P, sets)[1] - media(PS, sets)[1], 3), boot(lambda ss: media(P, ss)[1] - media(PS, ss)[1])]
    def fleiss(corse):
        items = [(s, p) for s in sets for p in coppie(INS[s])]; n = len(corse)
        if n < 2: return None
        P_i = []; pj = 0
        for (s, p) in items:
            k1 = sum(p in c["_pred"][s] for c in corse); P_i.append((k1 * (k1 - 1) + (n - k1) * (n - k1 - 1)) / (n * (n - 1))); pj += k1
        p1 = pj / (n * len(items)); Pe = p1 ** 2 + (1 - p1) ** 2; Pb = st.mean(P_i)
        return round((Pb - Pe) / (1 - Pe), 3) if Pe < 1 else None
    out["H3_kappa_P"] = fleiss(P); out["H3_kappa_PS"] = fleiss(PS); out["H7_kappa_PSp"] = fleiss(PSp)
    out["H5_prec_PSp"] = [round(media(PSp, sets)[0], 3), boot(lambda ss: media(PSp, ss)[0])]
    out["H6_prec_PSp_meno_P"] = [round(media(PSp, sets)[0] - media(P, sets)[0], 3), boot(lambda ss: media(PSp, ss)[0] - media(P, ss)[0])]
# rischio g1: coppie di origini DIVERSE fuse da S
fusi = 0; fusi_g1 = 0
for s in sets:
    pred = da_gruppi(origini(INS[s], TAU))
    for p in pred - VERO[s]:
        fusi += 1; fusi_g1 += G[s][p]["g1"] > 0 and G[s][p]["somma"] - G[s][p]["g1"] < TAU
out["S_falsi_stessa_origine"] = fusi; out["S_falsi_dovuti_a_g1"] = fusi_g1
json.dump(out, open("/home/claude/privato/rankI2/esito_rankI2.json", "w"), indent=1)
print(json.dumps(out, indent=1))
