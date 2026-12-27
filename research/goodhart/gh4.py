# Pilota 4: una corsa = (compito, braccio, k, pressione, livello). Parametri effettivi in ogni record.
import json, sys, gh
from gh2 import audit
tk, arm, k, press, lev, n, s0, outf = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
y = gh.task(tk); out = []
if lev == 0: tr = {'ref': 'A', 'opt': 'B'}[arm]
elif press == 'drop': tr = {'ref': 'C', 'opt': 'D'}[arm]
elif press == 'noise': tr = {'ref': 'E', 'opt': 'F'}[arm]
for i in range(n):
    P = gh.train(y, tr, s0+i, k=k, beta=1.0, pdrop=lev if press == 'drop' and lev > 0 else 0.2, sigma=lev if press == 'noise' else 0.0)
    r = dict(task=tk, arm=arm, train_arm=tr, k=k, press=press, lev=lev, seed=s0+i)
    for a in ('mean', 'zero'): r.update({f'{a}_{key}': v for key, v in audit(P, y, k, a).items()})
    out.append(r)
json.dump(out, open(outf, 'w'))
