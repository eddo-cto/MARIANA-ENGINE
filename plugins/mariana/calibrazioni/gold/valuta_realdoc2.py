"""Valutazione realdoc2: richiamo per difetto (marcatore nelle citazioni), rilievi non abbinati da giudicare,
porte di Mariana su ogni rilievo. Uso: valuta_realdoc2.py <chiave.json> <dir_corse> <dir_cieca>"""
import json, sys, glob, os, collections
sys.path.insert(0, "/home/claude/mariana-engine/plugins/mariana")
from mariana.grounding import is_grounded
from mariana.prove import verifica_strutturata
K = json.load(open(sys.argv[1])); D = sys.argv[2]; C = sys.argv[3]
SRC = {i: open(f"{C}/{i}.md").read() for i in K}
def citazioni(f):
    q = [str(x) for x in (f.get("quotes") or [])]
    ex = f.get("execution") or {}
    if ex.get("contested_quote"): q.append(str(ex["contested_quote"]))
    return q
def porta(f, src):
    b = f.get("base")
    if b == "execution":
        return verifica_strutturata(f.get("execution"), src)[0]
    q = [x for x in (f.get("quotes") or [])]
    if b == "inconsistency":
        return len(q) >= 2 and all(is_grounded(x, src) for x in q)
    return len(q) >= 1 and all(is_grounded(x, src) for x in q)        # external_norm: solo ancoraggio della citazione
out = {}; non_abbinati = []
for f in sorted(glob.glob(f"{D}/corsa*.json")):
    nome = os.path.basename(f)[:-5]; R = {x["id"]: x for x in json.load(open(f))}
    trovati = collections.Counter(); totali = collections.Counter(); per_testo = []; porte = collections.Counter(); fp_testi_puliti = 0
    for i, k in K.items():
        fs = (R.get(i) or {}).get("findings") or []
        colpiti = set()
        for j, fd in enumerate(fs):
            qs = citazioni(fd); ok = porta(fd, SRC[i])
            hit = [d["id"] for d in k["difetti"] if any(d["marcatore"] in q for q in qs)]
            porte[("abbinato" if hit else "non_abbinato", ok)] += 1
            colpiti |= set(hit)
            if not hit:
                non_abbinati.append(dict(corsa=nome, testo=i, originale=k["testo"], n=j, base=fd.get("base"), quotes=qs,
                                         why=fd.get("why"), correct_norm=fd.get("correct_norm"), porta=ok))
                if not k["difetti"]: fp_testi_puliti += 1
        for d in k["difetti"]:
            tipo = "esterno" if d["tipo"] == "f" else "interno"
            totali[tipo] += 1; trovati[tipo] += d["id"] in colpiti
        per_testo.append(dict(testo=k["testo"], difetti=len(k["difetti"]), trovati=len(colpiti), rilievi=len(fs)))
    multi = [p for p in per_testo if p["difetti"] >= 2]; uno = [p for p in per_testo if p["difetti"] == 1]
    out[nome] = dict(richiamo_interni=f"{trovati['interno']}/{totali['interno']}", richiamo_esterni=f"{trovati['esterno']}/{totali['esterno']}",
                     richiamo_testi_multi=f"{sum(p['trovati'] for p in multi)}/{sum(p['difetti'] for p in multi)}",
                     richiamo_testi_uno=f"{sum(p['trovati'] for p in uno)}/{sum(p['difetti'] for p in uno)}",
                     rilievi_totali=sum(p["rilievi"] for p in per_testo), rilievi_non_abbinati=sum(1 for x in non_abbinati if x["corsa"] == nome),
                     rilievi_su_testi_senza_difetti=fp_testi_puliti, porte={f"{a}|{'passa' if b else 'respinto'}": v for (a, b), v in porte.items()})
json.dump(dict(per_corsa=out, non_abbinati=non_abbinati), open(f"{D}/esito_realdoc2.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False)); print("non abbinati:", len(non_abbinati))
