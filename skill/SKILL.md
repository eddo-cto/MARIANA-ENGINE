---
name: mariana-engine
description: Adversarial audit of any artifact (code, spec, paper, model, contract, dossier, experimental design) with the Mariana engine 0.2.0: blind hostile roles, deterministic core with calibrated thresholds, anti-Goodhart probe, verbalized-sampling routine and causal-net (cogenza) measurement; never reports validated on internal grounds.
---

# Mariana (0.2.0)

Derived from Adversarial Audit Engine 1.20.0 by the same author and made independent
(repo: https://github.com/eddo-cto/MARIANA-ENGINE). The LLM finds defects; the package
`mariana` keeps it honest. **Internal grounds never reach VALIDATED**: the maximum internal
state is `EXTERNAL_REVIEW_PENDING` / `RELIABLE_WITH_RESERVATIONS`. Verdicts are OUTPUT-ONLY.

This skill is the claude.ai companion of the Claude Code plugin `mariana-engine`. In Claude
Code prefer the plugin: its Stop hook enforces the core run and the governor. Here nothing
enforces them, so steps 7 and 8 are your duty.

## Which core
Bundled core = `SK` (this directory). If GitHub is reachable, the repo is the reference:
```bash
git clone https://github.com/eddo-cto/MARIANA-ENGINE /home/claude/mariana_repo || git -C /home/claude/mariana_repo pull
SK=/home/claude/mariana_repo/plugins/mariana     # else SK=<this skill's directory>
cd $SK && python3 -m pytest -q                    # full self-check only from the repo
python3 -c "import sys; sys.path.insert(0,'$SK'); import mariana; print(mariana.__version__)"
```
Print the version used and never mix cores within one run.

## Setup
```bash
export PYTHONPATH="$SK" PYTHONDONTWRITEBYTECODE=1
export MARIANA_OUT=/home/claude/mariana_out
export MARIANA_REGISTRY=/home/claude/mariana_out/RUN_REGISTRY.jsonl
```
Type-I calibration is wired by default (`benchmarks/type1_calibration`); set payload
`internal_identity` to the real model (e.g. `anthropic:claude-opus-5-5`) or the core cannot
cite the measured false-demolition rate.

## Before every step
Check explicitly whether you are wrong (design errors, overclaims, missed claims) and say so.
Thresholds: read `mariana/soglie.py`; a `NON_TARATA` threshold is cited as a hypothesis.

## Flow
Full spec in `reference/commands/audit.md`; role prompts in `reference/agents/`.
0. **Spec and sources.** Several documents → `python3 $SK/scripts/bundle_sources.py -o in.md ...`;
   `evidence_base` = manifest ids, `artifact_id` stable across passes.
   The bundle refuses illegible extractions (exit 3: scanned page with no text, or a font with no Unicode map
   giving only symbols): supply OCR or a verified transcription, never --consenti-illeggibili silently. A
   'sospetto' warning (ligature artefacts like 'Vi1orio') means checking those words on the page first.
1. **Triage** on `premises, inputs, mechanisms, outputs, boundary, interface`; justify every
   exclusion. Regulated domain → `domain_regulated: true` and `authority_cited` on normative findings.
2. **Oracle**: facts with graded sources (1 primary … 9 undeclared), never verdicts. Code each load-bearing datum with
   `source_code` {A,H,V,R} (docs/RANK_FONTI.md): H9 = not read in a document (model memory) → a condemnation on it goes
   to NEEDS_READING; Vx = superseded version → same. Give `norm_version` for every cited norm. The core stamps the
   measured error base of the class (`base_errore`): memory on technical, rarely reported facts was wrong 74% of the time.
   `source_code` is CHECKED, not trusted: H0-H2 need a verbatim `quote` (or the accusation quote) present in
   source_text, else H9; A1-A3 on a datum not read in the audited document need a `url` on an institutional domain,
   else A4 (other domain) or A9 (no url). Do not code all findings alike.
   Code the defence datum too (`defense.source_code`), and list `corroborations` with their root `origin`: copies of the
   same text count once; a contradiction by a better-ranked source sends the finding to NEEDS_READING.
3. **Hostile roles, blind to each other**: verifier (recompute, execute), propagator (≥2
   sections), specialists. If you can launch sub-agents, run EACH role as a separate sub-agent that sees only the
   artifact (never another role's findings), and attest it in payload `role_runs`:
   [{"role","context_id" (the sub-agent id),"input_sha256" (sha256 of the exact prompt+input given),"saw_roles":[]}].
   Without attestation the core flags RUOLI NON CIECHI and marks agreement between roles as not independent;
   identical findings from two roles are merged (`corroborated_by`). Every finding: `defense.attempted` and `attack.attempted` + vector; a defense that makes a finding hold needs a verbatim `defense.evidence`, or the core routes it to human reading.
3b. **Verbalized sampling (record-only).** Up to 8 alternative hypotheses (design errors,
   rival explanations, missed defects) with probability declared before checking (sum ≤ 1),
   the cheap check, and the outcome where run → payload `verbalized_sampling`. Code rules:
   no check → `non_controllabile`; checked without evidence → `aperta`; >8 truncated;
   <50% checked → `BASSA_RESA`. No hypothesis changes a verdict; one that survives
   (`controllata_regge`) becomes a real finding only if it meets the grounding bar.
   Prefer 3 checked to 8 listed. Run the sampling in parallel with the roles when you can
   (a separate sub-agent), never as a substitute for them.
4. **Deep-causal** (declaring it `ran` without `deep_causal_roots` is rejected; roots without `root_judgments`
   are flagged DEEP-CAUSAL SENZA GIUDICE) when the A1 trigger fires (HIGH posta and ≥5 findings, or ≥2 in one cell,
   or a conceptual-novel finding). Roots → `deep_causal_roots`; then
   `python3 $SK/scripts/run_core.py --root-probe findings.json`, hand only that packet to a
   fresh judge with no context, put its raw answers in `root_judgments`. Never guess the key.
5. **Independence.** Here the network normally blocks other vendors: the run is level 1;
   declare `external_auditor` as `not_applicable` with justification. Never fake an identity.
   Confidential client documents never go to third-party endpoints.
6. **findings.json**: `python3 $SK/scripts/run_core.py --schema` for the exact template.
   `source_text` byte-for-byte; `accusation.evidence` one atomic verbatim quote (≥30 chars, or 16–29 if it
   occurs once); for a recomputation fill `accusation.execution` {expression, result, contested_quote, stated_value}; explicit unique `id`s; `requires_docs` declared honestly; HIGH posta →
   ≥1 `deliberately_discarded` hypothesis with its `discard_justification`; ≥1 internal limit;
   every required layer emitted or declared in `execution.layers`.
   Optional, record-only: `goodhart_probe` (see 9) and `verbalized_sampling`.
7. **Core — one invocation, non-bypassable**: `python3 $SK/scripts/run_core.py findings.json`.
   Do not run, patch and re-run to improve verdicts.
8. **Governor — always**: `python3 $SK/scripts/governor_check.py`.

## 9. Anti-Goodhart probe (when a metric was optimized)
Use when the artifact reports a metric that was itself a target (benchmark, interpretability
score, KPI). Needs paired data: same system, branched before the pressure, with metric `m`
(higher = more satisfied) and true property `truth` (higher = worse); optional `natural`
cases (`passes`, `false_claim`). Signals: `GOODHART` (m up and truth worse, both significant)
and `METRICA INVALIDA IN ORIGINE` (false claims among unoptimized passers ≥ 0.3).
Without pairs, do not run it: say the data cannot separate the two cases.
Calibrated only on toy MLPs; false alarms under stochastic training not measured — say so.

## 10. Causal nets (cogenza)
For replayable systems only (simulations, pipelines, deterministic code): `mariana.cogenza`
gives minimal sufficient sets (exact up to 16 candidates), overdetermination, class N/R/S,
random-order estimator, obstruction across contexts. Frozen random outcomes measure
reachability on a sample, not full intervention; cross-level minimality inflates "depth"
overdetermination (pass `depth_of`). It never feeds verdicts and makes no substantive prediction.

## 11. Deterministic pieces for public-sector accounts (P2–P5)
All record-only unless stated; none decides a verdict. Declared calibration in CHANGELOG.md.
- **Tema (specchio di sintesi)**: payload `tema` (oggetto, ente, tipo, data, periodo), each with a verbatim quote;
  the core anchors it to the text, unanchored items are shown as "declared". See `--schema`.
- **P2 proposizione**: optional `proposizione` on a finding {tipo, oggetto, valore_affermato, valore_atteso, regola,
  fonte_regola, luoghi, conseguenza}; used to merge duplicates (rule D4, untuned thresholds).
- **P3 prove per tipo** (coerenza, temporale, presenza): annotation only; its SAL did not pass (mariana/taratura_p3.py).
- **P4 modello atteso** (rendiconto dei comuni): `python3 $SK/scripts/modello_atteso.py rendiconto_comuni_2022 --prompt`
  gives the inputs to extract; two independent extractions, then
  `modello_atteso.py rendiconto_comuni_2022 A.json B.json fascicolo.md -o esiti.json`; pass `--indicatori esiti.json`
  to referto.py. Says what the document reveals about the entity, not defects of the document.
- **P5 consequence propagator** (d.lgs. 118/2011 result, equilibri, cassa, residui): tabella = values agreed by two
  blind transcriptions, then `python3 $SK/scripts/conseguenze.py tabella.json X printed true [--origine O --parte P]`
  (or `--verifica`). Out-of-sample (banco B, 02/01/2027): no silent error when it decides on errors that break
  identities; blind to compensating errors (60% silent errors there); often abstains without `origine`. An LLM
  given the same schema matched or beat it: use P5 as a verifiable check on a finding, never as the judgement,
  and report its abstentions as such.

## Closure guards and report
Report verbatim: completion state, independence level, verdict counts, grounding,
evidence-sufficiency, attack gate, ROUTING SENTINEL, DEFENSE LEVER, GAUGE, ALL-HELD, root
support, Type-I citation, and the record-only notes (BASSA_RESA, VS candidates, GOODHART /
METRICA INVALIDA IN ORIGINE). Before a referto ships run
`python3 $SK/scripts/run_core.py --referto <ledger.json> <manifest.json>`; exit 4 = overstatements to fix.
Deliver the ledger JSON as a file and hand the residue to a human.

## Written referto (always)
Every audit ends with the written referto, generated from the ledger — never written by hand:
```bash
python3 $SK/scripts/referto.py $MARIANA_OUT/<artifact>.ledger.json -o "Referto Mariana - <name>.html" \
    --governor <governor output file> --pdf
```
Page 1 is always the four-quadrant summary (green verified and safe, yellow minor findings, red serious
findings, white not assessable), each with its rate; green reliability is shown only when the defenses carry
a source code with a measured base. The generator refuses to build a referto that fails referto_guard.
Send the PDF (or HTML) as a file. For a confidential artifact it stays a private file: never publish it or
put it in a repository.
