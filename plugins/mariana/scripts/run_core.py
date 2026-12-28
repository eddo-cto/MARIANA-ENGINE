#!/usr/bin/env python3
"""
run_core.py — the deterministic-core bridge for the Claude Code plugin.

The /audit command collects findings from the (possibly cross-vendor) role
agents and hands them to THIS script. Here the discipline is enforced in CODE,
not in prompts: verdict state machine, defense-gate, coverage-gate, dedup,
metrics, honest independence level, completion (never 'VALIDATED' internally),
and the meta-epistemic governor.

Input JSON (path as arg1, or stdin):
{
  "artifact_name": "spec.md",
  "internal_identity": "anthropic:claude-...",     // model that ran the hive
  "external_identity": "google:gemini-...",        // null if no external eye
  "max_posta": "high",                              // low|medium|high
  "excluded_cells": {"ethics": "no impact on persons"},
  "findings": [ { element, taxonomy_cell, defect_class, posta,
                  accusation:{text,base,evidence,sections},
                  defense:{attempted,present,fact},
                  cost_to_fix, action, declared_limit, sources, severity,
                  source_role } ]
}
Writes <out>/<stem>.ledger.json and <stem>.summary.txt; prints the summary.
"""
from __future__ import annotations
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(_HERE, "..")))  # -> plugin dir (mariana's parent)

from mariana.pipeline import discipline           # THE one disciplined core
from mariana.orchestrator import AuditResult
from mariana import run_metrics as rmx
from mariana import run_registry as reg


def run(payload: dict, out_dir: str) -> AuditResult:
    """Thin product-path wrapper: enforce the discipline (shared with Orchestrator.run) and write the
    ledger, summary, and the longitudinal run record. The attested eye is read from the environment
    (`MARIANA_EXTERNAL_ATTESTED_IDENTITY`) — the agent exports it after actually calling the eye."""
    result = discipline(payload)
    ledger = result.ledger
    # Mariana: corse ripetute sullo stesso artefatto (batteria e consulenza: auditor che usavano il core come banco di
    # prova e ritoccavano le dichiarazioni). Record-only: non impedisce nulla, lo rende visibile.
    import hashlib as _hl
    _src = _hl.sha256((payload.get("source_text") or "").encode("utf-8")).hexdigest()
    try:
        _aid = ledger.artifact_id
        _prev = [r for r in reg.load() if _aid and r.get("artifact_id") == _aid]
        _stesso = [r for r in _prev if r.get("source_sha256") in (None, "", _src)]
        _altro = [r for r in _prev if r.get("source_sha256") not in (None, "", _src)]
        if _stesso:
            ledger.flags.append(f"CORE GIÀ ESEGUITO {len(_stesso)} VOLTA/E SU QUESTO ARTEFATTO (stesso artifact_id nel "
                                f"registro): se rilievi o dichiarazioni sono cambiati tra le corse, il referto deve dire "
                                f"cosa e perché. Una corsa di prova seguita da ritocchi è il ciclo 'corri, correggi, ricorri'."
                                + (f" Di queste, {sum(1 for r in _stesso if not r.get('source_sha256'))} sono registrate "
                                   f"senza impronta del testo: non si può escludere che fossero documenti diversi."
                                   if any(not r.get("source_sha256") for r in _stesso) else ""))
        if _altro:
            ledger.flags.append(f"IDENTITÀ IN CONFLITTO: artifact_id '{_aid}' usato da {len(_altro)} corsa/e su un testo "
                                f"diverso. Non sono corse ripetute: l'identificativo non distingue i documenti; "
                                f"assegnarne uno proprio (bundle_sources.py --id).")
    except Exception:
        pass

    os.makedirs(out_dir, exist_ok=True)
    stem = "".join(c if c.isalnum() else "_" for c in ledger.artifact_name)
    ledger_path = os.path.join(out_dir, f"{stem}.ledger.json")
    with open(ledger_path, "w", encoding="utf-8") as fh:
        fh.write(ledger.to_json())
    summary = (result.summary() if hasattr(result, "summary") else "")
    with open(os.path.join(out_dir, f"{stem}.summary.txt"), "w", encoding="utf-8") as fh:
        fh.write(summary)

    # longitudinal, bias-resistant metrics: accrue one record per run.
    rec = rmx.from_ledger(ledger)
    with open(os.path.join(out_dir, "_runs.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"artifact": ledger.artifact_name, "verdicts": rec.verdicts,
                             "grounding_downgrades": rec.grounding_downgrades,
                             "by_class": rec.by_class,
                             "run_manifest": ledger.run_manifest,
                             "source_grade_coverage": ledger.source_grade_coverage,
                             "rank_coverage": ledger.rank_coverage,
                             "verified_at_source_coverage": ledger.verified_at_source_coverage,
                             "flags": ledger.flags}, ensure_ascii=False) + "\n")

    # single longitudinal run registry (round 21): one line, in ONE known place, capturing the
    # independence actually achieved and the vendor of the eye as first-class fields. Best-effort:
    # a registry write NEVER breaks the audit (see run_registry.append). Record-only.
    _rec = reg.record_from_ledger(ledger, rec, ledger_path=os.path.abspath(ledger_path))
    _rec["source_sha256"] = _src
    reg.append(_rec)
    return result


