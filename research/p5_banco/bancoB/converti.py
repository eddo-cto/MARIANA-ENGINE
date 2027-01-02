"""Addendum 13: porta l'uscita di un braccio LLM nel formato di analizza, per il punteggio comune."""
import json, sys, glob, os, re
sys.path.insert(0, '/home/claude/mariana-engine/plugins/mariana')
from mariana.conseguenze import NODI
braccio = sys.argv[1]; R = {}; scartati = 0; invalidi = []
for f in sorted(glob.glob(f'/home/claude/p5/bracci/{braccio}/*.json')):
    try: D = json.load(open(f))
    except Exception: invalidi.append(os.path.basename(f)); continue
    for i, r in D.items():
        cl = r.get("classe") if r.get("classe") in ("refuso_locale", "errore_propagato", "non_decidibile") else "non_decidibile_invalido"
        def ok(L):
            global scartati
            L = [x for x in (L or []) if isinstance(x, str)]; b = [x for x in L if x in NODI]; scartati += len(L) - len(b); return b
        R[i] = {"classe": cl, "conseguenze": [{"nodo": n} for n in ok(r.get("conseguenze"))],
                "esiti_legge": [{"nodo": n} for n in ok(r.get("esiti_legge")) if n in ("E", "W1", "W2", "W3")],
                "T2": {"localizzate": ok((r.get("T2") or {}).get("localizzate"))}}
json.dump(R, open(f'/home/claude/p5/esiti_{braccio}_bancoB.json', 'w'), indent=1)
print(f"{braccio}: risposte {len(R)}, codici scartati {scartati}, file invalidi {invalidi}")
