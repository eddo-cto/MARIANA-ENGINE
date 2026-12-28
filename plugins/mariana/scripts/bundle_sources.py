#!/usr/bin/env python3
"""
bundle_sources.py — fold MANY source documents into ONE audit artifact.

The box audits a single file (the /audit flow is pointed at one artifact and extracts its
`source_text`). Real audits are multi-document: a balance sheet + a company registry extract,
a purchase proposal + the deed + the cadastral plan. Hand-assembling them is error-prone and
loses provenance. This tool makes the bundle a first-class, repeatable step:

  * ONE self-contained markdown artifact the box can be pointed at;
  * a MANIFEST that names each document with a stable id and a content hash — the ids are the
    `evidence_base` the findings payload should declare (so the round-22 evidence-sufficiency
    gate can tell what was actually supplied);
  * each document in its OWN delimited section, so a verbatim quote in `accusation.evidence`
    stays a verbatim substring of `source_text` (the grounding gate keeps working) and its
    provenance is unambiguous.

Record-only and non-authoritative: bundling never adjudicates. It only assembles the input.

Usage:
  bundle_sources.py -o audit_input.md <file1> <file2> ...
  bundle_sources.py -o out.md --id bilancio_2025=bil.pdf --id visura_2026=vis.pdf
  bundle_sources.py <file1> <file2>            # writes ./audit_input.md, prints evidence_base

Readability gate (R4): every extracted text is checked (see `leggibilita`). An illegible text
(near-empty scan, or a font with no Unicode map) stops the bundle with exit 3, unless
--consenti-illeggibili is passed, in which case the manifest marks it ILLEGGIBILE. Ligature
artefacts ('Vi1orio') only raise a warning and mark the document 'sospetto'.

Text is read directly for .txt/.md/.json/.csv; PDFs are extracted with `pdftotext -layout`
when available, otherwise the file is reported so you can supply its text form. stdlib only.
"""
from __future__ import annotations

import hashlib
import os
import re
import unicodedata
import subprocess
import sys

_MARK = "══"  # section rule, visually distinct and unlikely to collide with document text

_TEXT_EXT = {".txt", ".md", ".markdown", ".json", ".csv", ".tsv", ".xml", ".html", ".htm", ".log"}


def _sanitize_id(stem: str) -> str:
    s = re.sub(r"[^0-9A-Za-z]+", "_", stem).strip("_").lower()
    return s or "doc"


