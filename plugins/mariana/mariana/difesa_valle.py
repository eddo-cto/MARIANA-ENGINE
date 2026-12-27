"""
difesa_valle.py — difesa a valle degli auditor, con regole deterministiche (lotto ab5, congelato prima della batteria).

Un difensore separato propone, per ogni rilievo, "cade" con una citazione del documento. Il nucleo accetta la caduta
solo se tutte e tre le condizioni valgono:
  (0) la citazione di difesa è letterale nel documento (is_grounded);
  (a) la citazione di difesa non coincide con un passo accusato dal rilievo né lo contiene o vi è contenuta
      (una frase non può assolvere sé stessa);
  (b) per un rilievo di calcolo (base == "execution"), la prova strutturata del nucleo NON regge: se verifica_strutturata
      dice che la contraddizione supera l'arrotondamento degli operandi, nessuna difesa testuale la fa cadere.
Origine: ab4 (regole formulate dopo aver visto i dati). ESITO ab5: NON confermate; la regola (a) blocca anche le difese
valide quando l'auditor cita il passo che lo smentisce. Modulo sperimentale, NON collegato al nucleo.
"""
from __future__ import annotations

from .grounding import is_grounded
from .prove import verifica_strutturata

_MIN_SOVRAPPOSIZIONE = 16  # caratteri: sotto questa lunghezza una citazione accusata non conta per la regola (a)


def passi_accusati(finding: dict) -> list[str]:
    q = [str(x) for x in (finding.get("quotes") or [])]
    ex = finding.get("execution") or {}
    if ex.get("contested_quote"):
        q.append(str(ex["contested_quote"]))
    return [x.strip() for x in q if len(x.strip()) >= _MIN_SOVRAPPOSIZIONE]


def caduta_ammessa(finding: dict, defense_quote: str | None, source: str) -> tuple[bool, str]:
    q = (defense_quote or "").strip()
    if not q or not is_grounded(q, source):
        return False, "citazione di difesa assente o non letterale"
    for p in passi_accusati(finding):
        if q in p or p in q:
            return False, "la difesa cita il passo accusato"
    if finding.get("base") == "execution":
        regge, _motivo = verifica_strutturata(finding.get("execution"), source)
        if regge:
            return False, "il nucleo dimostra uno scarto oltre l'arrotondamento"
    return True, "caduta ammessa"


def filtra(findings: list[dict], decisioni: list[dict], source: str) -> tuple[list[int], list[dict]]:
    """Restituisce gli indici dei rilievi che restano e il registro delle decisioni (ogni caduta rifiutata è annotata)."""
    tolti: set[int] = set()
    registro: list[dict] = []
    for d in decisioni or []:
        if d.get("decisione") != "cade":
            continue
        j = int(d.get("j", -1))
        if not 0 <= j < len(findings):
            registro.append({"j": j, "esito": "indice non valido"})
            continue
        ok, motivo = caduta_ammessa(findings[j], d.get("defense_quote"), source)
        registro.append({"j": j, "esito": motivo})
        if ok:
            tolti.add(j)
    return [j for j in range(len(findings)) if j not in tolti], registro
