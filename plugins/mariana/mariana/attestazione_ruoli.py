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


def _span(f, src_n: str):
    """Intervallo della citazione d'accusa nel testo normalizzato (prima occorrenza), o None."""
    from .grounding import normalize
    ex = f.accusation.execution or {}
    q = normalize(f.accusation.evidence or ex.get("contested_quote") or "")
    if len(q) < 20 or not src_n:
        return None
    i = src_n.find(q)
    return (i, i + len(q)) if i >= 0 else None


def _sovrapposti(a, b) -> bool:
    """Regola D2 (PREREG dup1): sovrapposizione >= 50% dell'intervallo più corto."""
    if not a or not b:
        return False
    ov = min(a[1], b[1]) - max(a[0], b[0])
    return ov >= 0.5 * min(a[1] - a[0], b[1] - b[0])


def fondi_duplicati(findings: list, roles_blind: bool | None, source_text: str = "") -> tuple[list, list[str]]:
    """Fonde i rilievi di ruoli diversi che descrivono lo stesso difetto: stessa citazione normalizzata, stesso
    valore contestato, oppure (D2) citazioni che si sovrappongono nel documento per almeno metà della più corta.
    D2 tarata: stab1 4/4 coppie giuste e 0 fusioni sbagliate; CTU 30/33 giudicate 'stesso' da un giudice cieco."""
    from .grounding import normalize
    src_n = normalize(source_text) if source_text else ""
    tenuti, visti, note = [], {}, []
    spans = []  # (span, rilievo tenuto)
    for f in findings:
        k = _chiave(f)
        sp = _span(f, src_n)
        base = None
        if k and k in visti and _n(visti[k].source_role) != _n(f.source_role):
            base, regola = visti[k], "stessa citazione"
        else:
            for sb, g in spans:
                if _n(g.source_role) != _n(f.source_role) and _sovrapposti(sp, sb):
                    base, regola = g, "citazioni sovrapposte"
                    break
        if base is not None:
            base.corroborated_by = sorted(set(base.corroborated_by) | {f.source_role or "?"})
            note.append(f"DUPLICATI FUSI: {f.id} ({f.source_role}) è lo stesso rilievo di {base.id} ({base.source_role}),"
                        f" {regola}" + ("" if roles_blind else " — concordanza NON indipendente (ruoli non ciechi)"))
            continue
        if k and k not in visti:
            visti[k] = f
        if sp:
            spans.append((sp, f))
        tenuti.append(f)
    return tenuti, note


_ORD_POSTA = {"low": 0, "medium": 1, "high": 2}


def gruppi_duplicati(findings: list, source_text: str = "") -> list[list]:
    """Solo identificazione (prima dei verdetti): gruppi di rilievi di ruoli diversi sullo stesso difetto,
    con le stesse regole di fondi_duplicati più, se entrambi i rilievi la hanno, la regola D4 sulla proposizione
    strutturata (P2: stesso tipo, stesso valore affermato, pagina in comune, oggetto simile). Nessun rilievo viene
    tolto qui."""
    from .grounding import normalize
    src_n = normalize(source_text) if source_text else ""
    gruppi, visti, spans = [], {}, []
    for f in findings:
        k = _chiave(f); sp = _span(f, src_n); g = None
        if k and k in visti and _n(visti[k][0].source_role) != _n(f.source_role):
            g = visti[k]
        else:
            for sb, gg in spans:
                if _n(gg[0].source_role) != _n(f.source_role) and _sovrapposti(sp, sb):
                    g = gg
                    break
        if g is None and getattr(f, "proposizione", None):
            from .proposizione import stessa
            for gg in gruppi:
                if any(_n(x.source_role) != _n(f.source_role) and getattr(x, "proposizione", None)
                       and stessa(x.proposizione, f.proposizione)[0] for x in gg):
                    g = gg
                    break
        if g is not None:
            g.append(f)
        else:
            g = [f]; gruppi.append(g)
        # la citazione di OGNI rilievo resta agganciabile, anche se è entrato nel gruppo per D4 (bug SAL P2)
        if k and k not in visti:
            visti[k] = g
        if sp:
            spans.append((sp, g))
    # NB: nessuna unione transitiva dei gruppi via D4. Provata nel SAL di P2: unisce per catena punti diversi
    # (1 fusione sbagliata su 4 giudicate), quindi non adottata. Costo noto: due rilievi già in gruppi diversi
    # per D2 restano separati anche se D4 li dice uguali (1 caso su 60 nel campione di controllo).
    return [g for g in gruppi if len(g) > 1]


def risolvi_duplicati(ledger, gruppi: list, roles_blind) -> list[str]:
    """Dopo tutte le porte di verdetto: tiene un rilievo per gruppo con la regola D3 (dichiarata, logica, non tarata):
    condanna + regge -> conteso (i ruoli si contraddicono sul merito); condanna + aperto -> la condanna ancorata
    (accusa_vince prima di accusa_ridimensionata); aperto + regge -> resta aperto; posta = la più alta tra le copie
    che condannano. Le copie tolte restano citate nel segnale."""
    from .schema import Verdict, Posta
    COND = (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED)
    APERTI = (Verdict.NEEDS_EXPERT, Verdict.NEEDS_READING, Verdict.PENDING)
    note, togli = [], set()
    for g in gruppi:
        vs = [f.verdict for f in g]
        cond = [f for f in g if f.verdict in COND]
        aperti = [f for f in g if f.verdict in APERTI]
        regge = [f for f in g if f.verdict == Verdict.ARTIFACT_HOLDS]
        if cond:
            rap = sorted(cond, key=lambda f: (f.verdict != Verdict.ARTIFACT_DEFECTIVE,))[0]
            pmax = max(cond, key=lambda f: _ORD_POSTA.get(getattr(f.posta, "value", f.posta), 0)).posta
            if pmax != rap.posta:
                rap.posta = pmax
            if regge:
                rap.verdict = Verdict.NEEDS_EXPERT
        elif aperti:
            rap = sorted(aperti, key=lambda f: (f.verdict != Verdict.NEEDS_EXPERT,))[0]
        else:
            rap = g[0]
        rap.corroborated_by = sorted(set(rap.corroborated_by) | {f.source_role or "?" for f in g if f is not rap})
        altri = [f for f in g if f is not rap]
        togli.update(id(f) for f in altri)
        discordi = len({v for v in vs}) > 1
        note.append(("DUPLICATI DISCORDI" if discordi else "DUPLICATI FUSI") + f": {rap.id} ({rap.source_role}) tiene "
                    + ", ".join(f"{f.id} ({f.source_role}, {f.verdict.value})" for f in altri)
                    + f"; verdetto finale {rap.verdict.value}"
                    + (" — condanna e 'regge' sullo stesso difetto: all'esperto" if cond and regge else "")
                    + ("" if roles_blind else " — concordanza NON indipendente (ruoli non ciechi)"))
    ledger.findings = [f for f in ledger.findings if id(f) not in togli]
    return note