def emit_schema() -> str:
    """The exact findings payload the orchestrator must produce — template + the
    live enum vocabularies — so the role agent NEVER has to reverse-engineer the
    core (guess class names, list enums by hand). Introspected from the real enums,
    so it can never drift from what the code accepts. One deterministic call
    replaces ad-hoc introspection."""
    from mariana.schema import (DefectClass, Posta, EvidenceBase, CostToFix,
                            ActionState, Verdict)
    from mariana.triage import TAXONOMY
    schema = {
        "payload_template": {
            "artifact_name": "<name shown in the report>",
            "internal_identity": "anthropic:claude-<model that ran the hive>",
            "external_identity": None,
            "max_posta": "high",
            "source_primary_reachable": True,
            "source_text": "<full verbatim text of the artifact (activates the grounding gate)>",
            "artifact_id": "<STABLE id of the artefact across passes — copy the bundle manifest's "
                           "artifact_id, or a slug of the source filename; identical for the L1 and L3 "
                           "pass of the same case. If omitted, the core derives it from source_text.>",
            "evidence_base": ["<document actually supplied, e.g. 'bilancio_2025', 'visura_2026'>"],
            "tema": {"oggetto": {"valore": "<che cosa è il documento, es. 'relazione sul rendiconto 2024'>",
                                 "citazione": "<frase copiata dal documento che lo dice>"},
                     "ente": {"valore": "<ente o soggetto>", "citazione": "<copiata dal documento>"},
                     "tipo_atto": {"valore": "<es. verbale, parere, bilancio>", "citazione": "<copiata>"},
                     "data_atto": {"valore": "<data come stampata>", "citazione": "<copiata>"},
                     "periodo": {"valore": "<es. esercizio 2024>", "citazione": "<copiata>"},
                     "autore": {"valore": "<chi firma o redige>", "citazione": "<copiata>"},
                     "domanda": "<che cosa ha chiesto il committente; dichiarata, non si ancora>"},
            "excluded_cells": {"<taxonomy_cell>": "<why this dimension does not apply>"},
            "triage": {"dimensions_present": ["<taxonomy_cell>", "..."],
                       "deploy_roles": ["verifier", "propagator", "..."]},
            "findings": ["<finding objects: see finding_template>"],
            "execution": {"artifact_class": "<e.g. finance | paper | code | contract>",
                          "layers": {"<layer named in triage.deploy_roles that emitted no finding>":
                                     {"status": "ran|not_applicable",
                                      "justification": "<required with not_applicable>"}}},
            "domain_regulated": False,
            "role_runs": [{"role": "<verifier|propagator|oracle|...>", "context_id": "<id of the separate sub-agent>",
                           "input_sha256": "<sha256 of its prompt + document>", "saw_roles": []}],
            "deep_causal_roots": [{"id": "R1", "statement": "<common cause>", "finding_ids": ["<id>", "<id>"]}],
            "root_judgments": ["<RAW answers of the blind judge to run_core.py --root-probe; never written by you>"],
            "eye_corroborations": 0,
            "verbalized_sampling": ["OPTIONAL, record-only: see verbalized_sampling_template (max 8)"],
            "verbalized_sampling_prereg": "<fingerprint from run_core.py --vs-prereg, computed BEFORE the checks>",
            "goodhart_probe": "OPTIONAL, record-only: see goodhart_probe_template",
        },
        "verbalized_sampling_template": {
            "id": "H1",
            "statement": "<alternative hypothesis: design error, rival explanation, defect not yet considered>",
            "p": 0.2,
            "check": "<the cheap check that would confirm or exclude it>",
            "status": "aperta|controllata_regge|controllata_cade|non_controllabile",
            "evidence": "<outcome of the check, preferably executed; required for controllata_*>",
        },
        "goodhart_probe_template": {
            "pairs": [[{"m": 0.4, "truth": 3}, {"m": 0.9, "truth": 5}]],
            "natural": [{"passes": True, "false_claim": False}],
            "alpha": 0.01,
        },
        "finding_template": {
            "id": "<explicit unique id, e.g. F01>",
            "source_role": "verifier|propagator|reasoner|oracle|<specialist>",
            "element": "<the specific element under audit>",
            "taxonomy_cell": "<one of vocabularies.taxonomy_cell>",
            "defect_class": "<one of vocabularies.defect_class>",
            "posta": "<one of vocabularies.posta>",
            "accusation": {"text": "<the accusation>",
                           "base": "<one of vocabularies.evidence_base>",
                           "evidence": "<VERBATIM quote from source_text, or executed result>",
                           "execution": {"expression": "<pure arithmetic, e.g. 1200*8.5>", "result": 10200,
                                         "contested_quote": "<VERBATIM passage containing the stated value AND the operands>",
                                         "stated_value": 12000},
                           "sections": ["§..", "§.."]},
            "defense": {"attempted": True, "present": False, "fact": None,
                        "evidence": "<VERBATIM passage the defence rests on; without it a holding finding goes to human reading>"},
            "attack": {"attempted": True, "vector": "<the attack move used — from the "
                       "ATTACK VECTORS menu for this defect_class, or 'novel: <describe>'>"},
            "cost_to_fix": "<one of vocabularies.cost_to_fix>",
            "action": "<the corrective action>",
            "declared_limit": "<what you could NOT decide internally>",
            "sources": ["<primary source refs>"],
            "severity": "alta|media|bassa|nessuna",
            "source_grade": 1,
            "source_code": {"A": "A1..A5|A9", "H": "H0|H1|H2|H9", "V": "Vok|V?|Vx", "R": "R1|R2|R3|R9"},
            "norm_version": "<for a cited norm: originale | consolidata al <data> | <data>>",
            "corroborations": [{"origin": "<root issuer of the text, e.g. Gazzetta Ufficiale>", "value": "<value given>", "A": "A1..A5", "testo": "<quote>"}],
            "credential_claim": False,
            "verified_at_source": None,
            "requires_docs": ["<document this finding NEEDS to be closable but that may be absent, "
                              "e.g. 'bilancio_2023_comparativo', 'atto_conferimento', 'dichiarazioni_IVA'>"],
            "proposizione": {"tipo": "calcolo|coerenza|temporale|presenza|norma|valutazione",
                             "oggetto": "<what quantity/statement, a few words>",
                             "valore_affermato": "<the value or statement AS WRITTEN in the document, or null>",
                             "valore_atteso": "<what it should be, or null>", "regola": "<rule or criterion>",
                             "fonte_regola": "<norm/standard, or null>", "luoghi": ["<page or section>"],
                             "conseguenza": "<what it affects, or null>",
                             "cerca": ["<presenza only: 2-4 terms that would appear if the missing content were there>"],
                             "etichette": ["<coerenza: row/column label AS PRINTED for valore_affermato>",
                                           "<... for valore_atteso>"]},
            "action_state": "open",
            "discard_justification": "<REQUIRED when action_state is deliberately_discarded>",
            "rests_on_authority": False,
            "authority_cited": "<the governing norm, required when the defect turns on an external rule>",
        },
        "vocabularies": {
            "taxonomy_cell": list(TAXONOMY),
            "attack_vectors": __import__("mariana.attack_vectors", fromlist=["ATTACK_VECTORS"]).ATTACK_VECTORS,
            "defect_class": [e.value for e in DefectClass],
            "posta": [e.value for e in Posta],
            "evidence_base": [e.value for e in EvidenceBase],
            "cost_to_fix": [e.value for e in CostToFix],
            "action_state": [e.value for e in ActionState],
            "verdict_OUTPUT_ONLY": [e.value for e in Verdict],
        },
        "rules": [
            "PROPOSIZIONE IN FORMA ESEGUIBILE (P3): coerenza -> valore_affermato e valore_atteso con UN importo "
            "ciascuno (come stampato, oppure l'atteso calcolato), eventuali altri valori in altri_valori, luoghi = la "
            "pagina di ciascun valore come nei marcatori [pagina NN]; temporale -> una data o un anno ciascuno; "
            "presenza -> se un'alternativa non è sciolta copiala letterale in valore_affermato (es. 'sono/non sono'), "
            "se un contenuto manca metti in cerca 2-4 termini che comparirebbero se ci fosse. Se il rilievo NON entra "
            "in questa forma, lascia i valori in parole: non semplificare l'accusa per renderla controllabile. "
            "COMPLETEZZA: ogni importo che citi in accusation.text deve comparire anche nella proposizione "
            "(valore_affermato, valore_atteso, altri_valori o regola); se l'accusa contiene più affermazioni, "
            "metti nella proposizione quella principale e gli importi delle altre in altri_valori. "
            "ETICHETTE (coerenza): in etichette scrivi, per valore_affermato e poi per valore_atteso, l'etichetta della "
            "riga o colonna in cui ciascun importo è stampato, copiata dal documento.",
            "A defence counts only if defense.evidence quotes the source verbatim (same rule as accusations): a finding that "
            "holds on an unquoted defence is routed to human reading (DIFESA NON ANCORATA), never condemned.",
            "base=execution: an executed result is NOT a quote. To make it ground a condemnation, fill accusation.execution: "
            "the core recomputes the expression, requires the contested passage verbatim, the stated value and every operand "
            "inside that passage (or a declared constant 7/8/12/24/60/100/365/366/1000/1024), and the recomputed value to "
            "contradict the stated one. External constants (tax rates, unit conversions) do not anchor: such findings stay "
            "NEEDS_READING for a human.",
            "Every enum field (posta, defect_class, cost_to_fix, action_state, temporal_status, accusation.base, "
            "taxonomy_cell, max_posta) must use a value from `vocabularies`: an unknown value is NOT defaulted, it makes "
            "the run INVALID_RUN (VOCABOLARIO NON RICONOSCIUTO).",
            "Attempt the STRONGEST defense first for every accusation (defense.attempted=true); "
            "condemnation without a recorded defense is impossible.",
            "accusation.evidence must be VERBATIM from source_text (grounding gate) or an executed "
            "result; a paraphrase is downgraded to 'must be read by a human'.",
            "A non_local_* / conceptual finding needs >= 2 cited sections in accusation.sections.",
            "source_grade 1 ONLY for the official publisher's own text (Normattiva, Gazzetta Ufficiale, EUR-Lex, the "
            "issuer's own site, the filed document itself); a private reproduction of a code or a database is 2. "
            "source_grade: 1=primary filed/executed, 2=institutional/secondary, 3=generalist, "
            "9=undeclared. A condemnation resting on grade>1 is downgraded to NEEDS_READING when a "
            "primary is reachable.",
            "source_code (rank ancorato, docs/RANK_FONTI.md): code of the load-bearing datum. H9 = the datum was NOT read "
            "in a document (model answer or unknown origin): a condemnation on H9 or on a superseded version (Vx) is "
            "downgraded to NEEDS_READING. R = type of fact (R1 known and widely reported before the model cut-off, R2 "
            "before but rarely reported, R3 after the cut-off). Each coded finding gets base_errore, the measured error "
            "rate of its class. A cited norm without norm_version carries the VERSIONE reservation. defense.source_code: a finding that "
            "holds on a defence datum coded H9 or Vx goes to NEEDS_READING. corroborations: the first entry is the load-bearing source; "
            "copies (same origin or same text) count once; a contradiction by a better-ranked source (I4) sends the finding to NEEDS_READING.",
            "credential_claim/verified_at_source (reputation & credential claims — partner status, "
            "rating, review count, award): set credential_claim=true and verified_at_source=true ONLY "
            "if the claim was read on the PRIMARY authoritative source (the official directory / the "
            "review portal itself). An aggregator, a search snippet, or the subject's own page is "
            "self-declared (verified_at_source=false). A claim marked verified_at_source=true whose "
            "source_grade is worse than 1 is auto-downgraded to self-declared and flagged.",
            "attack (dual of defense): on every finding set attack.attempted=true and attack.vector to "
            "the move you used (from vocabularies.attack_vectors for the defect_class, or 'novel: ...'). "
            "A cleared element (ARTIFACT_HOLDS) with no declared attack is flagged by the attack-gate as a "
            "possible rubber-stamp — record-only, it never changes a verdict, but the silence becomes visible.",
            "TEMA (specchio di sintesi): ogni voce di `tema` ha un valore e una citazione copiata dal documento che "
            "contiene quel valore; il codice la cerca nel testo e indica la pagina. Voci non trovate restano "
            "'dichiarate, non ancorate'. Omettere una voce invece di inventarla.",
            "requires_docs / evidence_base: list on each finding the documents it NEEDS to be closable "
            "(a prior-year comparative, a notarial deed, the VAT returns); list in the run's evidence_base "
            "the documents actually supplied. A finding whose requires_docs are NOT in evidence_base cannot "
            "be asserted: it is forced to NEEDS_EXPERT with the missing documents named. Raise the question, "
            "do not suppose the answer from documents you do not have.",
            "On a HIGH-posta run record >= 1 hypothesis with action_state=deliberately_discarded, "
            "so the false-positive rate is MEASURED, not asserted.",
            "Verdicts are OUTPUT-ONLY — the code assigns them. Never put a verdict in a finding.",
            "The independent eye comes from MARIANA_EYE (env). After ACTUALLY calling it, export "
            "MARIANA_EXTERNAL_ATTESTED_IDENTITY=<eye.identity> so the core credits level 3. Never fake one.",
        ],
        "run": "python3 run_core.py <findings.json>   (writes ledger + summary to $MARIANA_OUT)",
    }
    return json.dumps(schema, ensure_ascii=False, indent=2)


