"""stab1: misure M1-M5 registrate in PREREG_stab1.md."""
import json, glob, os, statistics as st, subprocess, sys, hashlib
K = json.load(open("/home/claude/privato/ab5/chiave.json"))
DIF = [(d, x) for d in ("D005", "D007", "D009") for x in K[d]["difetti"]]
COND = {"accusa_vince", "accusa_ridimensionata"}
def ledger(c):
    for p in [f"{c}/ledger.json"] + glob.glob(f"{c}/*.ledger.json") + glob.glob(f"{c}/out/*.ledger.json"):
        if os.path.exists(p): return json.load(open(p))
def testo(f):
    a = f.get("accusation", {}) or {}; ex = a.get("execution") or {}
    return " ".join(str(x) for x in [a.get("evidence"), a.get("text"), ex.get("contested_quote"), f.get("element")] if x)
righe = {}; out = {"corse": {}}
for k in range(1, 6):
    c = f"/home/claude/stab1/C{k}"; L = ledger(c)
    fs = L["findings"]; vivi = [f for f in fs if f.get("action_state") != "deliberately_discarded"]
    tro = {}; nonab = 0; su_d009 = 0
    for f in vivi:
        t = testo(f); h = [x["id"] for d, x in DIF if x["marcatore"] in t or (len(x["new"]) <= 200 and x["new"] in t)]
        for i in h: tro[i] = tro.get(i, set()) | {f.get("verdict")}
        if not h and f.get("verdict") in COND: nonab += 1
        if "D009" in t or "d009" in json.dumps(f).lower() and not h: su_d009 += 0
    righe[k] = {x["id"]: (x["id"] in tro, bool(tro.get(x["id"], set()) & COND)) for d, x in DIF}
    out["corse"][k] = dict(rilievi=len(fs), vivi=len(vivi), trovati=sum(v[0] for v in righe[k].values()),
                           condannati=sum(v[1] for v in righe[k].values()), condanne_non_abbinate=nonab,
                           completamento=L.get("completion_state"), verdetti={v: sum(f.get("verdict") == v for f in fs) for v in {f.get("verdict") for f in fs}})
def fleiss(idx):
    n = 5; ps = []; tot = 0
    for d, x in DIF:
        k1 = sum(righe[r][x["id"]][idx] for r in righe); ps.append((k1*(k1-1)+(n-k1)*(n-k1-1))/(n*(n-1))); tot += k1
    p1 = tot/(n*len(DIF)); Pe = p1**2+(1-p1)**2
    return round((st.mean(ps)-Pe)/(1-Pe), 3) if Pe < 1 else "accordo perfetto (tutti uguali)"
out["M2_kappa_trovato"] = fleiss(0); out["M2_kappa_condannato"] = fleiss(1)
out["per_difetto_trovato_su_5"] = {x["id"]: sum(righe[r][x["id"]][0] for r in righe) for d, x in DIF}
n = [out["corse"][k]["vivi"] for k in righe]; out["M4_cv_rilievi"] = round(st.pstdev(n)/st.mean(n), 3)
cs = [out["corse"][k]["completamento"] for k in righe]; out["M3_completamento_modale"] = max(cs.count(x) for x in set(cs))/5
# M5 determinismo del nucleo
SK = "/home/claude/mariana-engine/plugins/mariana"; dig = []
for i in range(2):
    od = f"/tmp/m5_{i}"; os.makedirs(od, exist_ok=True)
    env = dict(os.environ, PYTHONPATH=SK, MARIANA_OUT=od, MARIANA_REGISTRY=f"{od}/r.jsonl")
    subprocess.run([sys.executable, f"{SK}/scripts/run_core.py", "/home/claude/stab1/C1/findings.json"], env=env, capture_output=True, cwd=od)
    lg = glob.glob(f"{od}/*.ledger.json")[0]; d = json.load(open(lg))
    dig.append(hashlib.sha256(json.dumps([(f["id"], f["verdict"]) for f in d["findings"]], sort_keys=True).encode()).hexdigest())
out["M5_nucleo_deterministico"] = dig[0] == dig[1]
json.dump(out, open("/home/claude/privato/gold_prereg/esito_stab1.json", "w"), indent=1)
print(json.dumps(out, indent=1))
