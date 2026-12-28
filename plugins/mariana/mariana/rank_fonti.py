"""
rank_fonti.py — rank ancorato delle fonti (lotto R1, dai gold rank1-rank3; docs/RANK_FONTI.md).

Ogni rilievo può dichiarare il codice del dato su cui poggia (`source_code`):
  A  chi parla:            A1 autorità e versione autentica · A2 autorità, versione non autentica · A3 terzo istituzionale
                           · A4 terzo generalista · A5 interessato o anonimo · A9 non determinabile
  H  distanza dal fatto:   H0 letto nel documento che lo produce · H1 letto in chi lo riporta · H2 più passaggi
                           · H9 non letto (dato dal modello senza lettura) o provenienza ignota
  V  validità temporale:   Vok · V? · Vx (versione superata o rettificata)
  R  tipo di fatto:        R1 anteriore al limite del modello e molto ripreso · R2 anteriore e poco ripreso
                           · R3 posteriore al limite del modello · R9 non dichiarato

Regole deterministiche (nel nucleo, dopo la porta sul grado della fonte):
  1. una condanna su un dato H9 scende a NEEDS_READING (si legge prima il documento);
  2. una condanna su un dato Vx scende a NEEDS_READING (la base è una versione superata);
  3. un rilievo normativo con norma citata ma senza versione dichiarata (`norm_version`) porta la riserva VERSIONE
     (solo registrata: la condanna resta, ma il referto deve dire che la versione non è dichiarata);
  4. ogni rilievo con codice riceve `base_errore`: la frequenza d'errore della sua classe e la base da cui viene.
Lotto R2:
  5. un rilievo che REGGE grazie a una difesa su un dato H9 o Vx (`defense.source_code`) scende a NEEDS_READING:
     una difesa non letta non assolve più di quanto un'accusa non letta condanni (simmetria);
  6. asse I calcolato dal nucleo dalle `corroborations` (la prima è la fonte portante): le voci con la stessa origine
     dichiarata o lo stesso testo normalizzato contano come UNA origine (contro la ripetizione).
       I1 almeno 2 origini indipendenti concordi · I2 una sola origine · I3 un'altra origine discorda, con A pari o
       peggiore · I4 un'origine con A migliore discorda.
     I4 su una condanna o su un rilievo che regge -> NEEDS_READING (conflitto: si legge la fonte migliore, non si vota);
     RIPETIZIONE registrata quando le voci sono più delle origini.
Valori fuori vocabolario: segnalati come RANK e trattati come non dichiarati (H9, R9), mai come migliori.

Le basi sono MISURATE da Mariana (gold rank1-rank3, 27-28/12/2026), con intervallo di Wilson al 95%.
La classe A, sui dati misurati, non sposta l'errore in modo rilevabile: la base dipende da H e R.
"""
from __future__ import annotations

import math

from .schema import DefectClass, Ledger, Verdict

AMMESSI = {
    "A": ("A1", "A2", "A3", "A4", "A5", "A9"),
    "H": ("H0", "H1", "H2", "H9"),
    "V": ("Vok", "V?", "Vx"),
    "R": ("R1", "R2", "R3", "R9"),
}
_PEGGIORE = {"A": "A9", "H": "H9", "V": "V?", "R": "R9"}


def _wilson(e: int, n: int) -> tuple[float, float, float]:
    p = e / n; z = 1.96; d = 1 + z * z / n; c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return round(p, 3), round(max(0.0, (c - r) / d), 3), round((c + r) / d, 3)


# (errori, n, provenienza). Chiave: ("letto", None) oppure ("H9", R).
BASI: dict = {
    ("letto", None): (2, 295, "fonti lette, tutte le classi A: rank1 1/71 + rank2 0/117 + rank3 1/107"),
    ("H9", "R1"): (1, 58, "memoria di Haiku su fatti noti 2015-2023: rank2"),
    ("H9", "R2"): (23, 31, "memoria di Haiku su fatti tecnici poco ripresi: rank3"),
    ("H9", "R3"): (6, 18, "memoria di Haiku su fatti 2025-2026: rank1"),
}


def normalizza(code: dict | None) -> tuple[dict, list[str]]:
    """Restituisce il codice con i soli valori ammessi (gli altri → il valore peggiore) e le note sui valori respinti."""
    out, note = {}, []
    code = code if isinstance(code, dict) else {}
    for asse, ammessi in AMMESSI.items():
        v = code.get(asse)
        if v is None:
            out[asse] = _PEGGIORE[asse]
        elif str(v) in ammessi:
            out[asse] = str(v)
        else:
            out[asse] = _PEGGIORE[asse]
            note.append(f"{asse}={v!r} non ammesso (ammessi: {', '.join(ammessi)}); trattato come {_PEGGIORE[asse]}")
    return out, note


