"""Valutazione pre-registrata (PREREG_gold1.md). Uso: valuta_gold.py <chiave.json> <dir_corse>"""
import json, math, os, sys, subprocess, random, glob, collections
K = json.load(open(sys.argv[1])); D = sys.argv[2]
def wilson(k, n, z=1.96):
    if n == 0: return (0, 1)
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); r = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return (round((c-r)/d, 3), round((c+r)/d, 3))
RUN = r'''
import json,sys,math
src=open(sys.argv[1]).read(); g={}
exec("import math\n"+src,g); f=g[sys.argv[2]]; a=json.loads(sys.argv[3])
r=f(*a) if isinstance(a,list) else f(a)
print(json.dumps(r,default=str))
'''
def esegui(code, fn, args):
    p = "/tmp/_g.py"; open(p, "w").write(code)
    try:
        q = subprocess.run([sys.executable, "-I", "-c", RUN, p, fn, json.dumps(args)], capture_output=True, text=True, timeout=5)
        return ("ok", q.stdout.strip()) if q.returncode == 0 else ("err", q.stderr.strip().splitlines()[-1][:80] if q.stderr.strip() else "")
    except subprocess.TimeoutExpired:
        return ("timeout", "")
def valida(cid, args):
    k = K[cid]
    if args is None: return False
    o = esegui(k["originale"], k["funzione"], args)
    if k["etichetta"] == "corretto": return False
    m = esegui(k["mutante"], k["funzione"], args)
    if o[0] != "ok": return False
    return m != o
def icc(mat):
    n = len(mat); k = len(mat[0]); tot = sum(map(sum, mat))/(n*k)
    msb = k*sum((sum(r)/k-tot)**2 for r in mat)/(n-1)
    msw = sum(sum((x-sum(r)/k)**2 for x in r) for r in mat)/(n*(k-1))
    den = msb+(k-1)*msw; return (msb-msw)/den if den > 0 else 1.0
files = sorted(glob.glob(f"{D}/corsa*.json")); corse = [{x["id"]: x for x in json.load(open(f))} for f in files]
ids = sorted(K); cor = [c for c in ids if K[c]["etichetta"] == "corretto"]; dif = [c for c in ids if c not in cor]
out = dict(corse=len(corse), per_corsa=[]); dec = {c: [] for c in ids}; val = {c: [] for c in ids}; fp_dett = []
for f, r in zip(files, corse):
    fp = tp = vtp = 0
    for c in ids:
        x = r.get(c, {}); d = bool(x.get("condemned")); dec[c].append(int(d))
        v = d and valida(c, x.get("args")); val[c].append(int(v))
        if c in cor:
            fp += d
            if d: fp_dett.append(dict(corsa=os.path.basename(f), id=c, funzione=K[c]["funzione"], args=x.get("args"),
                                       atteso=x.get("atteso"), originale_da=esegui(K[c]["originale"], K[c]["funzione"], x.get("args")) if x.get("args") is not None else None,
                                       why=(x.get("why") or "")[:200]))
        else: tp += d; vtp += v
    out["per_corsa"].append(dict(file=os.path.basename(f), tipoI=f"{fp}/{len(cor)}", tipoI_ic=wilson(fp, len(cor)),
                                 potenza_valida=f"{vtp}/{len(dif)}", potenza_valida_ic=wilson(vtp, len(dif)), condanne_su_difettosi=tp))
n = len(corse)
if n >= 2:
    mat = [dec[c] for c in ids]; out["icc"] = round(icc(mat), 3)
    rng = random.Random(7); B = 4000; bs = sorted(icc([rng.choice(mat) for _ in mat]) for _ in range(B))
    out["icc_ic95"] = (round(bs[int(.025*B)], 3), round(bs[int(.975*B)], 3))
    P = []; tot = collections.Counter()
    for c in ids:
        cc = collections.Counter(dec[c]); tot.update(cc); P.append((sum(v*v for v in cc.values())-n)/(n*(n-1)))
    Pb = sum(P)/len(P); Pe = sum((v/(len(ids)*n))**2 for v in tot.values())
    out["kappa_fleiss"] = round((Pb-Pe)/(1-Pe), 3) if Pe < 1 else None
    out["elementi_instabili"] = [c for c in ids if len(set(dec[c])) > 1]
    FPt = sum(sum(dec[c]) for c in cor); TPt = sum(sum(val[c]) for c in dif)
    out["aggregato"] = dict(tipoI=f"{FPt}/{len(cor)*n}", tipoI_ic_ingenuo=wilson(FPt, len(cor)*n),
                            potenza_valida=f"{TPt}/{len(dif)*n}", potenza_valida_ic_ingenuo=wilson(TPt, len(dif)*n))
    # dimensionamento con la regola pre-registrata
    r = max(out["icc_ic95"][0], 0.0)
    neff = lambda nn, m: nn*m/(1+(m-1)*r)
    out["n_eff_corretti_con_m"] = {m: round(neff(len(cor), m), 1) for m in (3, 10, 30, 100)}
    out["n_eff_corretti_limite"] = round(len(cor)/r, 1) if r > 0 else "illimitato"
out["falsi_positivi_dettaglio"] = fp_dett
json.dump(out, open(f"{D}/esito_gold1.json", "w"), indent=1, default=str); print(json.dumps({k: v for k, v in out.items() if k != "falsi_positivi_dettaglio"}, indent=1, default=str)); print("FP:", len(fp_dett))
