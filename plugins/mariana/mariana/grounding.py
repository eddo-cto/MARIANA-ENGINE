"""
grounding.py — deterministic anti-hallucination gate (Round-3 hardened).

Guarantee (deterministic, strong): a condemning finding's quote must EXIST
verbatim in the source. No fabrication can condemn.

NOT a guarantee (fundamentally semantic): faithful MEANING. A real substring can
be quote-mined out of a negated/exception context. We cannot solve this with a
string matcher, so the honest design is: a CONSERVATIVE, sentence-scope context
check that, when in doubt, BLOCKS condemnation and routes to the human. It
over-flags (some legitimate findings go to NEEDS_READING) — the safe direction,
consistent with "only the human validates meaning."

Round-3 fixes vs the naive version:
  - zero-width / format chars stripped (were silent recall killers);
  - negation/exception check moved from a 16-char window to the WHOLE containing
    SENTENCE, with an expanded marker set, catching negation-gap / trailing
    negation / exception markers that evaded the window.

Stdlib only.
"""
from __future__ import annotations

import re
import unicodedata

_GROUNDED_BASES = {"reading", "execution", "domain_knowledge"}
_MIN_QUOTE_CHARS = 30   # Mariana C2: tarata (calibrazioni/ESITI_lotto1.md); era 12
_MIN_QUOTE_CHARS_UNICA = 16   # Mariana lotto 2D, S2': citazione 16-29 accettata se compare una sola volta (calibrazioni/ESITI_lotto2D.md)
_MIN_CONTEXT_CHARS = 12  # solo per il segnale di rischio da negazione (non accetta prove): non tarata, valore originale

_NEG_MARKERS = (
    " non ", " non e' ", " non è ", " ne' ", " né ", " senza ", " salvo ",
    " fatto salvo ", " ad esclusione ", " tranne ", " escluso ", " esclusa ",
    " esclusi ", " escluse ", " divieto ", " vietat", " in nessun caso ",
    " in alcun caso ", " a meno che ", " fatta eccezione ", " purche ",
    " preclus", " inammissibil", " illegittim", " nullo ", " decade ", " salvo che ",
)
_ZERO_WIDTH = {0x200b: None, 0x200c: None, 0x200d: None, 0x2060: None,
               0xfeff: None, 0x00ad: None}

DEFAULT_BOILERPLATE = (
    "la presente copia informatica, destinata unicamente alla pubblicazione sull'albo pretorio on line",
    "e' conforme al documento originale ai sensi del d.lgs. n. 82/2005",
    "il corrispondente documento digitalmente firmato e' conservato negli archivi",
)


def normalize(s: str) -> str:
    if not s:
        return ""
    s = unicodedata.normalize("NFKC", s)
    s = s.translate(_ZERO_WIDTH)
    s = "".join(ch for ch in s if ch >= " " or ch in "\n\t")
    s = (s.replace("’", "'").replace("‘", "'")
           .replace("“", '"').replace("”", '"')
           .replace("–", "-").replace("—", "-").replace(" ", " "))
    s = re.sub(r"(\w)-\s+(\w)", r"\1\2", s)
    s = s.lower()
    s = re.sub(r"\s+", " ", s).strip()
    return s


def is_grounded(quote: str, source: str) -> bool:
    q = normalize(quote)
    if len(q) < _MIN_QUOTE_CHARS_UNICA:
        return False
    s = normalize(source)
    if len(q) < _MIN_QUOTE_CHARS:      # citazione breve: vale solo se compare una sola volta (S2'), sovrapposte comprese
        from .prove import conta_sovrapposte
        return conta_sovrapposte(s, q) == 1
    return q in s


_FOOTNOTE_RE = re.compile(r"\b\d{1,3}\b")


def _norm_fn(s: str) -> str:
    """normalize() + footnote-marker tolerance: drop standalone 1-3 digit tokens
    (inline footnote/paragraph numbers) from BOTH sides so a real quote broken only
    by 'interest 53, an interest' still matches. Applied symmetrically, so it cannot
    make a fabricated string match — it only removes short numerals present on both."""
    s = normalize(s)
    s = _FOOTNOTE_RE.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def _atomic_fragments(evidence: str) -> list[str]:
    """Explicitly-quoted spans (between " " or « »), each further split on an ellipsis
    used INSIDE a quote to join two passages. Editorial glue outside quotes is ignored."""
    spans = re.findall(r'"([^"]+)"', evidence) + re.findall(r"«([^»]+)»", evidence)
    frags: list[str] = []
    for sp in spans:
        for fr in re.split(r"\.\.\.|…", sp):
            fr = fr.strip()
            if len(_norm_fn(fr)) >= _MIN_QUOTE_CHARS:
                frags.append(fr)
    return frags


def stamp_evidence_spans(findings: list, source_text: str) -> int:
    """RECORD-ONLY (1.13): fill accusation.evidence_span = [start,end] with the RAW byte offsets of the
    evidence quote in source_text, so a referto can make the citation clickable. Exact match first; else the
    first atomic (quoted) fragment. Leaves the span None when nothing locates. Never changes a verdict.
    Returns how many spans were stamped."""
    if not source_text:
        return 0
    stamped = 0
    for f in findings:
        acc = getattr(f, "accusation", None)
        if acc is None or getattr(acc, "evidence_span", None) is not None:
            continue
        ev = getattr(acc, "evidence", "") or ""
        candidates = [ev] + _atomic_fragments(ev)
        for c in candidates:
            c = c.strip()
            if not c:
                continue
            i = source_text.find(c)
            if i >= 0:
                acc.evidence_span = [i, i + len(c)]
                stamped += 1
                break
    return stamped