def base_errore(code: dict) -> str:
    h, r = code["H"], code["R"]
    if h in ("H0", "H1", "H2"):
        e, n, prov = BASI[("letto", None)]
        if h == "H2":
            prov += "; H2 non misurata separatamente"
    elif (h, r) in BASI:
        e, n, prov = BASI[(h, r)]
    else:
        return "H9·R9: base non misurata (tipo di fatto non dichiarato); il dato va letto"
    p, lo, hi = _wilson(e, n)
    return f"{code['A']}·{h}·{code['V']}·{r} — errore atteso {p:.0%} (IC95 {lo:.0%}-{hi:.0%}, n={n}; misurato: {prov})"


# Lotto R3: domini che possono reggere un rango A1-A3 (emittenti con autorità o istituzioni con dovere di accuratezza).
DOMINI_ISTITUZIONALI = (
    "eur-lex.europa.eu", "europa.eu", "curia.europa.eu", "ecb.europa.eu", "bankingsupervision.europa.eu",
    "eba.europa.eu", "esma.europa.eu", "eiopa.europa.eu", "gazzettaufficiale.it", "normattiva.it", "senato.it",
    "camera.it", "governo.it", "gov.it", "agenziaentrate.gov.it", "inps.it", "inail.it", "lavoro.gov.it", "istat.it",
    "bancaditalia.it", "cnel.it", "cortedicassazione.it", "giustizia.it", "consob.it", "ivass.it", "agcm.it",
    "worldbank.org", "imf.org", "oecd.org", "bis.org", "un.org", "who.int", "ilo.org",
)


def _dominio(url: str) -> str:
    import re as _re
    m = _re.match(r"^[a-z]+://([^/:]+)", str(url or "").strip().lower())
    return m.group(1) if m else ""


def dominio_istituzionale(url: str) -> bool:
    d = _dominio(url)
    return bool(d) and any(d == x or d.endswith("." + x) for x in DOMINI_ISTITUZIONALI)


def verifica_codice(code: dict, raw: dict, quote_ripiego: str, source_text: str, sources: list) -> tuple[dict, list[str]]:
    """R3: rende verificabili H e A invece di dichiarati.
    H0-H2 richiedono una citazione letterale (raw['quote'], o la citazione dell'accusa/difesa) presente nel testo della
    base di prova; altrimenti H diventa H9. A1-A3 su un dato non letto nel documento auditato (H != H0) richiedono un URL
    (raw['url'] o la prima fonte del rilievo) di un dominio istituzionale; altrimenti A scende a A4 (dominio non
    istituzionale) o A9 (nessun URL)."""
    from .grounding import is_grounded
    code = dict(code); note = []
    if code["H"] in ("H0", "H1", "H2"):
        q = str((raw or {}).get("quote") or quote_ripiego or "").strip()
        if not q or not source_text or not is_grounded(q, source_text):
            note.append(f"H={code['H']} dichiarato ma nessuna citazione letterale nella base di prova: trattato come H9")
            code["H"] = "H9"
    if code["A"] in ("A1", "A2", "A3") and code["H"] != "H0":
        url = (raw or {}).get("url") or next((x for x in (sources or []) if str(x).startswith("http")), "")
        if not url:
            note.append(f"A={code['A']} senza URL della fonte: trattato come A9")
            code["A"] = "A9"
        elif not dominio_istituzionale(url):
            note.append(f"A={code['A']} su dominio non istituzionale ({_dominio(url)}): trattato come A4")
            code["A"] = "A4"
    return code, note


def enforce_rank_gate(ledger: Ledger, source_text: str = "") -> list[str]:
    notes: list[str] = []
    condanne = (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED)
    for f in ledger.findings:
        raw = getattr(f, "source_code", None)
        normativo = f.defect_class == DefectClass.NORMATIVE or bool(getattr(f, "rests_on_authority", False))
        if normativo and getattr(f, "authority_cited", None) and not getattr(f, "norm_version", None):
            notes.append(f"VERSIONE: {f.id} cita {f.authority_cited!r} senza dichiarare la versione (originale, "
                         f"consolidata, data): riserva da riportare nel referto.")
        if raw is None:
            continue
        code, respinti = normalizza(raw)
        for r in respinti:
            notes.append(f"RANK: {f.id}: {r}")
        _ex = f.accusation.execution or {}
        code, ver = verifica_codice(code, raw, f.accusation.evidence or _ex.get("contested_quote", ""), source_text,
                                    f.sources)
        for r in ver:
            notes.append(f"RANK: {f.id}: {r}")
        f.base_errore = base_errore(code)
        if f.verdict in condanne and code["H"] == "H9":
            f.verdict = Verdict.NEEDS_READING
            notes.append(f"RANK: {f.id}: condanna su un dato non letto (H9) — scende a NEEDS_READING. {f.base_errore}")
        elif f.verdict in condanne and code["V"] == "Vx":
            f.verdict = Verdict.NEEDS_READING
            notes.append(f"RANK: {f.id}: condanna su una versione superata (Vx) — scende a NEEDS_READING.")
    return notes


