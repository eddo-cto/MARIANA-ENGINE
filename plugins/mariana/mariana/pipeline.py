"""pipeline.py — THE ONE disciplined core.

Both entry points funnel through here: the `/audit` product path (`scripts/run_core.py`, the agent
produces findings) and `Orchestrator.run()` (the code drives the LLM to produce findings). They differ
only in WHO produces the findings; the discipline — adjudication, defense/source-grade/coverage gates,
grounding, self-instrumentation, honest completion (never VALIDATED internally), attested independence,
the meta-governor, and the A+B run-validity manifest — is enforced ONCE, in `discipline()`, from a single
findings payload (the `--schema` contract). No I/O here: `run_core.run` adds the file writes; the
orchestrator attaches its deep-layer results. One contract, one audited place.

The payload shape and the live enum vocabulary are emitted by `run_core.py --schema`.
"""
from __future__ import annotations

import os

from .schema import Ledger, Posta, ActionState
from .orchestrator import parse_finding, AuditResult
from .gates import (enforce_defense_gate, enforce_coverage_gate, evaluate_completion,
                    enforce_evidence_sufficiency_gate, enforce_attack_gate,
                    enforce_competence_gate)
from .source_grade import (enforce_source_grade_gate, source_grade_coverage, belnap_coverage,
                           enforce_verified_at_source_gate, verified_at_source_coverage)
from .run_manifest import build_manifest, enforce_run_validity
from .grounding import enforce_grounding, stamp_evidence_spans
from .routing_sentinel import routing_sentinel
from .root_support import score_roots
from . import metrics as metrics_mod
from .triage import TriageResult
from .meta_epistemic import MetaGovernor
from .attestation import content_digest, verify_human_attestation
from .type1_calibration import latest_calibration, cite as cite_type1
from .layer_policy import deep_causal_warranted


