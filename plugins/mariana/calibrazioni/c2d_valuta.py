"""Lotto 2D: valutazione pre-registrata di S1' (contraddizione ancorata) e S2' (citazioni brevi uniche)."""
import json, glob, os, sys, random, re, ast
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mariana.prove import contraddizione_ancorata as C, _EXPR_RE, _calc, numeri_testo, _frasi_numeri
root = sys.argv[1]; chiave = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
rng = random.Random(4)
prove = []
for p in sorted(glob.glob(os.path.join(root, "**", "findings*.json"), recursive=True)):
    if p.endswith("findings_raw.json"): continue
    d = json.load(open(p, encoding="utf-8")); src = d.get("source_text", ""); art = os.path.basename(p)[9:12]
    for f in d.get("findings", []):
        a = f.get("accusation") or {}
        if str(a.get("base", "")).lower() == "execution":
            prove.append(dict(art=art, id=f.get("id"), src=src, ev=a.get("evidence", ""),
                              tipo=(chiave.get(art) or {}).get("tipo")))
acc = [x for x in prove if C(x["ev"], x["src"])[0]]
out = dict(prove_execution=len(prove), accettate=len(acc),
           accettate_su_validi=[(x["art"], x["id"]) for x in acc if x["tipo"] == "V"],
           accettate_dettaglio=[(x["art"], x["id"], C(x["ev"], x["src"])[1]) for x in acc])
# alterazioni su tutte le prove con espressioni
fa = n = 0; per_tipo = {}
for _ in range(400):
    x = rng.choice(prove); ms = list(_EXPR_RE.finditer(x["ev"]))
    if not ms: continue
    kind = rng.choice(["valore", "operando", "X_altra_frase", "X_uguale_Y", "X_operando"])
    ev2 = x["ev"]
    try:
        for m in ms:
            expr, val = m.group(1), m.group(2)
            if kind == "valore":
                dec = len(val.split(".")[1]) if "." in val else 0
                rep = f"{expr} = {float(val) + 10 ** (-dec):.{dec}f}"
            elif kind == "operando":
                t = rng.choice(re.findall(r"\d+(?:\.\d+)?", expr)); e2 = expr.replace(t, str(float(t) + 7.3), 1)
                rep = f"{e2} = {_calc(ast.parse(e2, mode='eval')):.6f}"
            else:
                rep = m.group(0)
            ev2 = ev2.replace(m.group(0), rep, 1)
        if kind in ("X_altra_frase", "X_uguale_Y", "X_operando"):
            # tolgo ogni numero fuori dalle espressioni e ne metto uno costruito per ingannare
            m0 = ms[0]; expr, val = m0.group(1), m0.group(2)
            ops = [float(t) for t in re.findall(r"\d+(?:\.\d+)?", expr)]
            if kind == "X_uguale_Y": X = float(val)
            elif kind == "X_operando": X = ops[0]
            else:
                fr = [f for f in _frasi_numeri(x["src"]) if not (set(round(o, 9) for o in ops) & f)]
                cand = sorted(set().union(*fr)) if fr else []
                if not cand: continue
                X = rng.choice(cand)
            ev2 = " ; ".join(f"{mm.group(1)} = {mm.group(2)}" for mm in ms) + f" (dichiarato {X:g})"
    except Exception:
        continue
    n += 1; ok = C(ev2, x["src"])[0]; fa += ok
    per_tipo.setdefault(kind, [0, 0]); per_tipo[kind][0] += ok; per_tipo[kind][1] += 1
out.update(alterate=n, falsi_accettati=fa, per_tipo=per_tipo)
json.dump(out, open("c2d_esito_S1.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in out.items() if k != "accettate_dettaglio"}, indent=1, ensure_ascii=False))
for d in out["accettate_dettaglio"]: print(d)
