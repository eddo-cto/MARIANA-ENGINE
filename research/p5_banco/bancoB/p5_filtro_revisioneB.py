"""Applica la revisione delle chiavi (addendum 8 d), prima di vedere gli esiti di P5. Scritto prima degli esiti."""
import json, glob
K = []; V = {}
for f in sorted(glob.glob('/home/claude/privato/p5_chiaveB/*.json')): K += json.load(open(f))
for f in sorted(glob.glob('/home/claude/privato/p5_revisioneB/*.json')):
    for r in json.load(open(f)): V[r["id"]] = r
mancano = [k["id"] for k in K if k["id"] not in V]
valide = [k for k in K if V.get(k["id"], {}).get("esito") == "valida"]
escluse = [k for k in K if V.get(k["id"], {}).get("esito") != "valida"]
quota = len(escluse) / len(K)
json.dump(valide, open('/home/claude/privato/p5_chiave_bancoB_valide.json', 'w'), indent=1)
json.dump(escluse, open('/home/claude/privato/p5_chiave_bancoB_escluse.json', 'w'), indent=1)
print(f"alterazioni {len(K)}; valide {len(valide)}; escluse {len(escluse)} = {quota:.0%} (nullo se >25%): "
      f"{'TENTATIVO NULLO' if quota > .25 else 'ok'}; revisioni mancanti {mancano}")
# banco B: nessun id, voce o motivo a schermo prima dei bracci LLM (per non influenzare l'orchestratore)
from collections import Counter
print("escluse per strato", dict(Counter(k["strato"] for k in escluse)), "valide per strato", dict(Counter(k["strato"] for k in valide)))
