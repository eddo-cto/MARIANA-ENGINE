"""Mariana — P5: grafo deterministico delle conseguenze sul rendiconto degli enti locali.

Archi fissi dalla legge (schemi del d.lgs. 118/2011, all. 10: prospetto dimostrativo del risultato di amministrazione,
composizione, verifica degli equilibri; prospetto di conciliazione delle relazioni dei revisori). Nodi = valori stampati
nel documento, estratti a parte (l'estrazione è il punto debole e si misura a parte: E1).
Dato un rilievo numerico (nodo X, valore stampato p, valore vero t) il modulo dice:
  - classe: refuso_locale | errore_propagato | non_decidibile;
  - conseguenze: nodi a valle il cui valore stampato differisce da quello ricalcolato con t;
  - esiti di legge che cambiano segno (E disponibile, W1, W2, W3).
Misura il peso di un vizio, non la sua esistenza (Delphi I15). Non cambia verdetti. Stdlib.
PREREG_P5 + addendum 1–10 (privati). v6: esiti_legge_possibili per i non decidibili. v5: fpv_af in I6, dis_preg nel riepilogo (I15/I15b)."""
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
    "I6": ("A", [(1, "cassa_31"), (1, "ra_tot"), (-1, "rp_tot"), (-1, "fpv_c"), (-1, "fpv_k"), (-1, "fpv_af")], True),
    "I7": ("E", [(1, "A"), (-1, "B"), (-1, "C"), (-1, "D")], True),
    "I8": ("O2", [(1, "O1"), (-1, "acc_c"), (-1, "vinc_c")], True),
    "I9": ("O3", [(1, "O2"), (-1, "var_acc_c")], True),
    "I10": ("Z2", [(1, "Z1"), (-1, "acc_k"), (-1, "vinc_k")], True),
    "I11": ("Z3", [(1, "Z2"), (-1, "var_acc_k")], True),
    "I12": ("W1", [(1, "O1"), (1, "Z1"), (1, "saldo_pf")], True),
    "I13": ("W2", [(1, "W1"), (-1, "acc_tot"), (-1, "vinc_tot")], True),
    "I14": ("W3", [(1, "W2"), (-1, "var_acc")], True),
    "I15": ("A", [(1, "saldo_comp"), (1, "saldo_fpv"), (1, "saldo_res"), (1, "av_appl"), (1, "av_non_appl"),
                 (1, "dis_preg")], False),
    "I12b": ("W1", [(1, "O1"), (1, "Z1")], False),   # variante: saldo attività finanziarie già in Z1 (addendum 8)
    "I15b": ("A", [(1, "saldo_comp"), (1, "saldo_res"), (1, "av_appl"), (1, "av_non_appl"), (1, "dis_preg")], False),   # riepilogo senza FPV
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
    "fpv_af": "FPV per incremento di attività finanziarie",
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
    "dis_preg": "disavanzo pregresso (es. da debito autorizzato e non contratto, segno negativo)",
}
NODI = tuple(ETICHETTE)
# v5 (addendum 9): righe che lo schema dell'ente può non avere (o non stampare quando sono zero).
# Se assenti valgono zero: un'assunzione sbagliata rompe un'identità (visibile), non ne fa reggere una falsa.
RIGHE_FACOLTATIVE = ("pag_az_esec", "fpv_af", "dis_preg", "av_non_appl")


def _con_facoltative(nodi: dict) -> tuple:
    v = {k: _D(x) for k, x in nodi.items() if x is not None}
    assunte = [n for n in RIGHE_FACOLTATIVE if n not in v]
    for n in assunte:
        v[n] = Decimal(0)
    return v, assunte


def _D(x):
    if x is None:
        return None
    return x if isinstance(x, Decimal) else Decimal(str(x))


def _tol(idn: str) -> Decimal:
    der, termini, _ = IDENTITA[idn]
    return Decimal("0.01") * (len(termini) + 1)


def verifica(nodi: dict) -> dict:
    """Per ogni identità: 'regge' | 'rotta' (con differenza) | 'non_valutabile' (nodi mancanti)."""
    v, _ = _con_facoltative(nodi)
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


