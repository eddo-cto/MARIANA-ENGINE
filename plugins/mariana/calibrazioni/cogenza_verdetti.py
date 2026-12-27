"""Reti di cogenza dei verdetti: quali dichiarazioni dell'auditor bastano, da sole, a sostenere ciascun verdetto?
Applica mariana.cogenza al core (sistema deterministico e rigiocabile). Uso: cogenza_verdetti.py <cartella payload>"""
import json, glob, os, sys, copy, collections
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mariana.pipeline import discipline
from mariana.cogenza import minimal_sufficient_sets
CLS = {"accusa_vince": "condanna", "accusa_ridimensionata": "condanna", "artefatto_regge": "regge"}
cls = lambda v: CLS.get(v, "aperto")
LEVE = {
    "difesa": (lambda f: bool((f.get("defense") or {}).get("present")), lambda f: f["defense"].__setitem__("present", False)),
    "documenti_mancanti": (lambda f: bool(f.get("requires_docs")), lambda f: f.__setitem__("requires_docs", [])),
    "grado_fonte": (lambda f: int(f.get("source_grade", 9) or 9) > 1, lambda f: f.__setitem__("source_grade", 1)),
    "posta_alta": (lambda f: str(f.get("posta", "")).lower() == "high", lambda f: f.__setitem__("posta", "medium")),
}
root = sys.argv[1]; righe = []
for p in sorted(glob.glob(os.path.join(root, "**", "findings*.json"), recursive=True)):
    if p.endswith("findings_raw.json"): continue
    d = json.load(open(p, encoding="utf-8"))
    base = {f.id: f.verdict.value for f in discipline(copy.deepcopy(d)).ledger.findings}
    for i, f in enumerate(d.get("findings", [])):
        fid = str(f.get("id"))
        if fid not in base or f.get("action_state") == "deliberately_discarded": continue
        attive = [k for k, (on, _) in LEVE.items() if on(f)]
        target = cls(base[fid]); cache = {}
        def suff(S):
            key = frozenset(S)
            if key not in cache:
                dd = copy.deepcopy(d); g = dd["findings"][i]; g.setdefault("defense", {})
                for k in attive:
                    if k not in S: LEVE[k][1](g)
                cache[key] = cls({x.id: x.verdict.value for x in discipline(dd).ledger.findings}.get(fid, "")) == target
            return cache[key]
        reti = minimal_sufficient_sets(attive, suff) if attive else [[]]
        reti = [sorted(r) for r in reti]
        righe.append(dict(run=os.path.relpath(p, root), id=fid, verdetto=base[fid], leve_attive=attive,
                          reti=reti, da_contenuto=reti == [[]], sovradeterminato=len(reti) > 1,
                          fragile=(reti != [[]] and len(reti) == 1)))
c = collections.Counter()
for r in righe:
    c["rilievi"] += 1; c[("contenuto" if r["da_contenuto"] else "sovradet." if r["sovradeterminato"] else "fragile", cls(r["verdetto"]))] += 1
    if r["fragile"]: c[("fragile_via", "+".join(r["reti"][0]))] += 1
print(json.dumps({str(k): v for k, v in sorted(c.items(), key=str)}, indent=1, ensure_ascii=False))
json.dump(righe, open("cogenza_verdetti_esito.json", "w"), indent=1, ensure_ascii=False)
