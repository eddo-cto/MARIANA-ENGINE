"""Mariana — P3: prove eseguibili per tipo di proposizione (coerenza, temporale, presenza).

Il codice controlla sul testo ciò che il rilievo afferma nella sua `proposizione` (P2) e annota la prova:
  "regge"          il testo conferma l'affermazione del rilievo;
  "incoerente"     la proposizione contraddice sé stessa (affermato = atteso): forma sbagliata, accusa da leggere;
  "non_eseguibile" la forma non è controllabile in modo deterministico (con il motivo).
Regole v1, preregistrate (calibrazioni private, PREREG_P3):
  coerenza   due numeri singoli (affermato, atteso): uguali -> smentita; diversi e entrambi nel testo (nelle pagine
             dichiarate, se il testo ha marcatori di pagina) -> regge; altrimenti non_eseguibile.
  temporale  due date o anni: uguali -> smentita; diversi e l'affermato nel testo (pagine dichiarate) -> regge.
  presenza   solo l'alternativa non sciolta "x/y" citata letteralmente -> regge; l'assenza generica non si dimostra.
Effetto sui verdetti (v3): nessuno. "incoerente" (affermato = atteso) è segnalato nei flag; "regge" prova la premessa, non il difetto.
Stdlib; nessuna chiamata a modelli."""
from __future__ import annotations

import re
from datetime import date

from .grounding import normalize
from .prove import numeri_testo
from . import proposizione as P

_PAG = re.compile(r"\[pagina\s*(\d+)\]", re.I)
_DATA = re.compile(r"\b(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})\b")
_ANNO = re.compile(r"^\s*((?:19|20)\d{2})\s*$")
_MESI = {m: i + 1 for i, m in enumerate(["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
                                          "agosto", "settembre", "ottobre", "novembre", "dicembre"])}
_DATA_L = re.compile(r"\b(\d{1,2})\s+(" + "|".join(_MESI) + r")\s+(\d{4})\b", re.I)
_ALTERNATIVA = re.compile(r"^\s*[^\W\d_][\w ']{0,40}/[\w ']{1,40}\s*$")


def _pagine_testo(source: str) -> dict:
    """{numero di pagina: testo della pagina} se il testo ha marcatori [pagina NN]; altrimenti {}."""
    marks = list(_PAG.finditer(source or ""))
    out = {}
    for i, m in enumerate(marks):
        fine = marks[i + 1].start() if i + 1 < len(marks) else len(source)
        out.setdefault(int(m.group(1)), "")
        out[int(m.group(1))] += source[m.end():fine]
    return out


def _dichiarate(prop: dict) -> set:
    return {int(x) for x in P.pagine(prop)}


def _ambito(source: str, prop: dict):
    """Testo su cui cercare: le pagine dichiarate se il testo è marcato e il rilievo le dichiara; altrimenti tutto.
    Restituisce (testo, vincolato_alle_pagine)."""
    pag = _pagine_testo(source)
    dich = _dichiarate(prop)
    if pag and dich and any(d in pag for d in dich):
        return "".join(pag[d] for d in sorted(dich) if d in pag), True
    return source, False


def _numero_nel(x: float, text: str) -> bool:
    return round(x, 9) in numeri_testo(text) or round(abs(x), 9) in numeri_testo(text)


def _data(v):
    """date | ('anno', int) | None."""
    s = P._testo(v) if v is not None else ""
    m = _DATA.search(s)
    if m:
        try:
            return date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            return None
    m = _DATA_L.search(s)
    if m:
        try:
            return date(int(m.group(3)), _MESI[m.group(2).lower()], int(m.group(1)))
        except ValueError:
            return None
    m = _ANNO.match(s)
    return ("anno", int(m.group(1))) if m else None


def _data_nel(d, text: str) -> bool:
    if isinstance(d, tuple):
        return float(d[1]) in numeri_testo(text)
    for m in _DATA.finditer(text):
        try:
            if date(int(m.group(3)), int(m.group(2)), int(m.group(1))) == d:
                return True
        except ValueError:
            pass
    for m in _DATA_L.finditer(text):
        try:
            if date(int(m.group(3)), _MESI[m.group(2).lower()], int(m.group(1))) == d:
                return True
        except ValueError:
            pass
    return False


_IMPORTO = re.compile(r"-?\d{1,3}(?:\.\d{3})+(?:,\d+)?|-?\d+,\d+|-?\d{5,}")