# v2: archi di legge tra prospetti (dipendenze con coefficiente noto, non identità tra cifre stampate).
# nodo -> {origine: [(coefficiente, bersaglio)]}; "PARTE" = O1 se parte corrente, Z1 se capitale.
ARCHI_LEGGE = {
    "fpv_c": {"_": [(-1, "O1"), (-1, "saldo_fpv")]},
    "fpv_k": {"_": [(-1, "Z1"), (-1, "saldo_fpv")]},
    "fpv_af": {"_": [(-1, "saldo_pf"), (-1, "saldo_fpv")]},   # v5 (addendum 9): C/1 variazioni attività finanziarie
    "ra_res": {"riaccertamento": [(1, "saldo_res")], "cassa": [(-1, "risc_res")]},
    "rp_res": {"riaccertamento": [(-1, "saldo_res")], "cassa": [(-1, "pag_res")]},
    "risc_res": {"cassa": [(-1, "ra_res")]},
    "pag_res": {"cassa": [(-1, "rp_res")]},
    "risc_comp": {"cassa": [(-1, "ra_comp")], "competenza": [(1, "saldo_comp"), (1, "PARTE")]},
    "pag_comp": {"cassa": [(-1, "rp_comp")], "competenza": [(-1, "saldo_comp"), (-1, "PARTE")]},
    "ra_comp": {"cassa": [(-1, "risc_comp")], "competenza": [(1, "saldo_comp"), (1, "PARTE")]},
    "rp_comp": {"cassa": [(-1, "pag_comp")], "competenza": [(-1, "saldo_comp"), (-1, "PARTE")]},
    # addendum 8 (a): composizione <-> equilibri
    # addendum 8b: verso la composizione solo se l'errore è nel dato di partenza ("composizione")
    "acc_c": {"equilibri": [], "composizione": [(1, "B")]}, "acc_k": {"equilibri": [], "composizione": [(1, "B")]},
    "var_acc_c": {"equilibri": [], "composizione": [(1, "B")]},
    "var_acc_k": {"equilibri": [], "composizione": [(1, "B")]},
    "vinc_c": {"equilibri": [], "composizione": [(1, "C")]}, "vinc_k": {"equilibri": [], "composizione": [(1, "C")]},
    "B": {"pregresso": [], "bilancio": [(1, "PARTE_ACC")], "rendiconto": [(1, "PARTE_VAR")]},
    "C": {"pregresso": [], "bilancio": [(1, "PARTE_VINC")]},
    # v7 (addendum 11): avanzo applicato. Errore solo nella stampa del riepilogo -> nessun arco; errore nell'importo
    # applicato -> utilizzo del risultato negli equilibri (O1 se parte corrente, Z1 se capitale) e avanzo non applicato
    # ridotto della stessa cifra (residuo del risultato precedente). Nessuna origine predefinita.
    "av_appl": {"riepilogo": [], "rendiconto": [(1, "PARTE"), (-1, "av_non_appl")]},
}
_PARTE = {"PARTE": ("O1", "Z1"), "PARTE_ACC": ("acc_c", "acc_k"), "PARTE_VAR": ("var_acc_c", "var_acc_k"),
          "PARTE_VINC": ("vinc_c", "vinc_k")}
ORIGINE_PREDEFINITA = {"fpv_c": "_", "fpv_k": "_", "fpv_af": "_", "ra_res": "riaccertamento", "rp_res": "riaccertamento",
                       "acc_c": "equilibri", "acc_k": "equilibri", "var_acc_c": "equilibri", "var_acc_k": "equilibri",
                       "vinc_c": "equilibri", "vinc_k": "equilibri",
                       "B": "pregresso", "C": "pregresso"}
_DERIVATO = {d: i for i, (d, _, pr) in IDENTITA.items() if pr}