def extract_text(path: str) -> str:
    """Best-effort text of a source file. stdlib for text; pdftotext for PDF when present."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        exe = _which("pdftotext")
        if not exe:
            raise RuntimeError(
                f"{path}: PDF given but 'pdftotext' (poppler) is not installed. Convert the PDF "
                f"to text first and pass the .txt, or install poppler-utils.")
        out = subprocess.run([exe, "-layout", path, "-"], capture_output=True, text=True)
        if out.returncode != 0:
            raise RuntimeError(f"{path}: pdftotext failed: {out.stderr.strip()[:200]}")
        return out.stdout
    if ext in _TEXT_EXT or ext == "":
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    # unknown binary: try as text, but be honest if it looks non-textual
    with open(path, "rb") as fh:
        raw = fh.read()
    if b"\x00" in raw[:4096]:
        raise RuntimeError(f"{path}: appears to be binary ({ext}); provide a text/PDF form.")
    return raw.decode("utf-8", errors="replace")


# --- Leggibilita' del testo estratto (R4, 2026-12-28) -------------------------------------------
# Origine: caso Rimini 2026-12-28. Due PDF con font senza mappa Unicode davano un testo lungo ma
# fatto solo di simboli ('!"#$%&...'); il fascicolo e' stato costruito controllando la sola
# lunghezza, e l'errore l'hanno visto i ruoli, non il codice. Misure su 18 PDF reali piu' 11 testi:
#   illeggibili: lettere <= 0,023 dei caratteri non spazio, cifre <= 0,147 (4 file) o testo vuoto (3 scansioni)
#   leggibili:   lettere >= 0,443 (tabelle numeriche comprese); CSV solo numerico: lettere 0, cifre 0,786
# Soglie scelte nel vuoto tra i due gruppi: SOGLIA_LETTERE 0,15 e SOGLIA_CIFRE 0,50. Base piccola
# (29 testi, 1 caso): soglie da ritarare su altri casi, censite tra i parametri non calibrati.
MIN_CARATTERI = 20
MIN_LETTERE = 4      # un testo corto ma con parole ('prezzo 250000') resta leggibile
SOGLIA_LETTERE = 0.15
SOGLIA_CIFRE = 0.50
_LEGATURA = re.compile(r"[a-zà-ù][17][a-zà-ù]")

# R4.1 (2026-12-28, caso Corte dei conti): un PDF con font senza mappa puo' restituire LETTERE (À Á Â ...), non simboli:
# la quota di lettere resta alta e la prima regola non scatta. Due indicatori sulle parole (>= 2 lettere):
#   parole funzionali (di, il, the, de, der ...)  testo guasto 0,011  -  leggibili >= 0,076 (tabelle comprese)
#   parole pronunciabili (>= 4 lettere, con vocale e senza 5 consonanti di fila)  guasto 0,51  -  leggibili 1,00
# Valgono solo per testo in alfabeto latino con almeno MIN_PAROLE parole; per altri alfabeti lo stato e' 'sospetto'.
MIN_PAROLE = 30
SOGLIA_FUNZIONALI = 0.03
SOGLIA_PRONUNCIABILI = 0.80
_FUNZIONALI = frozenset("""di da in con su per tra fra il lo la gli le un una uno ma che non del della dei delle al alla ai alle
dal dalla nel nella sul sulla sono come anche più si the of and to for on with by is are that this be as at from or not an
de les des et en du une est pour que dans sur par der die das und zu den von mit ist im nicht ein eine el los las por para
es""".split())
_VOCALI = set("aeiouyàèéìòùáíóúâêîôûäëïöü")
_CONSONANTI5 = re.compile(r"[^aeiouyàèéìòùáíóúâêîôûäëïöü]{5,}")


def indici_parole(text: str) -> dict:
    """Indicatori deterministici sulle parole: n, quota funzionali, quota pronunciabili, quota lettere latine."""
    lettere = [c for c in text if c.isalpha()]
    latine = sum(1 for c in lettere if c.isascii() or "LATIN" in unicodedata.name(c, "")) / max(1, len(lettere))
    parole = [w for w in re.findall(r"[^\W\d_]+", text.lower()) if len(w) >= 2]
    lunghe = [w for w in parole if len(w) >= 4]
    funz = sum(w in _FUNZIONALI for w in parole) / max(1, len(parole))
    pron = sum(1 for w in lunghe if (set(w) & _VOCALI) and not _CONSONANTI5.search(w)) / max(1, len(lunghe))
    return {"n": len(parole), "funzionali": funz, "pronunciabili": pron, "latine": latine}


def leggibilita(text: str) -> tuple[str, str]:
    """Stato del testo estratto: ('ok'|'sospetto'|'illeggibile', motivo). Puro e deterministico.
    'illeggibile' blocca il fascicolo nel CLI; 'sospetto' (artefatti di legatura tipo 'Vi1orio')
    e' solo un avviso: le citazioni letterali erediterebbero il difetto dell'estrazione."""
    ns = [c for c in text if not c.isspace()]
    n_lettere = sum(c.isalpha() for c in ns)
    if len(ns) < MIN_CARATTERI and n_lettere < MIN_LETTERE:
        return "illeggibile", (f"testo quasi assente ({len(ns)} caratteri, {n_lettere} lettere): "
                               "probabile scansione, serve OCR o trascrizione")
    lettere = sum(c.isalpha() for c in ns) / len(ns)
    cifre = sum(c.isdigit() for c in ns) / len(ns)
    if lettere < SOGLIA_LETTERE and cifre < SOGLIA_CIFRE:
        return "illeggibile", (f"lettere {lettere:.0%}, cifre {cifre:.0%} dei caratteri: testo "
                               "non decodificabile (font senza mappa), serve OCR o trascrizione")
    ip = indici_parole(text)
    if ip["n"] >= MIN_PAROLE:
        if ip["latine"] < 0.9:
            return "sospetto", (f"alfabeto non latino ({ip['latine']:.0%} lettere latine): la porta non sa giudicare "
                                "la leggibilita', verificare a vista")
        if ip["funzionali"] < SOGLIA_FUNZIONALI or ip["pronunciabili"] < SOGLIA_PRONUNCIABILI:
            return "illeggibile", (f"parole funzionali {ip['funzionali']:.1%}, pronunciabili {ip['pronunciabili']:.0%}: "
                                   "testo non decodificabile anche se fatto di lettere (font senza mappa), serve OCR")
    leg = _LEGATURA.findall(text)
    if leg:
        return "sospetto", (f"{len(leg)} possibili artefatti di legatura (es. '{leg[0]}'): "
                            "verificare le parole sul documento")
    return "ok", ""


def _which(name: str) -> str | None:
    for d in os.environ.get("PATH", "").split(os.pathsep):
        cand = os.path.join(d, name)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
        if os.name == "nt" and os.path.isfile(cand + ".exe"):
            return cand + ".exe"
    return None


def make_bundle(items: list[tuple[str, str, str]]) -> tuple[str, list[str]]:
    """items = [(doc_id, display_name, text)]. Returns (markdown_bundle, evidence_base_ids).
    Pure: no I/O. Duplicate ids are disambiguated with a numeric suffix."""
    ids: list[str] = []
    seen: dict[str, int] = {}
    resolved: list[tuple[str, str, str]] = []
    for did, name, text in items:
        base = _sanitize_id(did)
        if base in seen:
            seen[base] += 1
            base = f"{base}_{seen[base]}"
        else:
            seen[base] = 1
        ids.append(base)
        resolved.append((base, name, text))

    # a stable artefact identity for the whole bundle: same set of documents -> same id, so an L1 and
    # an L3 pass of the same case pair in the diachronic signature. Readable when short, hashed if long.
    _joined = "+".join(sorted(ids))
    artifact_id = "bundle:" + (_joined if len(_joined) <= 60
                               else hashlib.sha256(_joined.encode("utf-8")).hexdigest()[:16])

    lines: list[str] = []
    lines.append(f"# Audit bundle — {len(resolved)} documenti")
    lines.append(f"<!-- evidence_base: {', '.join(ids)} -->")
    lines.append(f"<!-- artifact_id: {artifact_id} -->")
    lines.append("")
    lines.append("## Manifesto delle fonti")
    lines.append("")
    lines.append("| id (evidence_base) | documento | sha256 | caratteri | leggibilità |")
    lines.append("|---|---|---|---|---|")
    for did, name, text in resolved:
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
        stato, motivo = leggibilita(text)
        cella = stato if stato == "ok" else f"{stato.upper()}: {motivo}"
        lines.append(f"| `{did}` | {name} | {digest} | {len(text)} | {cella} |")
    lines.append("")
    lines.append("> Ogni citazione verbatim proviene dalla sezione del rispettivo documento. "
                 "Dichiarare nel findings payload `evidence_base` con gli id qui sopra, `artifact_id` "
                 f"= `{artifact_id}` (identita' stabile per appaiare i giri L1/L3) e, su ogni rilievo "
                 "che richiede un documento assente, `requires_docs` con l'id mancante.")
    lines.append("")
    for did, name, text in resolved:
        lines.append(f"{_MARK} INIZIO DOCUMENTO [{did}] — {name} {_MARK}")
        lines.append("")
        lines.append(text.rstrip("\n"))
        lines.append("")
        lines.append(f"{_MARK} FINE DOCUMENTO [{did}] {_MARK}")
        lines.append("")
    return "\n".join(lines), ids


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    out_path = "audit_input.md"
    consenti = False
    id_map: dict[str, str] = {}
    files: list[str] = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("-o", "--out"):
            out_path = argv[i + 1]; i += 2; continue
        if a == "--consenti-illeggibili":
            consenti = True; i += 1; continue
        if a == "--id":
            k, _, v = argv[i + 1].partition("=")
            id_map[os.path.abspath(v)] = k
            files.append(v); i += 2; continue
        files.append(a); i += 1
    if not files:
        print("bundle_sources.py: no input files.", file=sys.stderr)
        return 2

    items: list[tuple[str, str, str]] = []
    for f in files:
        try:
            text = extract_text(f)
        except (OSError, RuntimeError) as e:
            print(f"bundle_sources.py: {e}", file=sys.stderr)
            return 2
        did = id_map.get(os.path.abspath(f)) or _sanitize_id(os.path.splitext(os.path.basename(f))[0])
        items.append((did, os.path.basename(f), text))

    illeggibili = []
    for did, name, text in items:
        stato, motivo = leggibilita(text)
        if stato == "illeggibile":
            illeggibili.append(f"{name}: {motivo}")
        elif stato == "sospetto":
            print(f"bundle_sources.py: AVVISO {name}: {motivo}", file=sys.stderr)
    if illeggibili and not consenti:
        print("bundle_sources.py: fascicolo NON scritto, documenti illeggibili:\n  "
              + "\n  ".join(illeggibili)
              + "\nPassare una versione testuale (OCR o trascrizione verificata) oppure, per "
                "procedere dichiarandolo nel manifesto, --consenti-illeggibili.", file=sys.stderr)
        return 3

    if not id_map:
        print("bundle_sources.py: AVVISO identificativo ricavato dal nome del file: due documenti diversi con lo "
              "stesso nome (es. 'relazione.pdf') avrebbero lo stesso artifact_id e le corse si confonderebbero. "
              "Usare --id ente_anno=FILE.", file=sys.stderr)
    bundle, ids = make_bundle(items)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(bundle)
    aid = ""
    for ln in bundle.splitlines():
        if ln.startswith("<!-- artifact_id:"):
            aid = ln.split(":", 1)[1].strip().rstrip("->").strip(); break
    print(f"bundle: {len(items)} documenti -> {out_path}")
    print(f"evidence_base: {ids}")
    print(f"artifact_id: {aid}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
