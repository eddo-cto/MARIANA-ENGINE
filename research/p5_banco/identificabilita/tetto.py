"""Tetto di identificabilità di un errore singolo (refuso) dallo schema P5 v5.
Un refuso di δ sulla voce x sposta i residui delle identità valutabili di δ·col(x).
Due voci sono indistinguibili se le loro colonne sono proporzionali; una voce con colonna nulla è invisibile."""
import sys, json
from fractions import Fraction
sys.path.insert(0, '/home/claude/mariana-engine/plugins/mariana')
from mariana.conseguenze import IDENTITA, NODI, RIGHE_FACOLTATIVE

def colonne(ids, nodi):
    col = {n: [] for n in nodi}
    for i in ids:
        der, termini, _ = IDENTITA[i]
        coef = {der: 1}
        for c, t in termini:
            coef[t] = coef.get(t, 0) - c
        for n in nodi:
            col[n].append(coef.get(n, 0))
    return col

def chiave(v):
    nz = [x for x in v if x]
    if not nz:
        return None
    f = Fraction(1, nz[0])
    return tuple(Fraction(x) * f for x in v)

def classi(ids, nodi):
    col = colonne(ids, nodi)
    g = {}
    for n in nodi:
        g.setdefault(chiave(col[n]), []).append(n)
    return g

def rapporto(nome, ids, nodi):
    g = classi(ids, nodi)
    invis = g.pop(None, [])
    singole = [v[0] for v in g.values() if len(v) == 1]
    gruppi = [v for v in g.values() if len(v) > 1]
    tot = len(nodi)
    print(f"\n== {nome}: {tot} voci, {len(ids)} identità")
    print(f"  localizzabili da sole: {len(singole)}/{tot} = {len(singole)/tot:.0%}")
    print(f"  in gruppi indistinguibili: {sum(map(len,gruppi))} in {len(gruppi)} gruppi; invisibili: {len(invis)}")
    for v in sorted(gruppi, key=len, reverse=True):
        print("   gruppo:", ", ".join(v))
    if invis:
        print("   invisibili:", ", ".join(invis))
    return {"singole": singole, "gruppi": gruppi, "invisibili": invis}

out = {}
principali = [i for i in IDENTITA if i not in ("I12b", "I15b")]
out["schema_completo"] = rapporto("schema completo (I12, I15)", principali, list(NODI))
var = [i for i in IDENTITA if i not in ("I12", "I15")]
out["schema_varianti"] = rapporto("schema con varianti I12b, I15b", var, list(NODI))
senza_ctrl = [i for i in principali if i != "I15"]
out["senza_controllo"] = rapporto("senza riepilogo di controllo I15", senza_ctrl, list(NODI))

# per documento: solo voci stampate e identità valutabili
import glob, os
for f in sorted(glob.glob('/home/claude/p5/lotto*/*/consenso.json')):
    c = json.load(open(f)); c = c.get('nodi', c)
    stamp = {k for k, v in c.items() if v} | set(RIGHE_FACOLTATIVE)
    for ctrl in (("I12", "I15"), ("I12b", "I15b")):
        ids = [i for i in IDENTITA if i not in ({"I12b","I15b"} if ctrl[0]=="I12" else {"I12","I15"})]
        ids = [i for i in ids if IDENTITA[i][0] in stamp and all(t in stamp for _, t in IDENTITA[i][1])]
        nodi = sorted(stamp - set(RIGHE_FACOLTATIVE) & set(NODI))
        g = classi(ids, nodi); inv = g.pop(None, [])
        sing = sum(1 for v in g.values() if len(v) == 1)
        out.setdefault("documenti", {}).setdefault(f.split('/')[-2], {})[ctrl[0]] = {
            "voci": len(nodi), "identita": len(ids), "singole": sing, "invisibili": len(inv)}
print("\n== per documento (voci stampate; singole/invisibili)")
for d, r in out["documenti"].items():
    a, b = r["I12"], r["I12b"]
    best = max((a, b), key=lambda x: x["singole"])
    print(f"  {d}: {best['voci']} voci, {best['identita']} identità, localizzabili {best['singole']} ({best['singole']/max(best['voci'],1):.0%}), invisibili {best['invisibili']}")
json.dump(out, open('/home/claude/p5/identificabilita/tetto.json','w'), indent=1, default=str)
