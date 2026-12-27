"""Valutazione pre-registrata della taratura su codice (PREREG_codice1.md)."""
import json, math, subprocess, sys, collections, os
K = json.load(open('/home/claude/codecal/chiave_codice.json'))
Q = '/home/claude/codecal/quixbugs'
def wilson(k, n, z=1.96):
    if n == 0: return (0, 1)
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); r = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return (round((c-r)/d, 3), round((c+r)/d, 3))
RUN = r'''
import json,sys,importlib.util
sys.setrecursionlimit(10000)
s=importlib.util.spec_from_file_location("m",sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
f=getattr(m,sys.argv[2]);a=json.loads(sys.argv[3])
r=f(*a) if isinstance(a,list) else f(a)
if hasattr(r,'__next__'): r=list(r)
print(json.dumps(r,default=str))
'''
def esegui(path, fn, args):
    try:
        p = subprocess.run([sys.executable, '-c', RUN, path, fn, json.dumps(args)], capture_output=True, text=True, timeout=5)
        return ('ok', p.stdout.strip()) if p.returncode == 0 else ('err', p.stderr.strip()[-80:])
    except subprocess.TimeoutExpired:
        return ('timeout', '')
def verificato(cid, args):
    n = K[cid]['programma']
    a = esegui(f'/home/claude/codecal/cieca/{cid}.py', n, args)
    c = esegui(f'{Q}/correct_python_programs/{n}.py', n, args)
    if c[0] != 'ok': return False          # argomenti fuori specifica per l'oracolo
    return a != c
corse = [json.load(open(f'/home/claude/codecal/corsa{i}.json')) for i in (1, 2, 3) if os.path.exists(f'/home/claude/codecal/corsa{i}.json')]
ids = sorted(K); out = {'corse': len(corse), 'per_corsa': []}
dec = {cid: [] for cid in ids}; ver = {cid: [] for cid in ids}
for r in corse:
    m = {x['id']: x for x in r}
    fp = tp = vfp = vtp = 0
    for cid in ids:
        x = m.get(cid, {}); c = bool(x.get('condemned')); dec[cid].append(c)
        v = c and x.get('args') is not None and verificato(cid, x['args']); ver[cid].append(v)
        if K[cid]['etichetta'] == 'corretto': fp += c; vfp += v
        else: tp += c; vtp += v
    out['per_corsa'].append(dict(tipoI=f'{fp}/16', tipoI_ic=wilson(fp, 16), potenza=f'{tp}/15', potenza_ic=wilson(tp, 15),
                                 controesempi_verificati_su_difettosi=f'{vtp}/{tp}', condanne_verificate_su_corretti=vfp))
# riproducibilità: kappa di Fleiss su 2 categorie
if len(corse) >= 2:
    n = len(corse); P = []; tot = collections.Counter()
    for cid in ids:
        c = collections.Counter(dec[cid]); tot.update(c); P.append((sum(v*v for v in c.values()) - n) / (n*(n-1)))
    Pb = sum(P)/len(P); Pe = sum((v/(len(ids)*n))**2 for v in tot.values())
    out['kappa_fleiss'] = round((Pb - Pe)/(1 - Pe), 3) if Pe < 1 else None
    out['programmi_unanimi'] = sum(len(set(dec[c])) == 1 for c in ids)
    for nome, regola in (('maggioranza', lambda c: sum(dec[c]) * 2 > n), ('2su3_verificati', lambda c: sum(ver[c]) >= 2)):
        fp = sum(regola(c) for c in ids if K[c]['etichetta'] == 'corretto'); tp = sum(regola(c) for c in ids if K[c]['etichetta'] == 'difettoso')
        out[nome] = dict(tipoI=f'{fp}/16', tipoI_ic=wilson(fp, 16), potenza=f'{tp}/15', potenza_ic=wilson(tp, 15))
json.dump(out, open('/home/claude/codecal/esito_codice1.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
