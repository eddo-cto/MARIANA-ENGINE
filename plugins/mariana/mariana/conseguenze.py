"""Mariana — P5: grafo deterministico delle conseguenze sul rendiconto degli enti locali.

Archi fissi dalla legge (schemi del d.lgs. 118/2011, all. 10: prospetto dimostrativo del risultato di amministrazione,
composizione, verifica degli equilibri; prospetto di conciliazione delle relazioni dei revisori). Nodi = valori stampati
nel documento, estratti a parte (l'estrazione è il punto debole e si misura a parte: E1).
Dato un rilievo numerico (nodo X, valore stampato p, valore vero t) il modulo dice:
  - classe: refuso_locale | errore_propagato | non_decidibile;
  - conseguenze: nodi a valle il cui valore stampato differisce da quello ricalcolato con t;
  - esiti di legge che cambiano segno (E disponibile, W1, W2, W3).
Misura il peso di un vizio, non la sua esistenza (Delphi I15). Non cambia verdetti. Stdlib.
PREREG_P5 + addendum 1–3 (privati)."""
from __future__ import annotations

from decimal import Decimal

# id -> (derivato, [(coefficiente, nodo)], propaga)
# derivato = somma dei termini. I15 è solo di controllo.
IDENTITA = {
    "I1": ("cassa_31", [(1, "cassa_1_1"), (1, "risc_tot"), (-1, "pag_tot"), (-1, "pag_az_esec")], True),
    "I2": ("risc_tot", [(1, "risc_res"), (1, "risc_comp")], True),
    "I3": ("pag_tot", [(1, "pag_res"), (1, "pag_comp")], True),
    "I4": ("ra_tot", [(1, "ra_res"), (1, "ra_comp")], True),
    "I5": ("rp_tot", [(1, "rp_res"), (1, "rp_comp")], True),
    "I6": ("A", [(1, "cassa_31"), (1, "ra_tot"), (-1, "rp_tot"), (-1, "fpv_c"), (-1, "fpv_k")], True),
    "I7": ("E", [(1, "A"), (-1, "B"), (-1, "C"), (-1, "D")], True),
    "I8": ("O2", [(1, "O1"), (-1, "acc_c"), (-1, "vinc_c")], True),
    "I9": ("O3", [(1, "O2"), (-1, "var_acc_c")], True),
    "I10": ("Z2", [(1, "Z1"), (-1, "acc_k"), (-1, "vinc_k")], True),
    "I11": ("Z3", [(1, "Z2"), (-1, "var_acc_k")], True),
    "I12": ("W1", [(1, "O1"), (1, "Z1"), (1, "saldo_pf")], True),
    "I13": ("W2", [(1, "W1"), (-1, "acc_tot"), (-1, "vinc_tot")], True),
    "I14": ("W3", [(1, "W2"), (-1, "var_acc")], True),
    "I15": ("A", [(1, "saldo_comp"), (1, "saldo_fpv"), (1, "saldo_res"), (1, "av_appl"), (1, "av_non_appl")], False),
    "I16": ("acc_tot", [(1, "acc_c"), (1, "acc_k")], True),
    "I17": ("vinc_tot", [(1, "vinc_c"), (1, "vinc_k")], True),
    "I18": ("var_acc", [(1, "var_acc_c"), (1, "var_acc_k")], True),
}
ESITI_LEGGE = ("E", "W1", "W2", "W3")
ETICHETTE = {
    "cassa_1_1": "fondo cassa al 1° gennaio", "risc_res": "riscossioni in conto residui",
    "risc_comp": "riscossioni in conto competenza", "risc_tot": "riscossioni totali",
    "pag_res": "pagamenti in conto residui", "pag_comp": "pagamenti in conto competenza",
    "pag_tot": "pagamenti totali", "pag_az_esec": "pagamenti per azioni esecutive non regolarizzate",
    "cassa_31": "fondo di cassa al 31 dicembre", "ra_res": "residui attivi da residui",
    "ra_comp": "residui attivi da competenza", "ra_tot": "residui attivi totali",
    "rp_res": "residui passivi da residui", "rp_comp": "residui passivi da competenza",
    "rp_tot": "residui passivi totali", "fpv_c": "FPV per spese correnti", "fpv_k": "FPV per spese in conto capitale",
    "A": "risultato di amministrazione (A)", "B": "parte accantonata (B)", "C": "parte vincolata (C)",
    "D": "parte destinata agli investimenti (D)", "E": "parte disponibile (E)",
    "O1": "O1 risultato di competenza di parte corrente", "acc_c": "risorse accantonate di parte corrente",
    "vinc_c": "risorse vincolate di parte corrente", "O2": "O2 equilibrio di bilancio di parte corrente",
    "var_acc_c": "variazione accantonamenti di parte corrente", "O3": "O3 equilibrio complessivo di parte corrente",
    "Z1": "Z1 risultato di competenza in c/capitale", "acc_k": "risorse accantonate in c/capitale",
    "vinc_k": "risorse vincolate in c/capitale", "Z2": "Z2 equilibrio di bilancio in c/capitale",
    "var_acc_k": "variazione accantonamenti in c/capitale", "Z3": "Z3 equilibrio complessivo in c/capitale",
    "saldo_pf": "saldo partite finanziarie", "W1": "W1 risultato di competenza",
    "acc_tot": "risorse accantonate (totale)", "vinc_tot": "risorse vincolate (totale)", "W2": "W2 equilibrio di bilancio",
    "var_acc": "variazione accantonamenti (totale)", "W3": "W3 equilibrio complessivo",
    "saldo_comp": "saldo gestione competenza", "saldo_fpv": "saldo FPV", "saldo_res": "saldo gestione residui",
    "av_appl": "avanzo esercizi precedenti applicato", "av_non_appl": "avanzo esercizi precedenti non applicato",
}
NODI = tuple(ETICHETTE)