def _importo(v):
    """v1.1 (preregistrata dopo lo sviluppo su Verona, prima del SAL): un numero singolo, oppure l'UNICO importo
    (decimali o almeno 5 cifre) contenuto in una frase. Numeri piccoli esclusi (es. "14 caratteri")."""
    n = P.numero(v)
    if n is not None:
        return n
    toks = _IMPORTO.findall(P._testo(v) if v is not None else "")
    return P.numero(toks[0]) if len(toks) == 1 else None


def _f(x: float) -> str:
    s = f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s[:-3] if s.endswith(",00") else s


def prova_coerenza(prop: dict, source: str):
    a, b = _importo(prop.get("valore_affermato")), _importo(prop.get("valore_atteso"))
    if a is None or b is None:
        return "non_eseguibile", "affermato e atteso non sono due importi singoli"
    if a == b:
        return "smentita", f"affermato e atteso coincidono ({_f(a)}): nessuna incoerenza"
    testo, vincolo = _ambito(source, prop)
    dove = "nelle pagine dichiarate" if vincolo else "nel testo"
    manca = [x for x in (a, b) if not _numero_nel(x, testo)]
    if manca:
        return "non_eseguibile", f"{', '.join(_f(x) for x in manca)} non compare {dove} (forse un valore calcolato)"
    etich = [e for e in (prop.get("etichette") or [])]
    if len(etich) < 2 or not all(_parole_etichetta(e) for e in etich[:2]):
        return "non_eseguibile", "etichette mancanti: non si può verificare a quale voce si riferisce ciascun importo"
    lontani = [f"{_f(x)} («{e}»)" for x, e in ((a, etich[0]), (b, etich[1])) if not _vicino(x, e, testo)]
    if lontani:
        return "non_eseguibile", "etichetta non vicina all'importo: " + "; ".join(lontani)
    return "regge", (f"{_f(a)} («{etich[0]}») e {_f(b)} («{etich[1]}») compaiono {dove}, ciascuno accanto alla sua "
                     f"etichetta, e sono diversi")


_GENERICHE = {"importo", "importi", "valore", "valori", "totale", "totali", "euro", "della", "delle", "degli",
              "nella", "nelle", "rispetto", "tabella", "pagina", "esercizio", "dato", "dati", "somma"}


def _parole_etichetta(e: str) -> set:
    """v4: parole significative (>= 5 lettere, non generiche) di un'etichetta stampata."""
    return {w for w in re.findall(r"[a-zà-ù]{5,}", normalize(e or "")) if w not in _GENERICHE}


def _vicino(x: float, etichetta: str, testo: str, raggio: int = 2) -> bool:
    """v4: l'importo compare in una riga con l'etichetta nella stessa riga o entro `raggio` righe."""
    righe = testo.splitlines()
    parole = _parole_etichetta(etichetta)
    for i, riga in enumerate(righe):
        if round(x, 9) in numeri_testo(riga) or round(abs(x), 9) in numeri_testo(riga):
            ctx = normalize(" ".join(righe[max(0, i - raggio):i + raggio + 1]))
            if any(w in ctx for w in parole):
                return True
    return False


def prova_temporale(prop: dict, source: str):
    a, b = _data(prop.get("valore_affermato")), _data(prop.get("valore_atteso"))
    if a is None or b is None:
        return "non_eseguibile", "affermato e atteso non sono due date o due anni"
    if type(a) is not type(b):
        return "non_eseguibile", "una data e un anno: non confrontabili"
    if a == b:
        return "smentita", "affermato e atteso coincidono: nessuna incoerenza temporale"
    testo, vincolo = _ambito(source, prop)
    if not _data_nel(a, testo):
        return "non_eseguibile", "l'affermato non compare " + ("nelle pagine dichiarate" if vincolo else "nel testo")
    return "regge", "l'affermato compare nel testo ed è diverso dall'atteso"


def _cerca(termini: list, source: str):
    """v2: per un'assenza dichiarata, cerca i termini nel testo intero. Pagine in cui compaiono."""
    pag = _pagine_testo(source)
    trovati = {}
    for term in termini:
        n = normalize(term)
        if len(n) < 4:
            continue
        if pag:
            dove = sorted(k for k, v in pag.items() if n in normalize(v))
        else:
            dove = [0] if n in normalize(source) else []
        if dove:
            trovati[term] = dove
    return trovati