def _archi(x: str, origine, parte):
    """Bersagli degli archi di legge per il rilievo; None se servono origine/parte non dichiarate."""
    sc = ARCHI_LEGGE.get(x)
    if not sc:
        return []
    o = origine or ORIGINE_PREDEFINITA.get(x)
    if o not in sc:
        return None
    out = []
    for c, b in sc[o]:
        if b in _PARTE:
            if parte not in ("corrente", "capitale"):
                return None
            b = _PARTE[b][0 if parte == "corrente" else 1]
        out.append((c, b))
    return out


def _ricalcola_tutto(v: dict, fissi: set) -> dict:
    """Ricalcola i derivati dai termini (punto fisso); i nodi in `fissi` e quelli con termini mancanti restano."""
    w = dict(v)
    for _ in range(len(_DERIVATO) + 1):
        cambiato = False
        for d, idn in _DERIVATO.items():
            if d in fissi:
                continue
            termini = IDENTITA[idn][1]
            if any(n not in w for _, n in termini):
                continue
            nuovo = sum(c * w[n] for c, n in termini)
            if w.get(d) != nuovo:
                w[d] = nuovo; cambiato = True
        if not cambiato:
            break
    return w


def _adattamento(v: dict, ids: list) -> Decimal:
    tot = Decimal(0)
    for idn in ids:
        der, termini, _ = IDENTITA[idn]
        tot += abs(v[der] - sum(c * v[n] for c, n in termini))
    return tot


def analizza(nodi: dict, x: str, p, t, origine=None, parte=None) -> dict:
    """Rilievo: nodo x stampato p, vero t (v2, PREREG_P5 addendum 6).
    origine: 'cassa' | 'competenza' | 'riaccertamento' per flussi e residui; parte: 'corrente' | 'capitale'."""
    vuoto = {"nodo": x, "conseguenze": [], "conseguenze_se_propagato": [], "a_valle_non_stampati": [],
             "esiti_legge": [], "esiti_legge_possibili": []}
    if x not in ETICHETTE:
        return {**vuoto, "classe": "non_decidibile", "motivo": f"nodo sconosciuto: {x}"}
    v, assunte = _con_facoltative(nodi)
    vuoto["righe_assunte_zero"] = assunte
    p, t = _D(p), _D(t)
    v[x] = p
    def _valutabile(i):
        der, termini, _ = IDENTITA[i]
        return der in v and all(n in v for _, n in termini)
    ids = [i for i, (der, termini, _) in IDENTITA.items()        # identità in cui x è termine (addendum 6b)
           if der != x and any(n == x for _, n in termini) and _valutabile(i)]
    if not ids:                                                  # nodo terminale: l'identità che lo definisce
        ids = [i for i, (der, _, _) in IDENTITA.items() if der == x and _valutabile(i)]
    vt0 = dict(v); vt0[x] = t
    def _res(w, i):
        der, termini, _ = IDENTITA[i]
        return abs(w[der] - sum(c * w[n] for c, n in termini))
    ids = [i for i in ids if 2 * min(_res(v, i), _res(vt0, i)) <= max(_res(v, i), _res(vt0, i))]   # addendum 7 (iii)
    if not ids:
        classe, motivo = "non_decidibile", "nessuna identità valutabile distingue le due ipotesi"
    else:
        vt = dict(v); vt[x] = t
        fp, ft = _adattamento(v, ids), _adattamento(vt, ids)
        tol = sum(_tol(i) for i in ids)
        if ft + tol < fp:
            classe, motivo = "refuso_locale", "le identità che contengono la voce tornano meglio con il valore vero"
        elif fp + tol < ft:
            classe, motivo = "errore_propagato", "le cifre collegate sono coerenti con il valore stampato"
        else:
            classe, motivo = "non_decidibile", "valore stampato e vero si adattano allo stesso modo"
    archi = _archi(x, origine, parte)
    if archi is None:
        out = {**vuoto, "classe": classe if classe == "refuso_locale" else "non_decidibile",
               "motivo": motivo + "; per questa voce serve l'origine dell'errore (cassa/competenza) e la parte"}
        if out["classe"] == "non_decidibile":                 # v6 (addendum 10): nessuna astensione silenziosa
            out["esiti_legge_possibili"] = _esiti_possibili(v, x, p, t, origine, parte)
        return out
    dif = _propaga(x, t - p, archi)
    cons, non_val = [], []
    for n in NODI:
        d = dif.get(n, Decimal(0))
        if n == x or abs(d) < Decimal("0.01"):
            continue
        if n not in v or n in assunte:
            non_val.append(n); continue
        cons.append({"nodo": n, "etichetta": ETICHETTE[n], "stampato": str(v[n]), "ricalcolato": str(v[n] + d),
                     "delta": str(d)})
    esiti = [{"nodo": c["nodo"], "etichetta": c["etichetta"], "stampato": c["stampato"], "ricalcolato": c["ricalcolato"]}
             for c in cons if c["nodo"] in ESITI_LEGGE and (Decimal(c["stampato"]) < 0) != (Decimal(c["ricalcolato"]) < 0)]
    esito_x = ([{"nodo": x, "etichetta": ETICHETTE[x], "stampato": str(p), "ricalcolato": str(t)}]   # addendum 7 (ii)
               if x in ESITI_LEGGE and (p < 0) != (t < 0) else [])
    out = {**vuoto, "classe": classe, "motivo": motivo, "a_valle_non_stampati": non_val}
    if classe == "errore_propagato":
        out["conseguenze"], out["esiti_legge"] = cons, esito_x + esiti
    else:
        out["conseguenze_se_propagato"] = cons
        out["esiti_legge"] = esito_x
        if classe == "non_decidibile":                        # v6 (addendum 10)
            gia = {e["nodo"] for e in esito_x}
            out["esiti_legge_possibili"] = [e for e in _esiti_possibili(v, x, p, t, origine, parte)
                                            if e["nodo"] not in gia]
    return out