def _D(x):
    if x is None:
        return None
    return x if isinstance(x, Decimal) else Decimal(str(x))


def _tol(idn: str) -> Decimal:
    der, termini, _ = IDENTITA[idn]
    return Decimal("0.01") * (len(termini) + 1)


def verifica(nodi: dict) -> dict:
    """Per ogni identità: 'regge' | 'rotta' (con differenza) | 'non_valutabile' (nodi mancanti)."""
    v = {k: _D(x) for k, x in nodi.items() if x is not None}
    out = {}
    for idn, (der, termini, _) in IDENTITA.items():
        manca = [n for n in [der] + [t for _, t in termini] if n not in v]
        if manca:
            out[idn] = {"stato": "non_valutabile", "mancano": manca}
            continue
        diff = v[der] - sum(c * v[t] for c, t in termini)
        out[idn] = {"stato": "regge" if abs(diff) <= _tol(idn) else "rotta", "differenza": str(diff)}
    return out


def _a_valle(x: str) -> list:
    """Identità propaganti in cui x è termine (non derivato)."""
    return [i for i, (der, termini, prop) in IDENTITA.items() if prop and der != x and any(t == x for _, t in termini)]


def chiusura(x: str) -> list:
    """Nodi derivati raggiungibili da x seguendo gli archi orientati, in ordine di calcolo."""
    visti, coda, ordine = {x}, [x], []
    while coda:
        n = coda.pop(0)
        for i in _a_valle(n):
            d = IDENTITA[i][0]
            if d not in visti:
                visti.add(d); ordine.append(d); coda.append(d)
    return ordine


def _ricalcola(v: dict, x: str, t: Decimal) -> tuple:
    """Valori a valle di x ricalcolati con x=t; tolleranza accumulata per nodo."""
    w = dict(v); w[x] = t
    tol = {x: Decimal(0)}
    ordine = chiusura(x)
    for _ in range(len(ordine) + 1):   # punto fisso: un derivato può dipendere da più rami
        cambiato = False
        for d in ordine:
            idn = next(i for i, (der, _, pr) in IDENTITA.items() if pr and der == d)
            termini = IDENTITA[idn][1]
            if any(n not in w for _, n in termini):
                continue
            nuovo = sum(c * w[n] for c, n in termini)
            tt = _tol(idn) + sum(tol.get(n, Decimal(0)) for _, n in termini)
            if w.get(d) != nuovo or tol.get(d) != tt:
                w[d], tol[d], cambiato = nuovo, tt, True
        if not cambiato:
            break
    return w, tol


def _reggono(v: dict, ids: list) -> bool | None:
    ok = []
    for idn in ids:
        der, termini, _ = IDENTITA[idn]
        if der not in v or any(n not in v for _, n in termini):
            continue
        ok.append(abs(v[der] - sum(c * v[n] for c, n in termini)) <= _tol(idn))
    return all(ok) if ok else None


def analizza(nodi: dict, x: str, p, t) -> dict:
    """Rilievo: nodo x stampato p, vero t. Ritorna classe, conseguenze, esiti di legge, motivazione."""
    if x not in ETICHETTE:
        return {"classe": "non_decidibile", "motivo": f"nodo sconosciuto: {x}", "conseguenze": [], "esiti_legge": []}
    v = {k: _D(y) for k, y in nodi.items() if y is not None}
    p, t = _D(p), _D(t)
    v[x] = p
    valle = _a_valle(x)
    con_p = _reggono(v, valle)
    vt = dict(v); vt[x] = t
    con_t = _reggono(vt, valle)
    if con_p is None:
        classe, motivo = "non_decidibile", "nessuna identità a valle valutabile (nodi mancanti o nodo terminale)"
    elif con_t and not con_p:
        classe, motivo = "refuso_locale", "le identità a valle tornano con il valore vero, non con quello stampato"
    elif con_p and not con_t:
        classe, motivo = "errore_propagato", "le cifre a valle sono coerenti con il valore stampato"
    else:
        classe, motivo = "non_decidibile", f"identità a valle: con stampato {con_p}, con vero {con_t}"
    w, tol = _ricalcola(v, x, t)
    cons, non_val = [], []
    for d in chiusura(x):
        if d not in v:
            if d in w and d != x:
                non_val.append(d)
            continue
        if d in w and abs(w[d] - v[d]) > tol.get(d, Decimal("0.01")):
            cons.append({"nodo": d, "etichetta": ETICHETTE[d], "stampato": str(v[d]), "ricalcolato": str(w[d]),
                         "delta": str(w[d] - v[d])})
    esiti = []
    for e in ESITI_LEGGE:
        if e in v and e in w and (v[e] < 0) != (w[e] < 0):
            esiti.append({"nodo": e, "etichetta": ETICHETTE[e], "stampato": str(v[e]), "ricalcolato": str(w[e])})
    return {"nodo": x, "classe": classe, "motivo": motivo, "conseguenze": cons,
            "a_valle_non_stampati": non_val, "esiti_legge": esiti}