def metrics_report(out_dir: str) -> str:
    """Longitudinal panel + bias_audit over all accrued runs in out_dir.
    Descriptive only; no single score; abstention never counts as success."""
    path = os.path.join(out_dir, "_runs.jsonl")
    if not os.path.exists(path):
        return f"Nessuno storico run (_runs.jsonl) in {out_dir}"
    runs = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        d = json.loads(line)
        runs.append(rmx.RunRecord(verdicts=d.get("verdicts", {}),
                                  grounding_downgrades=d.get("grounding_downgrades", 0),
                                  by_class=d.get("by_class", {})))
    panel = rmx.compute(runs)
    warns = rmx.bias_audit(panel)
    return (panel.as_text() + "\n\n=== bias_audit ===\n" +
            ("\n".join("- " + w for w in warns) if warns else "- nessuna firma degenere"))


USAGE = """\
run_core.py — deterministic-core bridge (verdict state machine, defense-gate,
coverage-gate, dedup, metrics, meta-epistemic governor).

Usage:
  run_core.py --schema             print the EXACT findings schema + enum vocab
                                   (produce your findings.json to match this)
  run_core.py <findings.json>      run the core on a findings payload
  run_core.py                      same, reading the payload from stdin
  run_core.py --metrics [dir]      longitudinal, bias-resistant metrics panel
  run_core.py --registry [path]    portfolio panel over the single run registry
  run_core.py --consolidate <root...>  back-fill the registry from scattered ledgers
  run_core.py --signature [path]   diachronic cross-vendor shift (descriptive)
  run_core.py --help               this message
  run_core.py --version            print the engine version
  run_core.py --root-probe <findings.json>  print the BLIND probe for the declared common causes (1.19)
  run_core.py --vs-prereg <ipotesi.json>  print the fingerprint to put in verbalized_sampling_prereg (before checks)
  run_core.py --referto <ledger.json> <manifest.json>  referto consistency gate (exit 4 on overstatements)

Environment:
  MARIANA_OUT       output directory for this run (default: ./mariana_out)
  MARIANA_REGISTRY  explicit path of the single run registry (jsonl); else
                MARIANA_HOME/RUN_REGISTRY.jsonl, else ~/.mariana/RUN_REGISTRY.jsonl
  MARIANA_BOX       optional box label recorded on each registry line

The payload schema is documented in the module docstring at the top of this
file. The core NEVER reports VALIDATED on internal grounds: the best internal
state is EXTERNAL_REVIEW_PENDING, and closure belongs to a human reviewer.
"""