def _propaga(x: str, delta, archi) -> dict:
    """Differenze propagate (addendum 7 (i)): archi di legge, poi punto fisso sui derivati."""
    dif = {x: delta}
    for c, b in archi:
        dif[b] = dif.get(b, Decimal(0)) + c * delta
    fissi = set(dif)
    for _ in range(len(_DERIVATO) + 1):
        cambiato = False
        for d, idn in _DERIVATO.items():
            if d in fissi:
                continue
            nuovo = sum(c * dif.get(n, Decimal(0)) for c, n in IDENTITA[idn][1])
            if nuovo != dif.get(d, Decimal(0)):
                dif[d] = nuovo; cambiato = True
        if not cambiato:
            break
    return dif


def _varianti(x: str, origine, parte) -> list:
    """Combinazioni (origine, parte) ammesse per la voce, ristrette a quelle dichiarate."""
    sc = ARCHI_LEGGE.get(x)
    if not sc:
        return [(None, None)]
    origini = [origine] if origine in sc else list(sc)
    out = []
    for o in origini:
        serve_parte = any(b in _PARTE for _, b in sc[o])
        parti = ([parte] if parte in ("corrente", "capitale") else ["corrente", "capitale"]) if serve_parte else [None]
        out += [(o, q) for q in parti]
    return out


def _esiti_possibili(v: dict, x: str, p, t, origine, parte) -> list:
    """Esiti di legge che cambiano segno in almeno una variante ammissibile (solo per i non decidibili)."""
    trovati = {}
    for o, q in _varianti(x, origine, parte):
        archi = _archi(x, o, q)
        if archi is None:
            continue
        dif = _propaga(x, t - p, archi)
        for n in ESITI_LEGGE:
            if n == x or n not in v:
                continue
            d = dif.get(n, Decimal(0))
            if abs(d) >= Decimal("0.01") and (v[n] < 0) != (v[n] + d < 0):
                trovati.setdefault(n, {"nodo": n, "etichetta": ETICHETTE[n], "stampato": str(v[n]),
                                       "ricalcolato": str(v[n] + d), "varianti": []})["varianti"].append(
                                           {"origine": o, "parte": q})
    return list(trovati.values())
