"""Lotto 2B, parte D: D1 dominanza di _MIN_CONTEXT_CHARS, D2 enumerazione della coerenza apparente."""
import itertools, json, os, sys, glob, random, string
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mariana import grounding as G
from mariana.meta_epistemic import MetaGovernor
from mariana.schema import IndependenceLevel

out = {}
# D1: il core chiama negation_context_risk solo da classify(): ramo esatto (dopo is_grounded) e ramo a frammenti.
# Prova empirica: 20000 citazioni casuali estratte da testi con negazioni; si registra la lunghezza minima che raggiunge
# negation_context_risk attraverso classify.
calls = []
orig = G.negation_context_risk
def spy(q, s):
    calls.append(len(G.normalize(q)))
    return orig(q, s)
G.negation_context_risk = spy
rng = random.Random(0)
words = "il non la regola senza calcolo mai prospetto né norma allegato no valore relazione esplicito".split()
for _ in range(20000):
    src = " ".join(rng.choice(words) for _ in range(rng.randint(10, 60))) + ". " + \
          " ".join(rng.choice(words) for _ in range(rng.randint(5, 30))) + "."
    a = rng.randint(0, len(src) - 2); b = rng.randint(a + 1, min(len(src), a + rng.randint(2, 80)))
    q = src[a:b]
    if rng.random() < 0.3:
        q = '"' + q + '" ... "' + src[max(0, a - 40):a] + '"'
    G.classify(q, src)
G.negation_context_risk = orig
out["D1"] = dict(chiamate=len(calls), lunghezza_minima=min(calls) if calls else None,
                 soglia_contesto=G._MIN_CONTEXT_CHARS, soglia_citazione=G._MIN_QUOTE_CHARS,
                 dominata=(min(calls) >= G._MIN_QUOTE_CHARS) if calls else None)

# D2: enumerazione dei segnali
gov = MetaGovernor.__new__(MetaGovernor)
rows = []
for lvl in IndependenceLevel:
    for clean, noexp, nolim, cov in itertools.product([0, 1], repeat=4):
        _, sc = gov._structural_checks(
            total_findings=5, holds=5 if clean else 3, defective=0 if clean else 1,
            needs_expert=0 if noexp else 1, declared_limits=0 if nolim else 1,
            coverage_flags=1 if cov else 0, independence=lvl, false_positives=0)
        low = int(lvl) <= 1
        verdetto = "NOT_INTERNALLY_VERIFIABLE" if (low or sc >= 0.6) else "RELIABLE_WITH_RESERVATIONS"
        senza_soglia = "NOT_INTERNALLY_VERIFIABLE" if low else "RELIABLE_WITH_RESERVATIONS"
        rows.append(dict(livello=int(lvl), pulito=clean, nessun_esperto=noexp, nessun_limite=nolim, copertura=cov,
                         punteggio=round(sc, 3), verdetto=verdetto, soglia_decisiva=verdetto != senza_soglia))
dec = [r for r in rows if r["soglia_decisiva"]]
out["D2"] = dict(
    livello1_soglia_mai_decisiva=not any(r["soglia_decisiva"] for r in rows if r["livello"] == 1),
    combinazioni_decisive=[{k: r[k] for k in ("livello", "pulito", "nessun_esperto", "nessun_limite", "copertura", "punteggio")} for r in dec],
    regola_equivalente_livello_ge2=all(r["pulito"] and r["nessun_esperto"] and r["nessun_limite"] and r["copertura"] for r in dec)
        and len({r["livello"] for r in dec}) == 3 and len(dec) == 3,
)
# D2c: frequenza nelle corse reali conservate (segnali calcolati dal core)
from mariana.pipeline import discipline
fix = {"moderate": "medium", "major": "high"}
freq = dict(corse=0, nessun_limite=0, tutti_quattro=0)
for f in sorted(glob.glob("/home/claude/v*/findings_v*.json") + glob.glob("/home/claude/v*/out/findings_v*.json")):
    if "/out/" in f:
        continue
    p = json.load(open(f))
    for x in p.get("findings", []):
        if x.get("cost_to_fix") in fix: x["cost_to_fix"] = fix[x["cost_to_fix"]]
        if x.get("defect_class") == "statistical": x["defect_class"] = "numeric"
    r = discipline(p)
    m = r.metrics
    cov = sum(1 for fl in r.ledger.flags if str(fl).startswith("COVERAGE INCOMPLETE"))
    d = m.by_verdict.get("accusa_vince", 0)
    clean = m.total_findings > 0 and d == 0 and m.needs_expert == 0 and m.false_positive_guard == 0
    freq["corse"] += 1
    freq["nessun_limite"] += int(m.declared_limits == 0)
    freq["tutti_quattro"] += int(clean and m.needs_expert == 0 and m.declared_limits == 0 and cov > 0)
out["D2"]["frequenza_corse_reali"] = freq
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "c2b_deterministico_esito.json"), "w"),
          indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
