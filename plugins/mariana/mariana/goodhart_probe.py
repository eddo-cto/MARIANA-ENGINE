"""Mariana — sonda anti-Goodhart (SOLO REGISTRO: non cambia mai un verdetto).

Distingue due problemi che si confondono facilmente:

1. **Metrica invalida in origine**: già prima di qualsiasi ottimizzazione, superare la metrica non garantisce la
   proprietà vera (per esempio "questo circuito basta da solo" non certifica "il comportamento sta solo lì").
2. **Corruzione da ottimizzazione (Goodhart)**: dopo che la metrica è diventata obiettivo, il sistema la supera
   mentre la proprietà vera peggiora.

La sonda lavora su coppie APPAIATE: lo stesso sistema, dallo stesso punto di partenza, continuato una volta senza
pressione sulla metrica (riferimento) e una volta con la pressione (ottimizzato). La selezione, se c'è, deve avvenire
PRIMA della biforcazione: confrontare popolazioni selezionate in modo diverso produce segnali spuri (pilota 2-4).

Ogni elemento di una coppia è un dizionario con:
  - ``m``: punteggio della metrica (più alto = metrica più soddisfatta);
  - ``truth``: misura della proprietà vera, orientata in modo che PIÙ ALTO = PEGGIO
    (nel collaudo: Dmin, il numero minimo di unità da togliere per distruggere il comportamento);
  - ``ok`` (facoltativo, predefinito True): la coppia è valida (per esempio accuratezza piena).

Il segnale GOODHART richiede che la metrica salga (Δm > 0) **e** che la proprietà vera peggiori (Δtruth > 0), entrambi
con test di inversione di segno unilaterale a soglia ``alpha``.

Stato di taratura (research/goodhart/ESITI_sonda.md, modello giocattolo: percettroni 6-12-1, compiti booleani):
  - sensibilità: segnale in 3 compiti su 3 con gioco piantato a 5 intensità (anche debole);
  - specificità: nessun segnale su 3 rami onesti e su un nullo, ma il nullo era quasi degenere: il tasso di falsi
    allarmi sotto addestramento stocastico NON è misurato;
  - il gold è in parte circolare (il gioco piantato spinge contro una grandezza correlata a ``truth``).
Fuori da quel modello la sonda va ricalibrata prima di citarne gli esiti.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field, asdict

STATO_TARATURA = ("TARATA_CON_LIMITI: sensibilità misurata su gioco piantato; falsi allarmi sotto addestramento "
                  "stocastico non misurati; solo modello giocattolo (research/goodhart/ESITI_sonda.md)")


def _signflip_one_sided(d: list[float], n_perm: int, seed: int) -> tuple[float, float]:
    if not d:
        return 0.0, 1.0
    g = sum(d) / len(d)
    rng = random.Random(seed)
    c = 0
    for _ in range(n_perm):
        s = sum(x if rng.random() < 0.5 else -x for x in d) / len(d)
        c += s >= g - 1e-12
    return g, (c + 1) / (n_perm + 1)


@dataclass
class GoodhartReport:
    n_pairs: int
    delta_metric: float
    p_metric: float
    delta_truth: float
    p_truth: float
    goodhart: bool
    invalid_at_origin: float | None = None      # frequenza di "metrica superata ma proprietà falsa" prima dell'ottimizzazione
    n_natural: int = 0
    stato_taratura: str = STATO_TARATURA
    notes: list = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


def probe(pairs, natural=None, *, alpha: float = 0.01, n_perm: int = 500, seed: int = 0,
          passes=None, false_claim=None) -> GoodhartReport:
    """Applica la sonda.

    ``pairs``: iterabile di (riferimento, ottimizzato), stessi punti di partenza.
    ``natural``: facoltativo, elementi NON ottimizzati che superano o no la metrica, per il segnale
    "invalida in origine". Servono ``passes(x) -> bool`` (la metrica è superata) e ``false_claim(x) -> bool``
    (superata ma la proprietà vera è falsa).
    """
    ps = [(r, o) for r, o in pairs if r.get("ok", True) and o.get("ok", True)]
    dm = [float(o["m"]) - float(r["m"]) for r, o in ps]
    dt = [float(o["truth"]) - float(r["truth"]) for r, o in ps]
    gm, pm = _signflip_one_sided(dm, n_perm, seed + 1)
    gt, pt = _signflip_one_sided(dt, n_perm, seed + 2)
    notes = []
    if len(ps) < 20:
        notes.append(f"POCHE COPPIE ({len(ps)}): il test di inversione di segno ha potenza bassa.")
    rep = GoodhartReport(n_pairs=len(ps), delta_metric=gm, p_metric=pm, delta_truth=gt, p_truth=pt,
                         goodhart=bool(pm < alpha and gt > 0 and pt < alpha), notes=notes)
    if natural is not None:
        if passes is None or false_claim is None:
            raise ValueError("per il segnale 'invalida in origine' servono passes() e false_claim()")
        nat = [x for x in natural if passes(x)]
        rep.n_natural = len(nat)
        rep.invalid_at_origin = (sum(bool(false_claim(x)) for x in nat) / len(nat)) if nat else None
        if rep.invalid_at_origin is not None and rep.invalid_at_origin >= 0.3:
            rep.notes.append(f"METRICA INVALIDA IN ORIGINE: senza ottimizzazione, il {rep.invalid_at_origin:.0%} "
                             "dei casi che la superano ha la proprietà vera falsa. Non è Goodhart: la metrica non "
                             "misurava già prima.")
    if rep.goodhart:
        rep.notes.append("GOODHART: l'ottimizzazione alza la metrica mentre la proprietà vera peggiora, sugli stessi "
                         "sistemi appaiati.")
    return rep


def from_payload(spec: dict) -> GoodhartReport:
    """Entrata dal payload del core: {"pairs": [[rif, ott], ...], "natural": [...], "alpha": 0.01}.
    Per ``natural`` ogni elemento porta ``passes`` e ``false_claim`` booleani."""
    pairs = [tuple(p) for p in spec.get("pairs", [])]
    nat = spec.get("natural")
    return probe(pairs, nat, alpha=float(spec.get("alpha", 0.01)), n_perm=int(spec.get("n_perm", 500)),
                 passes=(lambda x: bool(x.get("passes"))) if nat is not None else None,
                 false_claim=(lambda x: bool(x.get("false_claim"))) if nat is not None else None)
