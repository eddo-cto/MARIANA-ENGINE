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
    ("H9", "R1"): (1, 58, "memoria del modello su fatti noti 2015-2023: rank2"),
    ("H9", "R2"): (23, 31, "memoria del modello su fatti tecnici poco ripresi: rank3"),
    ("H9", "R3"): (6, 18, "memoria del modello su fatti 2025-2026: rank1"),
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


def enforce_rank_gate(ledger: Ledger) -> list[str]:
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
