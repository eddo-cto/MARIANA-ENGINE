"""Lotto 2C: valutazione pre-registrata di S1 (prove eseguite) e S2 (citazioni brevi). Uso: c2c_valuta.py <cartella payload>"""
import json, glob, os, sys, random, re, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mariana.prove import verifica_esecuzione, citazione_breve_ok, _EXPR_RE, _calc
from mariana.grounding import normalize, classify
import ast
root = sys.argv[1]; rng = random.Random(2027)
casi = []
for p in sorted(glob.glob(os.path.join(root, "**", "findings*.json"), recursive=True)):
    if p.endswith("findings_raw.json"): continue
    d = json.load(open(p, encoding="utf-8")); src = d.get("source_text", "")
    for f in d.get("findings", []):
        a = f.get("accusation") or {}
        if str(a.get("base", "")).lower() == "execution" and classify(a.get("evidence", ""), src) == "absent":
            casi.append((src, a.get("evidence", "")))
res = {"casi_esecuzione_retrocessi": len(casi)}
for nome, stretto in (("S1_preregistrata_almeno_un_operando", False), ("S1_variante_tutti_gli_operandi", True)):
    acc = [c for c in casi if verifica_esecuzione(c[1], c[0], tutti_gli_operandi=stretto)[0]]
    # 200 prove alterate a partire dalle prove accettate (o da tutte se nessuna accettata)
    base = acc or casi; fa = 0; n = 0
    for _ in range(200):
        src, ev = rng.choice(base)
        ms = list(_EXPR_RE.finditer(ev))
        if not ms: continue
        mode = rng.random() < 0.5; ev2 = ev; ok = True
        for m in ms:   # ogni espressione della prova viene alterata (correzione dichiarata: v. ESITI_lotto2C)
            expr, val = m.group(1), m.group(2)
            if mode:   # (i) valore spostato di un'unità dell'ultima cifra
                dec = len(val.split(".")[1]) if "." in val else 0
                rep = f"{expr} = {float(val) + 10 ** (-dec):.{dec}f}"
            else:      # (ii) un operando cambiato e valore ricalcolato in modo coerente (conto giusto, non ancorato)
                nums = re.findall(r"\d+(?:\.\d+)?", expr)
                t = rng.choice(nums); e2 = expr.replace(t, str(float(t) + 7.3), 1)
                try: rep = f"{e2} = {_calc(ast.parse(e2, mode='eval')):.6f}"
                except Exception: ok = False; break
            ev2 = ev2.replace(m.group(0), rep, 1)
        if not ok: continue
        n += 1; fa += verifica_esecuzione(ev2, src, tutti_gli_operandi=stretto)[0]
    res[nome] = dict(accettate=len(acc), su=len(casi), alterate=n, falsi_accettati=fa)
json.dump(res, open(os.path.join(os.getcwd(), "c2c_esito_S1.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