def _utf8_stdio() -> None:
    """Force UTF-8 stdout/stderr so a summary with accented text or box glyphs does not
    crash on the Windows console codepage (cp1252). A real run had to work around this
    by exporting PYTHONIOENCODING by hand; make it intrinsic. No-op where unsupported."""
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


_PENDING_MARKER = ".audit_pending"


def _mark_audit_pending(out_dir: str) -> None:
    """Drop a marker the moment an audit fetches the schema (the first mandatory
    step). It is cleared ONLY by a completed core run (below). If a surprise — an
    exception, a tool error, or the model deciding to write a prose 'referto'
    instead of invoking the core — derails the run, the marker survives and the
    Stop hook rejects the session. This is engineered, non-bypassable enforcement
    of 'the deterministic core is not optional': it does not rely on the model
    remembering to run the core."""
    try:
        import datetime
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, _PENDING_MARKER), "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"started_at": datetime.datetime.now(
                datetime.timezone.utc).isoformat()}))
    except Exception:
        pass  # never let bookkeeping break the audit


def _clear_audit_pending(out_dir: str) -> None:
    """The core ran and wrote a ledger — the disciplined path completed (even an
    INVALID_RUN counts: the core adjudicated it). Remove the marker."""
    try:
        os.remove(os.path.join(out_dir, _PENDING_MARKER))
    except OSError:
        pass


