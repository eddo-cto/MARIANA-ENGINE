"""
attestazione_ruoli.py — lotto R3: separazione dei ruoli ostili attestata, duplicati tra ruoli fusi.

Emerso in stab1: in 5 corse su 5 un solo agente ha eseguito verificatore e propagatore nello stesso contesto; la
separazione esisteva solo nel prompt, e i rilievi uguali dei due ruoli restavano doppi (12 condanne per 8 difetti).

1. Attestazione. Il payload può dichiarare `role_runs`: [{"role": "verifier", "context_id": "...",
   "input_sha256": "...", "saw_roles": []}]. Se ci sono rilievi di almeno due ruoli ostili, la corsa è "a ruoli ciechi"
   solo se ogni ruolo ostile ha una voce, con context_id distinti, input_sha256 presente e nessun altro ruolo ostile in
   saw_roles. Altrimenti: flag RUOLI NON CIECHI e `ledger.roles_blind = False`. L'attestazione resta una dichiarazione
   dell'orchestratore (il nucleo non può osservare i contesti): rende visibile lo stato, non lo dimostra.
2. Fusione. Rilievi di ruoli diversi con la stessa citazione d'accusa (normalizzata, >= 30 caratteri) o la stessa prova
   eseguita (stessa contested_quote e stesso stated_value) sono lo stesso rilievo: resta il primo, gli altri ne diventano
   `corroborated_by`. Con ruoli non ciechi la concordanza è registrata ma marcata come non indipendente.
"""
from __future__ import annotations

RUOLI_OSTILI = {"verifier", "propagator", "reasoner", "specialist", "verificatore", "propagatore"}


def _n(x) -> str:
    return " ".join(str(x or "").lower().split())


def verifica_ruoli(findings: list, role_runs: list | None) -> tuple[bool | None, list[str]]:
    ostili = sorted({_n(f.source_role) for f in findings if _n(f.source_role) in RUOLI_OSTILI})
    if len(ostili) < 2:
        return None, []
    runs = {_n(r.get("role")): r for r in (role_runs or []) if isinstance(r, dict)}
    motivi = []
    ctx = []
    for ruolo in ostili:
        r = runs.get(ruolo)
        if not r:
            motivi.append(f"{ruolo}: nessuna attestazione"); continue
        if not r.get("context_id") or not r.get("input_sha256"):
            motivi.append(f"{ruolo}: attestazione senza context_id o input_sha256")
        ctx.append(_n(r.get("context_id")))
        visti = {_n(x) for x in (r.get("saw_roles") or [])} & (set(ostili) - {ruolo})
        if visti:
            motivi.append(f"{ruolo}: ha visto i rilievi di {', '.join(sorted(visti))}")
    if len(ctx) != len(set(ctx)):
        motivi.append("context_id ripetuto: i ruoli condividono un contesto")
    if motivi:
        return False, [f"RUOLI NON CIECHI: {'; '.join(motivi)}. La concordanza tra ruoli non vale come conferma "
                       f"indipendente; separare i ruoli in agenti distinti e attestarli in role_runs."]
    return True, []


def _chiave(f) -> str | None:
    ev = _n(f.accusation.evidence)
    if len(ev) >= 30:
        return "q:" + ev
    ex = f.accusation.execution or {}
    if ex.get("contested_quote") and ex.get("stated_value") is not None:
        return f"x:{_n(ex.get('contested_quote'))}|{ex.get('stated_value')}"
    return None


def fondi_duplicati(findings: list, roles_blind: bool | None) -> tuple[list, list[str]]:
    tenuti, visti, note = [], {}, []
    for f in findings:
        k = _chiave(f)
        if k and k in visti and _n(visti[k].source_role) != _n(f.source_role):
            base = visti[k]
            base.corroborated_by = sorted(set(base.corroborated_by) | {f.source_role or "?"})
            note.append(f"DUPLICATI FUSI: {f.id} ({f.source_role}) è lo stesso rilievo di {base.id} ({base.source_role})"
                        + ("" if roles_blind else " — concordanza NON indipendente (ruoli non ciechi)"))
            continue
        if k and k not in visti:
            visti[k] = f
        tenuti.append(f)
    return tenuti, note