def discipline(payload: dict, *, attested_identity: str | None = None, _probe: bool = False,
               trusted_deep_causal: bool = False) -> AuditResult:
    """Enforce the whole discipline on a findings payload and return the AuditResult (no I/O).

    `attested_identity`: the identity of an external eye that was ACTUALLY called. Trusted callers
    (the orchestrator, which invoked the adapter) pass it directly; otherwise it is read from the
    operator environment (`MARIANA_EXTERNAL_ATTESTED_IDENTITY`). It is NEVER taken from the model-authored
    payload — that is the C1 independence invariant."""
    ledger = Ledger(artifact_name=payload.get("artifact_name", "artifact"))
    # STABLE artefact identity, so the diachronic signature can pair an L1 and an L3 pass of the SAME
    # document (whose free-text artifact_name differs between passes). Explicit payload id wins; else
    # derive it from the source text — same content -> same id, automatically, nothing to remember.
    aid = str(payload.get("artifact_id", "") or "").strip()
    if not aid:
        _src = payload.get("source_text", "") or ""
        if _src:
            import hashlib as _hl
            aid = "auto:" + _hl.sha256(" ".join(_src.split()).encode("utf-8")).hexdigest()[:16]
    ledger.artifact_id = aid
    _seen_ids: set = set()
    for _i, rf in enumerate(payload.get("findings", []), start=1):
        f = parse_finding(rf, role_key=rf.get("source_role", "role"))
        if f:
            # 1.18: every finding gets a UNIQUE id. A payload without ids yielded duplicate "<role>-?" ids, which
            # made per-finding checks (referto_guard, sentinels) ambiguous on real runs (RN95 A/B). Declared unique
            # ids are kept untouched; only missing or duplicated ones are replaced, deterministically by position.
            if not f.id or f.id.endswith("-?") or f.id in _seen_ids:
                base = (f.id[:-2] if f.id.endswith("-?") else f.id) or "F"
                f.id = f"{base}-{_i:02d}"
            _seen_ids.add(f.id)
            ledger.add(f)
    # R3: separazione dei ruoli attestata e fusione dei rilievi identici tra ruoli (prima dell'aggiudicazione).
    from .attestazione_ruoli import verifica_ruoli, gruppi_duplicati, risolvi_duplicati
    ledger.roles_blind, _note_ruoli = verifica_ruoli(ledger.findings, payload.get("role_runs"))
    ledger.flags.extend(_note_ruoli)
    _gruppi_dup = gruppi_duplicati(ledger.findings, payload.get("source_text", ""))
    ledger.excluded_cells = dict(payload.get("excluded_cells", {}))
    ledger.evidence_base = list(payload.get("evidence_base", []) or [])
    from .tema import verifica as _tema
    ledger.tema = _tema(payload.get("tema"), payload.get("source_text", "") or "")
    if not ledger.tema["dichiarati"]:
        ledger.flags.append("TEMA NON DICHIARATO: il referto non può dire che cosa è stato analizzato se non dal nome "
                            "del file; dichiarare `tema` con citazioni dal documento.")
    elif ledger.tema["ancorati"] < ledger.tema["dichiarati"]:
        ledger.flags.append(f"TEMA PARZIALMENTE ANCORATO: {ledger.tema['ancorati']} voci su "
                            f"{ledger.tema['dichiarati']} trovate nel documento; le altre sono mostrate come dichiarate.")
    ledger.domain_regulated = bool(payload.get("domain_regulated", False))
    ledger.adjudicate_all()
    enforce_defense_gate(ledger)
    # evidence-sufficiency gate: a finding requiring a document absent from evidence_base cannot be
    # asserted — it is forced to NEEDS_EXPERT with the missing documents named. Nothing is left to the
    # model's judgement (round 22 / bilancio reale: a 2024-conferimento anomaly not supposable without the
    # ante-operation comparative; an IVA-regime issue not decidable without the VAT returns).
    ledger.flags.extend("EVIDENCE-BASE: " + n for n in enforce_evidence_sufficiency_gate(ledger))
    # attack-gate (dual of the defense-gate, record-only): flag a clearance that carries no
    # declared attack — the silent under-attacking the coverage gate cannot see. Verdicts untouched.
    enforce_attack_gate(ledger)
    # source-grade gate: a condemnation on a worse-than-primary datum, when a primary is reachable,
    # is downgraded to NEEDS_READING. The operator may declare no primary via source_primary_reachable.
    primary_reachable = bool(payload.get("source_primary_reachable", True))
    ledger.flags.extend(enforce_source_grade_gate(ledger, primary_reachable=primary_reachable))
    # rank ancorato (lotto R1): condanna su dato non letto (H9) o su versione superata (Vx) -> NEEDS_READING;
    # riserva VERSIONE sulle norme citate senza versione; base d'errore misurata stampata su ogni rilievo con codice.
    from .rank_fonti import enforce_rank_gate, enforce_rank_gate_r2, rank_coverage
    _src_rank = payload.get("source_text", "") or ""
    ledger.flags.extend(enforce_rank_gate(ledger, _src_rank))
    ledger.flags.extend(enforce_rank_gate_r2(ledger, _src_rank))
    # verified-at-source gate (dual): a reputation/credential claim asserted "verified" but resting on a
    # non-primary source is downgraded to self-declared and flagged (record-only; never touches verdicts).
    ledger.flags.extend(enforce_verified_at_source_gate(ledger))
    # competence gate (1.14): a finding that turns on an EXTERNAL rule (defect_class normative, or
    # rests_on_authority) without a governing authority cited cannot be asserted as a condemnation — it is
    # routed to NEEDS_EXPERT. In a regulated domain, non-mechanical HIGH-posta findings that leave the
    # authority axis unclassified are flagged so the classification is not silently skipped. Born from a real
    # L4 review (una consulenza tecnica reale): two HIGH-posta procedural findings ungrounded in the codice di procedura.
    ledger.flags.extend("COMPETENCE: " + n for n in enforce_competence_gate(ledger))
    enforce_coverage_gate(ledger)
    # structural integrity (non-local needs >=2 sections; a declared limit) surfaced as flags.
    ledger.flags.extend(f"INTEGRITY: {p}" for p in ledger.integrity_report())
    # anti-hallucination: a condemning quote not verbatim in source_text is downgraded.
    src_text = payload.get("source_text", "")
    if src_text:
        _gn = enforce_grounding(ledger.findings, src_text)
        if _gn:
            ledger.flags.append(f"GROUNDING ({len(_gn)}): " + "; ".join(_gn) + " — motivo dettagliato nel limite dichiarato del rilievo")
        from .grounding import enforce_defense_grounding
        _dg = enforce_defense_grounding(ledger.findings, src_text)
        if _dg:
            ledger.flags.append(f"DIFESE NON ANCORATE ({len(_dg)}): {', '.join(_dg)} — 'regge' solo per una difesa senza "
                                f"citazione letterale (defense.evidence): instradati a lettura umana.")
        from .prove_tipo import enforce_prove_tipo   # P3: prova eseguita per tipo (coerenza, temporale, presenza)
        _pt = enforce_prove_tipo(ledger.findings, src_text)
        if _pt:
            ledger.flags.append(f"PROPOSIZIONE INCOERENTE ({len(_pt)}): {', '.join(_pt)} — valore affermato e atteso "
                                f"coincidono: la forma strutturata è sbagliata, l'accusa va letta (verdetto invariato).")
        stamp_evidence_spans(ledger.findings, src_text)   # record-only: clickable-citation byte spans (1.13)
    # duplicati tra ruoli: fusi DOPO tutte le porte di verdetto, con la regola D3 (PREREG dup1, prova reale)
    ledger.flags.extend(risolvi_duplicati(ledger, _gruppi_dup, ledger.roles_blind))
    # routing sentinel (1.16, record-only): name the findings kept out of condemnation ONLY by a self-declared
    # lever (requires_docs absent from evidence_base, or source_grade>1). The verdict is a pure function of
    # auditor-declared fields; this exposes the lever without judging it (real run asta reale: 0 -> 5
    # condemnations once the levers were removed). Content gates (defense, competence, grounding) are kept.
    ledger.flags.extend(routing_sentinel(ledger, primary_reachable=primary_reachable,
                                         source_text=src_text or ""))
    # root support (1.19, record-only): declared common causes scored by a blind external judge (probe built and keyed
    # deterministically by the core; controls detect a lenient judge). Verdicts untouched.
    _rs, _rs_sum, _rs_notes = score_roots(payload)
    ledger.root_support = _rs
    ledger.root_support_summary = _rs_sum
    ledger.flags.extend(_rs_notes)
    # gauge invariance (1.20, record-only): the TRUTH class of a verdict (condemn / holds / open) must not change when
    # only a SEVERITY declaration (posta, cost_to_fix) is re-declared. The probe re-runs this very core per finding
    # (`_probe=True` stops the recursion), so it audits every current and future gate without a parallel model of it.
    if not _probe:
        from .gauge import gauge_probe
        _g, _g_sum, _g_notes = gauge_probe(payload, ledger)
        ledger.gauge_report = _g
        ledger.gauge_summary = _g_sum
        ledger.flags.extend(_g_notes)

    # Mariana: routine corollarie SOLO REGISTRO (non cambiano verdetti)
    if payload.get("goodhart_probe") and not _probe:
        from .goodhart_probe import from_payload as _gh
        _r = _gh(payload["goodhart_probe"]).to_dict()
        ledger.goodhart_probe = _r
        ledger.flags.append("GOODHART PROBE (record-only): " + ("SEGNALE GOODHART" if _r["goodhart"] else "nessun segnale")
                            + (f"; invalida in origine {_r['invalid_at_origin']:.0%}" if _r.get("invalid_at_origin") is not None else "")
                            + f"; taratura: {_r['stato_taratura'].split(':')[0]}")
    if not _probe:
        # le soglie NON_TARATE che agiscono sui verdetti vanno citate come ipotesi (registro mariana/soglie.py)
        from .soglie import non_tarate_nel_percorso as _ntp, SOGLIE as _S
        from .percorso import moduli_core as _mc
        _nt = _ntp(_mc())
        if _nt:
            ledger.flags.append("SOGLIE NON TARATE NEL PERCORSO DEI VERDETTI (citarle come ipotesi): " +
                                "; ".join(f"{k}={_S[k]['valore']}" for k in _nt))
    if payload.get("verbalized_sampling") and not _probe:
        from .verbalized_sampling import run as _vs
        _v = _vs(payload["verbalized_sampling"], impronta_registrata=payload.get("verbalized_sampling_prereg")).to_dict()
        ledger.verbalized_sampling = _v
        ledger.flags.append(f"VERBALIZED SAMPLING (record-only): {_v['n']} ipotesi, {_v['n_checked']} controllate, "
                            f"{_v['n_holding']} reggono e vanno portate come rilievi veri"
                            + ("; " + "; ".join(_v["flags"]) if _v["flags"] else ""))

    internal = payload.get("internal_identity", "anthropic:internal")
    external = payload.get("external_identity")
    try:
        max_posta = Posta(payload.get("max_posta", "high"))
    except ValueError:
        max_posta = Posta.HIGH

    # self-instrumentation: a HIGH-stakes run with NO deliberately-discarded hypotheses has an unknown
    # generated/discarded denominator, so the false-positive rate is asserted, not measured.
    discarded = sum(1 for f in ledger.findings
                    if f.action_state == ActionState.DELIBERATELY_DISCARDED)
    if max_posta == Posta.HIGH and discarded == 0:
        ledger.flags.append(
            "SELF-INSTRUMENTATION: no discarded hypotheses recorded on a high-stakes run — the "
            "generated/discarded denominator is unknown, so the false-positive rate is asserted, not "
            "measured. Record killed hypotheses with action_state=deliberately_discarded.")

    # Type-I citation (G4): cite this auditor's calibrated false-demolition rate from the calibration
    # store (MARIANA_CALIBRATION), or say honestly it is NOT calibrated. Never 'low' — always the number
    # and its interval, or nothing. Calibration is produced offline by the control battery.
    # Mariana (C1): se la variabile non e' impostata si usa la calibrazione inclusa nel pacchetto.
    _cal_store = os.environ.get("MARIANA_CALIBRATION") or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "benchmarks", "type1_calibration", "_calibration.jsonl")
    if not os.path.exists(_cal_store):
        _cal_store = None
    _cal = latest_calibration(internal, _cal_store) if _cal_store else None
    ledger.flags.append("TYPE-I: " + cite_type1(_cal))

    # closure is ENFORCED, not conventional. Human closure = a valid HMAC over the ledger digest under
    # an operator key the model cannot reach. Independence level 3 is credited only from the
    # adapter-attested identity, never from the model-authored payload.
    digest = content_digest(ledger.artifact_name,
                            [{"element": f.element, "verdict": f.verdict.value}
                             for f in ledger.findings])
    ledger.content_digest = digest
    key = os.environ.get("MARIANA_HUMAN_KEY")
    token = os.environ.get("MARIANA_HUMAN_ATTESTATION")
    human_verified = verify_human_attestation(digest, token, key)
    human_claimed = bool(token) and not human_verified
    if attested_identity is None:
        attested_identity = os.environ.get("MARIANA_EXTERNAL_ATTESTED_IDENTITY") or None

    completion = evaluate_completion(ledger, max_posta=max_posta,
                                     external_identity=external,
                                     internal_identity=internal,
                                     human_verified=human_verified,
                                     human_claimed=human_claimed,
                                     attested_identity=attested_identity)
    ledger.completion_state = completion.state
    ledger.source_grade_coverage = source_grade_coverage(ledger)
    ledger.rank_coverage = rank_coverage(ledger)
    ledger.verified_at_source_coverage = verified_at_source_coverage(ledger)
    ledger.belnap_coverage = belnap_coverage(ledger)
    # Record-only (round 21): persist the identities the completion was computed from, so the
    # independence of a run is an auditable ledger property — the attested eye is the adapter-
    # attested one (env/trusted caller), never the model-authored payload (C1 invariant).
    ledger.internal_identity = internal or ""
    ledger.external_attested_identity = attested_identity or ""

    # LEVEL-3 can be NOMINAL (1.15): a different-vendor eye lifts independence to 3 by WHO it is, even if it
    # contributed nothing that met the grounding bar. Without saying so, a reader reads "level 3" as
    # corroboration. Deterministic: count eye claims folded into findings (source_role naming the eye) OR a
    # flow-declared count; conservative default = nominal, so the burden is on PROVING corroboration — the
    # flag still fires if the flow forgot to report it. Mirrors the calibration null-detector caveat: a
    # reassuring signal (independence 3) qualified by whether it means anything.
    if attested_identity:
        _eye_roles = {"external-auditor", "external_auditor", "eye", "independent-eye"}
        _folded = sum(1 for f in ledger.findings
                      if str(getattr(f, "source_role", "")).strip().lower() in _eye_roles
                      or str(getattr(f, "source_role", "")).strip() == attested_identity)
        _declared = int(payload.get("eye_corroborations", 0) or 0)
        if max(_folded, _declared) > 0:
            ledger.eye_corroboration = "corroborated"
        else:
            ledger.eye_corroboration = "none"
            ledger.flags.append(
                "INDEPENDENCE: LEVEL-3 NOMINAL — the independent eye (" + attested_identity +
                ") was called but corroborated nothing that met the grounding bar; independence is "
                "vendor-nominal, not corroborative. Do not read level 3 as agreement.")

    m = metrics_mod.compute(ledger)
    result = AuditResult(ledger=ledger,
                         triage=TriageResult(dimensions_present=[], deploy_roles=[]),
                         completion=completion, metrics=m)
    result.meta = MetaGovernor(None).assess(result, use_llm=False)  # deterministic

    # execution manifest. Scaffolding is MEASURED from real outputs. When the eye was ACTUALLY attested
    # (identity present), external_auditor RAN — recorded deterministically, overriding an
    # under-declaring payload so the record cannot understate the independence.
    execution = dict(payload.get("execution") or {})
    if attested_identity:
        layers = dict(execution.get("layers") or {})
        layers["external_auditor"] = {
            "status": "ran",
            "justification": f"attested independent eye {attested_identity} (credited by the core)"}
        execution["layers"] = layers
    # A1 enforcement: deep-causal is warranted deterministically (HIGH posta + something to cluster). If
    # it was warranted but the payload did not mark it RAN, record the gap — the product path cannot skip
    # a warranted root-cause pass silently. On a small/sparse run it is not warranted, so no flag.
    _dc_ran = str(((execution.get("layers") or {}).get("deep_causal") or {}).get("status", "")).lower() == "ran"
    # R3: "ran" dichiarato per deep_causal vale solo con radici E risposte del giudice cieco nel payload; altrimenti la
    # dichiarazione cade (il livello torna non dichiarato) e il registro lo dice. Emerso in stab1: dichiarato senza sonda.
    # Fiducia solo a chi ha ESEGUITO il passo in codice (l'orchestratore passa trusted_deep_causal, mai il payload).
    if _dc_ran and not trusted_deep_causal and not payload.get("deep_causal_roots"):
        _layers = dict(execution.get("layers") or {}); _layers.pop("deep_causal", None); execution["layers"] = _layers
        _dc_ran = False
        ledger.flags.append("DEEP-CAUSAL DICHIARATO MA NON VERIFICABILE: status ran senza deep_causal_roots; "
                            "la dichiarazione non è accettata.")
    elif _dc_ran and not trusted_deep_causal and not payload.get("root_judgments"):
        ledger.flags.append("DEEP-CAUSAL SENZA GIUDICE: radici dichiarate ma nessuna risposta del giudice cieco "
                            "(root_judgments): le radici restano ipotesi; eseguire --root-probe e il giudice.")
    if deep_causal_warranted(ledger.findings, max_posta) and not _dc_ran:
        ledger.flags.append(
            "DEEP-CAUSAL WARRANTED BUT NOT RUN: high posta with clustering structure (>=5 findings, or "
            ">=2 findings sharing a taxonomy cell, or a conceptual-novel finding) — root-cause clustering "
            "should have run; coverage of non-local roots is unverified.")

    manifest = build_manifest(ledger, execution,
                              triage=payload.get("triage"),
                              governor_ran=result.meta is not None)

    # non-bypassable A+B refusal: records the manifest and forces INVALID_RUN if the rule fails.
    # lotto 2A, V1: un valore fuori vocabolario non diventa un default silenzioso. Entra nel manifesto come
    # lacuna, così la stessa porta non aggirabile (stato, segnale, codice d'uscita 3) vale anche qui.
    from .vocabolario import errori_vocabolario as _ev, segnale as _seg
    _verr = _ev(payload)
    if _verr:
        manifest.run_validity = "INVALID"
        manifest.gaps = list(manifest.gaps) + [_seg(_verr)]
    enforce_run_validity(ledger, manifest)
    if _verr:
        ledger.run_manifest["vocabulary_errors"] = _verr
        try:
            result.completion.state = "INVALID_RUN"
            result.completion.reason = _seg(_verr)
        except Exception:
            pass
    return result