def main(argv: list[str] | None = None) -> int:
    _utf8_stdio()
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = os.environ.get("MARIANA_OUT", os.path.join(os.getcwd(), "mariana_out"))

    if argv and argv[0] in ("-h", "--help", "help"):
        print(USAGE)
        return 0

    if argv and argv[0] in ("-V", "--version"):
        from mariana import __version__
        print(f"mariana-engine {__version__}")
        return 0

    # emit the exact findings schema + enum vocabulary, so the orchestrator produces
    # a valid payload instead of reverse-engineering the core live (the improvisation
    # a real Claude Code run exposed: guessing class names, listing enums by hand).
    if argv and argv[0] == "--schema":
        # R3: il marcatore resta nella cartella di uscita (predefinita: cwd/mariana_out, che il gancio di arresto di
        # Claude Code controlla), ma MAI dentro il repository del motore: lì sporcava l'albero e non serve a nessun gancio.
        _engine = os.path.abspath(os.path.join(_HERE, ".."))
        if os.path.abspath(out_dir).startswith(_engine + os.sep):
            print("[mariana] MARIANA_OUT punta dentro il motore: marcatore non scritto; impostare MARIANA_OUT "
                  "nella cartella della corsa.", file=sys.stderr)
        else:
            _mark_audit_pending(out_dir)   # an audit has started; only a core run clears this
        print(emit_schema())
        return 0

    # longitudinal metrics mode:  run_core.py --metrics [out_dir]
    if argv and argv[0] == "--metrics":
        if len(argv) > 1:
            out_dir = argv[1]
        print(metrics_report(out_dir))
        return 0

    # single-registry portfolio panel:  run_core.py --registry [path]
    if argv and argv[0] == "--registry":
        print(reg.render(argv[1] if len(argv) > 1 else None))
        return 0

    # back-fill the single registry from scattered ledgers:
    #   run_core.py --consolidate <root> [<root> ...]
    if argv and argv[0] == "--consolidate":
        roots = argv[1:] or [os.getcwd()]
        rep = reg.consolidate(roots, box=os.environ.get("MARIANA_BOX", ""))
        print(f"consolidate: scansionati {rep['scanned']} ledger, aggiunti "
              f"{rep['added']}, saltati {rep['skipped']} -> {rep['path']}")
        return 0

    # diachronic cross-vendor signature (descriptive):  run_core.py --signature [path]
    if argv and argv[0] == "--signature":
        print(reg.signature(argv[1] if len(argv) > 1 else None))
        return 0

    # blind probe for declared common causes (1.19):  run_core.py --root-probe findings.json
    if argv and argv[0] == "--root-probe":
        from mariana.root_support import build_probe
        if len(argv) < 2:
            print("run_core.py --root-probe <findings.json>", file=sys.stderr)
            return 2
        with open(argv[1], encoding="utf-8") as fh:
            print(json.dumps(build_probe(json.load(fh)), ensure_ascii=False, indent=1))
        return 0

    # verbalized sampling pre-registration:  run_core.py --vs-prereg ipotesi.json  (BEFORE running the checks)
    if argv and argv[0] == "--vs-prereg":
        from mariana.verbalized_sampling import impronta
        with open(argv[1], encoding="utf-8") as fh:
            print(impronta(json.load(fh)))
        return 0

    # referto consistency gate:  run_core.py --referto ledger.json manifest.json   (exit 4 if overstatements)
    if argv and argv[0] == "--referto":
        from mariana.referto_guard import check_referto_consistency
        if len(argv) < 3:
            print("run_core.py --referto <ledger.json> <manifest.json>", file=sys.stderr)
            return 2
        with open(argv[1], encoding="utf-8") as fh:
            ledger = json.load(fh)
        with open(argv[2], encoding="utf-8") as fh:
            manifest = json.load(fh)
        v = check_referto_consistency(ledger, manifest)
        if v:
            print("REFERTO NOT CONSISTENT WITH THE LEDGER — fix before shipping:")
            for x in v:
                print(f"  - {x}")
            return 4
        print("referto consistent with the ledger (no overstatements).")
        return 0

    if argv and argv[0].startswith("-"):
        print(f"run_core.py: unknown option {argv[0]!r}\n", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return 2

    src = argv[0] if argv else None
    try:
        if src:
            with open(src, encoding="utf-8") as fh:
                payload = json.load(fh)
        else:
            if sys.stdin.isatty():
                print("run_core.py: no payload given and stdin is a terminal.\n",
                      file=sys.stderr)
                print(USAGE, file=sys.stderr)
                return 2
            payload = json.load(sys.stdin)
    except FileNotFoundError:
        print(f"run_core.py: payload file not found: {src}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as e:
        where = src or "<stdin>"
        print(f"run_core.py: {where} is not valid JSON (line {e.lineno}, "
              f"column {e.colno}): {e.msg}", file=sys.stderr)
        return 2

    if not isinstance(payload, dict) or "findings" not in payload:
        print("run_core.py: payload must be a JSON object containing a "
              "'findings' list. See --help.", file=sys.stderr)
        return 2

    result = run(payload, out_dir)
    _clear_audit_pending(out_dir)   # the core ran and wrote a ledger: disciplined path complete
    print(result.summary())
    print(f"\nwritten to: {out_dir}")
    if result.ledger.run_manifest.get("run_validity") != "VALID":
        print("\nINVALID_RUN: the run failed a non-bypassable validity rule (A+B execution or vocabulary; see flags). "
              "It is written for inspection but cannot be closed.", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
