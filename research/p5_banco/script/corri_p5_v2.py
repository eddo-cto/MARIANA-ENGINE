import json, sys, glob
LOTTO = sys.argv[1]
sys.path.insert(0, '/home/claude/mariana-engine/plugins/mariana')
from mariana.conseguenze import analizza
R = {}; e6 = 0; e6_n = 0
for d in sorted(glob.glob(f'/home/claude/p5/{LOTTO}/*/pacchetto.json')):
    for a in json.load(open(d)):
        R[a["id"]] = analizza(a["tabella"], a["X"], a["p"], a["t"], a.get("origine"), a.get("parte"))
    base = json.load(open(d.replace('pacchetto.json', 'consenso.json')))
    tab = {k: v["valore"] for k, v in base.items()}
    for k, v in tab.items():          # E6: tabella integra, rilievo con t = p
        e6_n += 1; e6 += len(analizza(tab, k, v, v)["conseguenze"])
json.dump(R, open(f'/home/claude/p5/esiti_p5_{LOTTO}.json', 'w'), indent=1)
print(f"alterazioni analizzate {len(R)}; E6 conseguenze inventate su tabella integra: {e6} su {e6_n} rilievi")
