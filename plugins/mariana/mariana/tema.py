"""Mariana — specchio di sintesi: il tema dell'analisi, ancorato al testo.

Il payload dichiara (campo `tema`) che cosa è stato analizzato: oggetto, ente o autore, tipo di atto, data, periodo.
Ogni voce porta una citazione copiata dal documento. Il codice controlla, senza modelli:
  - che la citazione compaia nel testo fornito;
  - che il valore dichiarato sia contenuto nella citazione (parole significative);
  - in quale pagina compare, se il testo ha marcatori di pagina.
Una voce che non passa resta visibile come "dichiarata, non ancorata": mai presentata come letta nel documento.
La `domanda` (che cosa ha chiesto il committente) non si ancora al documento ed è sempre marcata come dichiarata.
Documenti esaminati: letti dal manifesto del fascicolo (bundle_sources.py), non dichiarati a mano.
Stdlib; record-only: non tocca verdetti né rilievi."""
from __future__ import annotations

import re

from .grounding import normalize

CAMPI = ("oggetto", "ente", "tipo_atto", "data_atto", "periodo", "autore")
ETICHETTE = {
    "oggetto": "Oggetto dell'analisi", "ente": "Ente", "tipo_atto": "Tipo di atto", "data_atto": "Data dell'atto",
    "periodo": "Periodo esaminato", "autore": "Autore dell'atto",
}
_PAG = re.compile(r"\[pagina\s*(\d+)\]|---\s*pagina\s*(\d+)\s*---", re.I)
_RIGA_MANIFESTO = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|\s*([0-9a-f]{6,})\s*\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*$")
_GENERICHE = {"del", "dei", "dell", "della", "delle", "dello", "degli", "nel", "nei", "nell", "nella", "nelle",
              "sul", "sui", "sull", "sulla", "sulle", "all", "alla", "alle", "agli", "allo", "con", "per", "tra",
              "fra", "che", "una", "uno", "gli", "anche", "sono", "come", "questo", "questa"}


def _parole(s: str) -> set:
    return {w for w in re.findall(r"[0-9a-zà-ù]{3,}", normalize(s)) if w not in _GENERICHE}


def _pagina(citazione_norm: str, source: str):
    marks = list(_PAG.finditer(source or ""))
    for i, m in enumerate(marks):
        fine = marks[i + 1].start() if i + 1 < len(marks) else len(source)
        if citazione_norm in normalize(source[m.end():fine]):
            return int(m.group(1) or m.group(2))
    return None


def _voce(v, source_norm: str, source: str) -> dict:
    if isinstance(v, str):
        v = {"valore": v}
    if not isinstance(v, dict):
        return {}
    valore = str(v.get("valore") or "").strip()
    cit = str(v.get("citazione") or "").strip()
    out = {"valore": valore[:200], "citazione": cit[:300], "ancorato": False, "pagina": None}
    if not valore:
        return {}
    if not cit:
        out["nota"] = "nessuna citazione dal documento"
        return out
    cn = normalize(cit)
    if len(cn) < 4 or cn not in source_norm:
        out["nota"] = "la citazione non compare nel documento"
        return out
    pv = _parole(valore)
    if pv and not pv <= _parole(cit):
        out["nota"] = "il valore dichiarato non è nella citazione: " + ", ".join(sorted(pv - _parole(cit))[:4])
        return out
    out["ancorato"] = True
    out["pagina"] = _pagina(cn, source)
    return out


def documenti(source: str) -> list[dict]:
    """Righe del manifesto del fascicolo: id, nome, impronta, caratteri, leggibilità."""
    out = []
    for ln in (source or "").splitlines():
        m = _RIGA_MANIFESTO.match(ln.strip())
        if m:
            out.append({"id": m.group(1), "documento": m.group(2), "sha256": m.group(3),
                        "caratteri": int(m.group(4)), "leggibilita": m.group(5)})
    pag = {int(a or b) for a, b in _PAG.findall(source or "")}
    if len(out) == 1 and pag:
        out[0]["pagine"] = len(pag)
    return out


def verifica(tema, source: str) -> dict:
    """Specchio deterministico. tema = {campo: {valore, citazione}} + domanda opzionale."""
    tema = tema if isinstance(tema, dict) else {}
    sn = normalize(source or "")
    campi = {}
    for c in CAMPI:
        if c in tema:
            v = _voce(tema[c], sn, source)
            if v:
                campi[c] = v
    domanda = str(tema.get("domanda") or "").strip()[:400]
    return {"campi": campi, "domanda": domanda, "documenti": documenti(source),
            "ancorati": sum(1 for v in campi.values() if v["ancorato"]), "dichiarati": len(campi)}
