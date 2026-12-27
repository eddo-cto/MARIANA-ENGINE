"""Mariana — validazione rigida del vocabolario in ingresso (lotto 2A, V1).

Un valore fuori vocabolario non viene più sostituito in silenzio da un default: viene elencato, e il core rende la corsa
INVALID_RUN. Motivo: un default silenzioso su `posta` o `cost_to_fix` cambia le porte del core (caso osservato: giro v47,
`cost_to_fix: "major"` → sonda vuota senza errore)."""
from __future__ import annotations

from .schema import DefectClass, Posta, EvidenceBase, CostToFix, ActionState, TemporalStatus
from .triage import TAXONOMY

_CAMPI = {
    "defect_class": DefectClass, "posta": Posta, "cost_to_fix": CostToFix,
    "action_state": ActionState, "temporal_status": TemporalStatus,
}


def _ammessi(enum_cls):
    return sorted(e.value for e in enum_cls)


def _norm(v):
    return str(v).strip().lower()


def errori_vocabolario(payload: dict) -> list:
    """Lista di dict {rilievo, campo, valore, ammessi}. Vuota se tutto è nel vocabolario vivo."""
    err = []
    mp = payload.get("max_posta")
    if mp is not None and _norm(mp) not in _ammessi(Posta):
        err.append(dict(rilievo="(payload)", campo="max_posta", valore=mp, ammessi=_ammessi(Posta)))
    for i, rf in enumerate(payload.get("findings", []) or [], start=1):
        if not isinstance(rf, dict):
            continue
        fid = str(rf.get("id") or f"#{i}")
        for campo, enum_cls in _CAMPI.items():
            v = rf.get(campo)
            if v is not None and _norm(v) not in _ammessi(enum_cls):
                err.append(dict(rilievo=fid, campo=campo, valore=v, ammessi=_ammessi(enum_cls)))
        base = (rf.get("accusation") or {}).get("base") if isinstance(rf.get("accusation"), dict) else None
        if base is not None and _norm(base) not in _ammessi(EvidenceBase):
            err.append(dict(rilievo=fid, campo="accusation.base", valore=base, ammessi=_ammessi(EvidenceBase)))
        cell = rf.get("taxonomy_cell")
        if cell is not None and str(cell).strip() not in TAXONOMY:
            err.append(dict(rilievo=fid, campo="taxonomy_cell", valore=cell, ammessi=list(TAXONOMY)))
    return err


def segnale(err: list) -> str:
    parti = [f"{e['rilievo']}.{e['campo']}={e['valore']!r} (ammessi: {', '.join(map(str, e['ammessi']))})" for e in err]
    return ("VOCABOLARIO NON RICONOSCIUTO: " + "; ".join(parti) +
            ". Nessuna correzione automatica: dichiarare un valore del vocabolario (run_core.py --schema) e rieseguire.")
