"""Mariana — campionamento verbalizzato come routine corollaria (SOLO REGISTRO).

Scopo: allargare la portata dell'audit facendo emergere ipotesi alternative (errori di disegno, spiegazioni rivali,
difetti non considerati) SENZA aggiungere rumore ai verdetti.

Ogni ipotesi è un dizionario:
  - ``id``: identificativo;
  - ``statement``: l'ipotesi;
  - ``p``: probabilità soggettiva (0-1) dichiarata PRIMA del controllo;
  - ``check``: il controllo economico che la confermerebbe o la escluderebbe;
  - ``status``: "aperta" | "controllata_regge" | "controllata_cade" | "non_controllabile";
  - ``evidence``: (se controllata) l'esito del controllo, preferibilmente eseguito.

Regole anti-rumore applicate dal codice:
  1. al massimo ``MAX_IPOTESI`` ipotesi per giro (oltre, la routine segnala e tronca alle più probabili);
  2. le probabilità devono sommare al più 1 (resta una massa residua per "altro"); se superano 1 vengono rinormalizzate
     e la routine lo segnala;
  3. un'ipotesi senza ``check`` viene marcata "non_controllabile" e non conta;
  4. NESSUNA ipotesi cambia un verdetto: un'ipotesi che regge al controllo diventa un candidato rilievo da portare nel
     giro successivo come rilievo vero, con citazione e attacco, sotto le stesse regole del core;
  5. la routine conta quante ipotesi sono state controllate: un giro con molte ipotesi aperte non aumenta la portata,
     aumenta solo il testo (segnale BASSA_RESA).
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict

MAX_IPOTESI = 8
STATI = {"aperta", "controllata_regge", "controllata_cade", "non_controllabile"}


@dataclass
class VSReport:
    n: int
    n_checked: int
    n_holding: int
    candidates: list            # ipotesi che reggono al controllo: da portare come rilievi veri
    mass_declared: float
    flags: list = field(default_factory=list)
    hypotheses: list = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


def impronta(hypotheses: list[dict]) -> str:
    """Impronta delle ipotesi PRIMA dei controlli: id, statement, p, check (non status né evidence)."""
    import hashlib, json
    base = sorted(([str(h.get("id")), str(h.get("statement")), round(float(h.get("p", 0) or 0), 6), str(h.get("check", ""))]
                   for h in hypotheses if isinstance(h, dict)), key=lambda x: x[0])
    return hashlib.sha256(json.dumps(base, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


def run(hypotheses: list[dict], *, max_ipotesi: int = MAX_IPOTESI, impronta_registrata: str | None = None) -> VSReport:
    flags = []
    if impronta_registrata is None:
        flags.append("PRIORI NON REGISTRATE: ipotesi e probabilità non sono state registrate prima dei controlli "
                     "(run_core.py --vs-prereg); la resa non dice nulla sulla calibrazione.")
    elif impronta_registrata != impronta(hypotheses):
        flags.append("IMPRONTA DIVERSA: ipotesi, probabilità o controlli sono cambiati dopo la registrazione; "
                     "le probabilità non valgono come a priori.")
    hs = []
    for h in hypotheses:
        h = dict(h)
        if not h.get("id") or not h.get("statement"):
            flags.append("IPOTESI MALFORMATA: servono id e statement; scartata.")
            continue
        try:
            p = float(h.get("p", 0.0))
        except (TypeError, ValueError):
            p = 0.0
        h["p"] = min(max(p, 0.0), 1.0)
        st = h.get("status", "aperta")
        if st not in STATI:
            flags.append(f"STATO SCONOSCIUTO per {h['id']}: '{st}' trattato come 'aperta'.")
            st = "aperta"
        if not h.get("check"):
            st = "non_controllabile"
        if st.startswith("controllata") and not h.get("evidence"):
            flags.append(f"CONTROLLO SENZA ESITO per {h['id']}: riportato come 'aperta'.")
            st = "aperta"
        h["status"] = st
        hs.append(h)
    if len(hs) > max_ipotesi:
        hs.sort(key=lambda x: -x["p"])
        flags.append(f"TROPPE IPOTESI ({len(hs)}): tenute le {max_ipotesi} più probabili.")
        hs = hs[:max_ipotesi]
    mass = sum(h["p"] for h in hs)
    if mass > 1.0 + 1e-9:
        flags.append(f"PROBABILITÀ INCOERENTI (somma {mass:.2f} > 1): rinormalizzate.")
        for h in hs:
            h["p"] = h["p"] / mass
        mass = 1.0
    checked = [h for h in hs if h["status"].startswith("controllata")]
    holding = [h for h in hs if h["status"] == "controllata_regge"]
    if hs and len(checked) / len(hs) < 0.5:
        flags.append("BASSA_RESA: meno della metà delle ipotesi è stata controllata; la portata non è aumentata.")
    return VSReport(n=len(hs), n_checked=len(checked), n_holding=len(holding),
                    candidates=[h["id"] for h in holding], mass_declared=round(mass, 4), flags=flags, hypotheses=hs)
