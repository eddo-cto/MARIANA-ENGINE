"""Mariana — reti di cogenza ("stillicidio causale"): misura delle cause sufficienti minime di un evento.

Uso: dato un evento e l'insieme C dei suoi antecedenti candidati (gli antenati attivi entro un orizzonte), e un
ORACOLO di sufficienza ``sufficient(S) -> bool`` che dice se, forzando solo gli elementi di S (e togliendo gli altri),
l'evento si produce ancora, il modulo calcola:

  - le **reti di cogenza** Ω: sottoinsiemi di C sufficienti e minimali per inclusione;
  - la **sovradeterminazione**: |Ω| > 1;
  - la **classe** dell'evento rispetto a una soglia τ sulle probabilità di sufficienza:
    N (nemmeno C basta), R (C basta, l'insieme vuoto no), S (basta anche l'insieme vuoto: saturato);
  - lo **stimatore a ordini casuali**: la probabilità che due eliminazioni greedy con ordini indipendenti diano reti
    diverse (Proposizione C2: sotto monotonia è positiva se e solo se l'evento è sovradeterminato);
  - l'**ostruzione tra contesti**: due contesti che vedono le stesse reti ma ne scelgono di diverse.

Il modulo è indipendente dal dominio e non entra nei verdetti del core. È il risultato sopravvissuto della teoria dello
stillicidio causale (modello esteso L1-L2-L4): la parte di misura regge; la previsione sostanziale (la concrezione aumenta
la sovradeterminazione) è risultata vera solo in reti senza memoria e non distinguibile da un rinforzo hebbiano
(vedi docs/STILLICIDIO.md). Avvertenze emerse dalla revisione esterna:
  - con esiti stocastici congelati la sufficienza è raggiungibilità su un campione, non un intervento controfattuale
    pieno: per l'intervento vero, l'oracolo deve rigenerare la casualità e restituire una probabilità (``prob_sufficient``);
  - la minimalità tra livelli diversi (genitore o nonno) gonfia la sovradeterminazione "di profondità" al crescere
    dell'orizzonte: ``depth_of`` permette di separare i due tipi.
Enumerazione esatta: 2^|C| chiamate all'oracolo; il modulo rifiuta |C| > ``max_exact`` (predefinito 16).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, asdict
from typing import Callable, Hashable, Sequence


def _subsets_mask(n: int):
    return range(1 << n)


def minimal_sufficient_sets(C: Sequence[Hashable], sufficient: Callable[[frozenset], bool], *,
                            max_exact: int = 16) -> list[frozenset]:
    """Tutte le reti di cogenza per enumerazione esatta. Minimalità controllata contro TUTTI i sottoinsiemi propri,
    quindi corretta anche quando l'oracolo non è monotono."""
    C = list(C)
    n = len(C)
    if n > max_exact:
        raise ValueError(f"|C| = {n} supera max_exact = {max_exact}: usare random_order_estimate")
    suf = [bool(sufficient(frozenset(C[i] for i in range(n) if m >> i & 1))) for m in _subsets_mask(n)]
    out = []
    for m in _subsets_mask(n):
        if not suf[m]:
            continue
        minimal = True
        sub = (m - 1) & m
        while True:
            if sub != m and suf[sub]:
                minimal = False
                break
            if sub == 0:
                break
            sub = (sub - 1) & m
        if minimal:
            out.append(frozenset(C[i] for i in range(n) if m >> i & 1))
    return out


def greedy_net(C: Sequence[Hashable], sufficient: Callable[[frozenset], bool], order: Sequence[Hashable]) -> frozenset | None:
    """Eliminazione greedy (Lemma 3): parte da C e toglie un elemento alla volta, nell'ordine dato, se il resto basta.
    Sotto monotonia restituisce una rete minimale; senza monotonia può non esserlo."""
    S = set(C)
    if not sufficient(frozenset(S)):
        return None
    for x in order:
        S2 = S - {x}
        if sufficient(frozenset(S2)):
            S = S2
    return frozenset(S)


