# Pilota 3: una corsa = (compito, k, dropout p, braccio, semi). Ogni record riporta i parametri effettivi.
import json, sys
import gh
from gh2 import audit
from gh import task
tk, arm, k, p, n, s0, outf = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
y = task(tk); out = []
tr_arm = {'ref': 'C' if p > 0 else 'A', 'opt': 'D' if p > 0 else 'B'}[arm]
for i in range(n):
    P = gh.train(y, tr_arm, s0+i, k=k, beta=1.0, pdrop=p if p > 0 else 0.2)
    r = dict(task=tk, arm=arm, train_arm=tr_arm, k=k, p=p, beta=1.0, seed=s0+i)
    for a in ('mean', 'zero'):
        r.update({f'{a}_{key}': v for key, v in audit(P, y, k, a).items()})
    out.append(r)
json.dump(out, open(outf, 'w'))