def rank_coverage(ledger: Ledger) -> dict:
    out: dict = {}
    for f in ledger.findings:
        raw = getattr(f, "source_code", None)
        k = "non_dichiarato" if raw is None else "·".join(normalizza(raw)[0][a] for a in ("A", "H", "V", "R"))
        out[k] = out.get(k, 0) + 1
    return out


def _norm_txt(x) -> str:
    return " ".join(str(x or "").lower().split())


def _rango_a(a) -> int:
    a = str(a or "A9")
    return int(a[1]) if a in AMMESSI["A"] else 9


def _copia(t1: str, t2: str) -> bool:
    """R3 (da rankI2): copia verificata dalla porta a soglia senza la goccia sui valori (precisione 0,82-1,00)."""
    if not t1 or not t2 or t1 == t2:
        return False
    from .stillicidio_fonti import copia_verificata
    return copia_verificata({"a": t1, "b": t2}, "a", "b")[0]


def livelli_copie(corr: list) -> dict:
    """R3: due livelli. 'verificate' = coppie riconosciute come copia dal testo (stillicidio senza valori);
    'ipotizzate' = coppie fuse solo perché dichiarano la stessa origine, senza prova testuale."""
    ver = ipo = 0
    for i in range(len(corr)):
        for j in range(i + 1, len(corr)):
            a, b = corr[i], corr[j]
            ta, tb = _norm_txt(a.get("testo")), _norm_txt(b.get("testo"))
            if ta and (ta == tb or _copia(ta, tb)):
                ver += 1
            elif _norm_txt(a.get("origin")) and _norm_txt(a.get("origin")) == _norm_txt(b.get("origin")):
                ipo += 1
    return {"verificate": ver, "ipotizzate": ipo}


def corroborazione(corr: list) -> tuple[str, int, int]:
    """(classe I, voci, origini indipendenti). Deterministica."""
    if not corr:
        return "", 0, 0
    gruppi: list[dict] = []
    for c in corr:
        o, t = _norm_txt(c.get("origin")), _norm_txt(c.get("testo"))
        g = next((g for g in gruppi if (o and o == g["o"]) or (t and t == g["t"]) or _copia(t, g["t"])), None)
        if g is None:
            gruppi.append({"o": o, "t": t, "v": _norm_txt(c.get("value")), "a": _rango_a(c.get("A"))})
        else:
            g["a"] = min(g["a"], _rango_a(c.get("A")))
    portante, altri = gruppi[0], gruppi[1:]
    discordi = [g for g in altri if g["v"] and portante["v"] and g["v"] != portante["v"]]
    if any(g["a"] < portante["a"] for g in discordi):
        return "I4", len(corr), len(gruppi)
    if discordi:
        return "I3", len(corr), len(gruppi)
    if any(g["v"] == portante["v"] for g in altri):
        return "I1", len(corr), len(gruppi)
    return "I2", len(corr), len(gruppi)


def enforce_rank_gate_r2(ledger: Ledger, source_text: str = "") -> list[str]:
    notes: list[str] = []
    for f in ledger.findings:
        dc = getattr(f.defense, "source_code", None)
        if dc is not None:
            code, respinti = normalizza(dc)
            for r in respinti:
                notes.append(f"RANK: {f.id} (difesa): {r}")
            code, ver = verifica_codice(code, dc, f.defense.evidence or "", source_text, f.sources)
            for r in ver:
                notes.append(f"RANK: {f.id} (difesa): {r}")
            if f.verdict == Verdict.ARTIFACT_HOLDS and (code["H"] == "H9" or code["V"] == "Vx"):
                f.verdict = Verdict.NEEDS_READING
                notes.append(f"RANK: {f.id}: regge su una difesa non letta ({code['H']}) o superata ({code['V']}) — "
                             f"scende a NEEDS_READING. {base_errore(code)}")
        corr = getattr(f, "corroborations", None) or []
        if not corr:
            continue
        cls, voci, origini = corroborazione(corr)
        f.corroborazione = cls
        f.corroborazione_copie = livelli_copie(corr)
        if voci > origini:
            notes.append(f"RIPETIZIONE: {f.id}: {voci} fonti ma {origini} origini indipendenti (copie contate una volta).")
        if cls == "I4" and f.verdict in (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED, Verdict.ARTIFACT_HOLDS):
            f.verdict = Verdict.NEEDS_READING
            notes.append(f"RANK: {f.id}: la fonte portante è contraddetta da una fonte di rango migliore (I4) — "
                         f"scende a NEEDS_READING: si legge la fonte migliore, non si vota.")
        elif cls == "I3":
            notes.append(f"RANK: {f.id}: conflitto tra origini di rango pari o inferiore (I3), registrato.")
    return notes