def is_grounded_fragments(evidence: str, source: str) -> bool:
    """Recover evidence that is verbatim but broken by footnote markers or composite
    '...' joins: EVERY explicitly-quoted, footnote-normalized fragment must be present.
    Preserves 'no fabrication condemns' — one absent fragment fails the whole."""
    frags = _atomic_fragments(evidence)
    if not frags:
        return False
    src = _norm_fn(source)
    return all(_norm_fn(fr) in src for fr in frags)


def _strip_boiler(text: str, bp) -> str:
    for b in bp:
        text = text.replace(b, " ")
    return re.sub(r"\s+", " ", text).strip()


def is_grounded_fuzzy(quote: str, source: str, boilerplate=DEFAULT_BOILERPLATE) -> bool:
    q = _strip_boiler(normalize(quote), boilerplate)
    src = _strip_boiler(normalize(source), boilerplate)
    if len(q) < _MIN_QUOTE_CHARS:
        return False
    return q in src


def _containing_sentence(src_norm: str, quote_norm: str) -> str:
    idx = src_norm.find(quote_norm)
    if idx < 0:
        return ""
    left = src_norm.rfind(". ", 0, idx)
    start = 0 if left < 0 else left + 2
    right = src_norm.find(". ", idx + len(quote_norm))
    end = len(src_norm) if right < 0 else right
    return src_norm[max(start, idx - 220):min(end, idx + len(quote_norm) + 220)]


def negation_context_risk(quote: str, source: str) -> bool:
    qn = normalize(quote)
    src = normalize(source)
    if len(qn) < _MIN_CONTEXT_CHARS or qn not in src:
        return False
    sent = " " + _containing_sentence(src, qn) + " "
    quote_pad = " " + qn + " "
    for m in _NEG_MARKERS:
        if m in sent and m not in quote_pad:
            return True
    return False


def classify(quote: str, source: str) -> str:
    if is_grounded(quote, source):
        return "negation_risk" if negation_context_risk(quote, source) else "strict"
    if is_grounded_fragments(quote, source):
        # verbatim fragments, only footnote-/ellipsis-broken -> as strong as a strict match
        frags = _atomic_fragments(quote)
        if any(negation_context_risk(fr, source) for fr in frags):
            return "negation_risk"
        return "strict"
    if is_grounded_fuzzy(quote, source):
        return "fuzzy"
    return "absent"


def enforce_grounding(findings: list, source_text: str,
                      source_trust: str = "high") -> list[str]:
    """source_trust ('high'|'medium'|'low'): reliability of `source_text`. When the
    source came from OCR (medium/low), even a STRICT verbatim match is NOT allowed to
    back a condemnation -- the source itself is uncertain (a misread glyph could fake
    or break a match). Such findings are routed to human verify. OCR trust contract."""
    from .schema import Verdict
    notes: list[str] = []
    CONDEMNING = (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED, Verdict.PENDING)
    reasons = {
        "negation_risk": "GROUNDING: la frase-fonte contiene una negazione/eccezione che la citazione omette -> possibile fuori-contesto",
        "fuzzy": "GROUNDING: presente solo in forma non-verbatim (impaginazione) -> verificare a mano",
        "absent": "GROUNDING: quote non trovata verbatim nella fonte -> possibile allucinazione",
        "ocr_source": "GROUNDING: fonte da OCR (testo non certo) -> nessuna condanna su match verbatim; verifica umana",
    }
    ocr_source = source_trust not in ("high", None)
    for f in findings:
        base = getattr(f.accusation, "base", None)
        base_val = base.value if hasattr(base, "value") else base
        if base_val not in _GROUNDED_BASES:
            continue
        quote = getattr(f, "quote", None) or getattr(f.accusation, "evidence", "") or ""
        if base_val == "execution" and getattr(f.accusation, "execution", None):
            # Mariana 2E: un ricalcolo strutturato che contraddice un valore citato letteralmente vale come aderente
            from .prove import verifica_strutturata
            try:
                ok, det = verifica_strutturata(f.accusation.execution, source_text)
            except Exception as _e:   # un rilievo malformato non deve far cadere il core (audit del codice, F05)
                ok, det = False, f"verifica non eseguibile: {type(_e).__name__}"
            f.accusation.execution = dict(f.accusation.execution, verifica=det, verificata=ok)
            if ok and not ocr_source:
                continue
        label = classify(quote, source_text)
        if label == "strict" and not ocr_source:
            continue
        reason_key = "ocr_source" if (label == "strict" and ocr_source) else label
        if f.verdict in CONDEMNING:
            f.verdict = Verdict.NEEDS_READING
        f.declared_limit = ((f.declared_limit + " | ") if f.declared_limit else "") + reasons[reason_key]
        notes.append(f"{f.id}: {reason_key} -> NEEDS_READING")
    return notes


def enforce_defense_grounding(findings: list, source_text: str) -> list:
    """Mariana lotto 3 (D1): una difesa conta solo se ancorata. Un rilievo vivo che 'regge' per difesa senza una
    citazione letterale del testo in `defense.evidence` va a lettura umana (mai a condanna). Simmetrico alla porta
    sulle accuse: ogni leva dichiarata che decide un verdetto deve poggiare su un passo verificabile."""
    from .schema import Verdict
    notes = []
    for f in findings:
        if f.verdict != Verdict.ARTIFACT_HOLDS or f.action_state.value == "deliberately_discarded":
            continue
        ev = getattr(f.defense, "evidence", None) or ""
        if ev and classify(ev, source_text) == "strict":
            continue
        f.verdict = Verdict.NEEDS_READING
        f.declared_limit = ((f.declared_limit + " | ") if f.declared_limit else "") + \
            "DIFESA NON ANCORATA: la difesa non cita letteralmente il testo (defense.evidence) -> lettura umana"
        notes.append(f.id)
    return notes