def prova_presenza(prop: dict, source: str):
    raw = str(prop.get("valore_affermato") or "")
    if not raw or not _ALTERNATIVA.match(raw):
        termini = [t for t in (prop.get("cerca") or []) if len(normalize(t)) >= 4]
        if not termini:
            return "non_eseguibile", "l'assenza di un contenuto non si dimostra con il codice (nessun termine in cerca)"
        trovati = _cerca(termini, source)
        if not trovati:
            return "regge", "nessuno dei termini cercati compare nel testo: " + ", ".join(f"«{t}»" for t in termini)
        return "non_eseguibile", "termini presenti, da leggere: " + "; ".join(
            f"«{t}» a pagina {', '.join(map(str, d))}" if d != [0] else f"«{t}»" for t, d in trovati.items())
    testo, vincolo = _ambito(source, prop)
    if normalize(raw) in normalize(testo):
        return "regge", f"l'alternativa non sciolta «{raw.strip()}» compare letterale nel testo"
    return "non_eseguibile", "l'alternativa dichiarata non compare letterale " + (
        "nelle pagine dichiarate" if vincolo else "nel testo")


PROVE = {"coerenza": prova_coerenza, "temporale": prova_temporale, "presenza": prova_presenza}


def _importi_accusa_mancanti(prop: dict, accusa: str) -> list:
    """v3: importi (decimali o >= 5 cifre) citati nell'accusa che non compaiono in nessun campo della proposizione."""
    campi = " ".join(P._testo(prop.get(k)) for k in ("oggetto", "valore_affermato", "valore_atteso", "regola",
                                                     "conseguenza") if prop.get(k) is not None)
    campi += " " + " ".join(P._testo(x) for x in (prop.get("altri_valori") or []))
    nella_prop = {P.numero(x) for x in _IMPORTO.findall(campi)} - {None}
    out = []
    for tok in _IMPORTO.findall(accusa or ""):
        n = P.numero(tok)
        if n is not None and n not in nella_prop and abs(n) not in nella_prop and tok not in out:
            out.append(tok)
    return out


def esegui(prop, source: str, accusa: str = None):
    """(esito, motivo) per una proposizione valida; None se il tipo non ha prova P3.
    v3: con `accusa`, se l'accusa cita importi assenti dalla proposizione la prova non si esegue (proposizione parziale:
    certificherebbe una premessa vera perdendo il punto dell'accusa). Valori coincidenti -> "incoerente", non smentita."""
    if not isinstance(prop, dict):
        return None
    f = PROVE.get(prop.get("tipo"))
    if f is None:
        return None
    if accusa is not None:
        manca = _importi_accusa_mancanti(prop, accusa)
        if manca:
            return "non_eseguibile", ("proposizione parziale: l'accusa cita importi assenti dalla proposizione ("
                                      + ", ".join(manca[:4]) + ("…" if len(manca) > 4 else "") + ")")
    try:
        esito, motivo = f(prop, source or "")
    except Exception as e:  # un rilievo malformato non deve far cadere il core
        return "non_eseguibile", f"prova non eseguibile: {type(e).__name__}"
    if esito == "smentita":
        return "incoerente", "proposizione incoerente: " + motivo + " (l'accusa può restare valida: leggere)"
    return esito, motivo


def enforce_prove_tipo(findings: list, source_text: str) -> list:
    """P3 nel core: annota la prova per tipo; segnala (senza cambiare verdetti) le proposizioni incoerenti.
    Aggiunge (solo annotazione) la contraddizione ancorata per i calcoli senza prova strutturata e le norme citate
    estratte dall'oracolo legale (senza fetcher ufficiale: 'non verificata', mai un'asserzione dalla memoria)."""
    from .schema import Verdict
    from .prove import contraddizione_ancorata
    from .legal_oracle import extract_citations
    CONDEMNING = (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED, Verdict.PENDING)
    notes = []
    for f in findings:
        prop = getattr(f, "proposizione", None)
        out = {}
        r = esegui(prop, source_text, getattr(f.accusation, "text", "") or "")
        if r is not None:
            out["esito"], out["motivo"] = r
            from .taratura_p3 import TARATURA_ID
            out["taratura"] = TARATURA_ID
        elif isinstance(prop, dict) and prop.get("tipo") == "calcolo" and not getattr(f.accusation, "execution", None):
            ok, det = contraddizione_ancorata(getattr(f.accusation, "evidence", "") or "", source_text)
            out["contraddizione"] = {"ancorata": bool(ok), "dettaglio": det}
        fonti = " ".join(str(x) for x in ((prop or {}).get("fonte_regola") if isinstance(prop, dict) else None,
                                         getattr(f, "authority_cited", None)) if x)
        cit = extract_citations(fonti) if fonti else []
        if cit:
            out["norme"] = [{"citazione": c.raw, "stato": "non_verificata",
                             "nota": "nessun fetcher ufficiale collegato"} for c in cit]
        if not out:
            continue
        f.prova_tipo = out
        if out.get("esito") == "incoerente" and f.verdict in CONDEMNING:   # v3: segnalazione, nessun cambio di verdetto
            notes.append(f.id)
    return notes