def random_order_estimate(C: Sequence[Hashable], sufficient: Callable[[frozenset], bool], *,
                          n_pairs: int = 50, seed: int = 0) -> dict:
    """Stimatore a ordini casuali della sovradeterminazione: frequenza di disaccordo tra due greedy con ordini
    indipendenti. È uno stimatore RUMOROSO (pilota O: con due soli ordini per evento non bastava); usare n_pairs alto."""
    rng = random.Random(seed)
    C = list(C)
    nets, dis = [], 0
    for _ in range(n_pairs):
        a = greedy_net(C, sufficient, rng.sample(C, len(C)))
        b = greedy_net(C, sufficient, rng.sample(C, len(C)))
        if a is None:
            return dict(sufficient=False, disagreement=None, distinct_nets=0)
        nets += [a, b]
        dis += a != b
    return dict(sufficient=True, disagreement=dis / n_pairs, distinct_nets=len(set(nets)))


@dataclass
class CogenzaReport:
    n_candidates: int
    nets: list
    overdetermined: bool
    event_class: str          # N, R, S
    depth_types: dict | None = None

    def to_dict(self) -> dict:
        d = asdict(self)
        d["nets"] = [sorted(map(str, s)) for s in self.nets]
        return d


def classify(p_full: float, p_empty: float, tau: float = 0.9) -> str:
    """Classe dell'evento: S se basta l'insieme vuoto, R se basta C, N altrimenti (soglia τ sulle probabilità)."""
    if p_empty >= tau:
        return "S"
    if p_full >= tau:
        return "R"
    return "N"


def analyze(C: Sequence[Hashable], sufficient: Callable[[frozenset], bool], *,
            prob_sufficient: Callable[[frozenset], float] | None = None, tau: float = 0.9,
            depth_of: Callable[[Hashable], int] | None = None, max_exact: int = 16) -> CogenzaReport:
    """Analisi completa di un evento. ``prob_sufficient`` (facoltativo) dà la probabilità di sufficienza con
    casualità rigenerata, per la classe; senza, la classe usa l'oracolo deterministico (probabilità 0 o 1)."""
    C = list(C)
    nets = minimal_sufficient_sets(C, sufficient, max_exact=max_exact)
    pf = prob_sufficient(frozenset(C)) if prob_sufficient else float(sufficient(frozenset(C)))
    pe = prob_sufficient(frozenset()) if prob_sufficient else float(sufficient(frozenset()))
    cls = classify(pf, pe, tau)
    dt = None
    if depth_of is not None and len(nets) > 1:
        # "profondità": le reti differiscono solo per la sostituzione di elementi con elementi a profondità diversa
        depths = [frozenset(depth_of(x) for x in s) for s in nets]
        dt = dict(multi_depth=sum(len(d) > 1 for d in depths), single_depth=sum(len(d) == 1 for d in depths))
    return CogenzaReport(n_candidates=len(C), nets=nets, overdetermined=len(nets) > 1, event_class=cls, depth_types=dt)


def obstruction(contexts: dict, sufficient: Callable[[frozenset], bool], C: Sequence[Hashable], *,
                orders: dict | None = None, seed: int = 0) -> dict:
    """Ostruzione tra contesti (Definizione 11, in senso debole: struttura ispirata ai fasci, non un fascio).
    ``contexts``: nome -> insieme di elementi visibili. Ogni contesto ricostruisce con greedy (ordine dato o casuale)
    sugli elementi visibili. C'è ostruzione se due contesti con ricostruzioni diverse vedono entrambi entrambe le reti."""
    rng = random.Random(seed)
    T = {}
    for name, vis in contexts.items():
        Cu = [x for x in C if x in vis]
        order = (orders or {}).get(name) or rng.sample(Cu, len(Cu))
        T[name] = greedy_net(Cu, sufficient, order)
    obs = []
    names = list(T)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = T[names[i]], T[names[j]]
            if a is None or b is None or a == b:
                continue
            both = set(contexts[names[i]]) & set(contexts[names[j]])
            if (a | b) <= both:
                obs.append((names[i], names[j]))
    return dict(reconstructions={k: (sorted(map(str, v)) if v is not None else None) for k, v in T.items()},
                obstructions=obs)
