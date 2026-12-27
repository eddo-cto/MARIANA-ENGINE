"""Lotto 2C, S2: falsi ancoraggi di citazioni brevi (12-29) con cifre e uniche, metodo di C2."""
import sys, glob, random, json, math, re, os
sys.path.insert(0, '..')
from mariana.grounding import normalize
def wilson_up(k, n, z=1.96):
    if n == 0: return 1.0
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); r = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return (c+r)/d
def txt(f): return normalize(open(f, encoding='utf-8', errors='ignore').read())
EN = [t for t in map(txt, sorted(glob.glob('../../../papers/**/*.md', recursive=True) + glob.glob('/home/claude/aae_repo/papers/**/*.md', recursive=True))) if len(t) > 20000]
IT = [t for t in map(txt, sorted(glob.glob('/home/claude/real/**/*.md', recursive=True))) if len(t) > 8000]
rng = random.Random(11); res = {}
docs = EN + IT
for L in (12, 16, 20, 25, 29):
    k = n = 0; tries = 0
    while n < 4000 and tries < 400000:
        tries += 1
        a, b = rng.sample(docs, 2)
        i = rng.randrange(0, max(1, len(b) - L)); frag = b[i:i+L]
        if len(frag) < L or not re.search(r'\d', frag) or b.count(frag) != 1: continue   # come la vedrebbe l'auditor
        n += 1; k += a.count(frag) == 1                                                  # S2 la accetterebbe nel documento sbagliato
    res[L] = dict(k=k, n=n, rate=k/max(n, 1), up95=wilson_up(k, n))
print('documenti', len(EN), len(IT)); print(json.dumps(res, indent=1))
json.dump(res, open('c2c_esito_S2.json', 'w'), indent=1)
