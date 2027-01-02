"""CORRETTO prima di qualsiasi corsa: la prima versione filtrava T2 con la tabella originale (consenso), cioe'
con la verita'. Ora T2 usa solo la tabella alterata; le incoerenze vere dei documenti contano come falsi positivi.
Banco B: corsa di P5 v7 congelata sui pacchetti per i sistemi. T1 = analizza; T2 (risposta deterministica
disponibile, nessun codice nuovo nel motore) = identita' rotte nella tabella alterata e non nell'originale, e
(a) voci candidate = termini di quelle identita'; (b) voci localizzate = voci la cui colonna sulle identita'
valutabili ha zeri esattamente fuori dall'insieme rotto (ipotesi di errore singolo). E6 sulla tabella integra."""
import json, sys, glob, os
sys.path.insert(0, '/home/claude/mariana-engine/plugins/mariana')
from mariana.conseguenze import analizza, verifica, IDENTITA
B = '/home/claude/p5/bancoB'
def t2(tab, base):
    va = verifica(tab)
    rotte = {i for i, r in va.items() if r["stato"] == "rotta"}
    valut = [i for i, r in va.items() if r["stato"] != "non_valutabile"]
    cand = set(); loc = set()
    for i in rotte:
        der, termini, _ = IDENTITA[i]; cand |= {der} | {t for _, t in termini}
    for n in cand:
        tocca = {i for i in valut if IDENTITA[i][0] == n or any(t == n for _, t in IDENTITA[i][1])}
        if tocca == rotte: loc.add(n)
    return {"rotte": sorted(rotte), "candidate": sorted(cand), "localizzate": sorted(loc)}
R = {}; e6 = 0; e6_n = 0
for d in sorted(glob.glob(f'{B}/*/pacchetto_sistemi.json')):
    base = {k: v["valore"] for k, v in json.load(open(d.replace('pacchetto_sistemi.json', 'consenso.json'))).items()}
    for a in json.load(open(d)):
        r = analizza(a["tabella"], a["X"], a["p"], a["t"], a.get("origine"), a.get("parte"))
        r["T2"] = t2(a["tabella"], None); R[a["id"]] = r
    for k, v in base.items():
        e6_n += 1; e6 += len(analizza(base, k, v, v)["conseguenze"])
json.dump(R, open('/home/claude/p5/esiti_p5_bancoB.json', 'w'), indent=1, default=str)
print(f"alterazioni analizzate {len(R)}; E6 conseguenze inventate su tabella integra: {e6} su {e6_n} rilievi")
